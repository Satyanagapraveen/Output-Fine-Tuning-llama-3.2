# fix_line_items.py
# Purpose: Extract line items from raw documents and update CSV
# This completes the missing line_or_items_json column

import csv
import json
import os
import re
import shutil

print("=" * 80)
print("EXTRACTING LINE ITEMS FROM RAW DOCUMENTS")
print("=" * 80)

CSV_PATH = "data/curation_template.csv"
BACKUP_PATH = "data/curation_template_backup.csv"
RAW_BASE_DIR = "data/raw_documents"


def _to_number(value: str):
    """Convert numeric text like '1,250.50' to float."""
    if value is None:
        return None
    cleaned = value.replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def _flush_item(items, current_item, doc_type):
    """Append current_item if it has a valid description/item_name."""
    key = "description" if doc_type == "invoice" else "item_name"
    if current_item and current_item.get(key):
        if current_item.get("quantity") is None:
            current_item["quantity"] = 0
        if current_item.get("unit_price") is None:
            current_item["unit_price"] = 0
        items.append(current_item.copy())


def extract_line_items_from_text(text, doc_type):
    """Extract line items from invoice/PO text."""
    items = []
    lines = text.splitlines()

    start_markers = ("LINE ITEM", "LINE ITEMS", "ITEMS:", "ITEMS", "DESCRIPTION")
    end_markers = ("SUBTOTAL", "TOTAL", "GRAND TOTAL", "AMOUNT DUE", "TAX", "___", "---")

    in_items_section = False
    current_item = {}

    name_key = "description" if doc_type == "invoice" else "item_name"

    for raw_line in lines:
        line = raw_line.strip()
        upper = line.upper()

        if not in_items_section:
            if any(marker in upper for marker in start_markers):
                in_items_section = True
            continue

        if not line:
            continue

        # Stop on totals/footer area
        if any(marker in upper for marker in end_markers):
            _flush_item(items, current_item, doc_type)
            current_item = {}
            break

        qty_match = re.search(r"\b(?:QTY|QUANTITY)\s*[:\-]?\s*([0-9]+(?:\.[0-9]+)?)\b", line, re.IGNORECASE)
        price_match = re.search(
            r"\b(?:UNIT\s*PRICE|PRICE|RATE)\s*[:\-]?\s*[$€£¥]?\s*([0-9][0-9,]*(?:\.[0-9]+)?)\b",
            line,
            re.IGNORECASE,
        )

        if qty_match:
            qty = _to_number(qty_match.group(1))
            if not current_item:
                current_item = {name_key: "", "quantity": 0, "unit_price": 0}
            current_item["quantity"] = qty if qty is not None else 0
            continue

        if price_match:
            price = _to_number(price_match.group(1))
            if not current_item:
                current_item = {name_key: "", "quantity": 0, "unit_price": 0}
            current_item["unit_price"] = price if price is not None else 0
            continue

        # Treat as a new item description/name
        _flush_item(items, current_item, doc_type)
        current_item = {name_key: line, "quantity": 0, "unit_price": 0}

    # Flush trailing item if present
    _flush_item(items, current_item, doc_type)
    return items


# ==============================================================================
# READ CSV, EXTRACT LINE ITEMS, UPDATE CSV
# ==============================================================================

if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

# Cross-platform backup (fixes Windows failure from shell `cp`)
shutil.copy2(CSV_PATH, BACKUP_PATH)
print(f"✓ Backed up original CSV to {BACKUP_PATH}")

# Read CSV
with open(CSV_PATH, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fieldnames = reader.fieldnames or []

if not rows:
    print("No rows found in CSV. Nothing to update.")
    raise SystemExit(0)

print(f"\nExtracting line items from {len(rows)} documents...")

updated_count = 0
for idx, row in enumerate(rows, start=1):
    doc_type = (row.get("doc_type") or "").strip().lower()
    raw_file = (row.get("raw_file") or "").strip()

    if not raw_file:
        continue

    raw_path = os.path.join(RAW_BASE_DIR, raw_file)

    try:
        with open(raw_path, "r", encoding="utf-8") as f:
            text = f.read()

        items = extract_line_items_from_text(text, doc_type)

        if items:
            row["line_or_items_json"] = json.dumps(items, ensure_ascii=False)
            existing_notes = (row.get("notes") or "").strip()
            row["notes"] = f"{existing_notes} | {len(items)} items".strip(" |")
            updated_count += 1

        if idx % 10 == 0:
            print(f"  ✓ Processed {idx}/{len(rows)} documents")

    except Exception as e:
        print(f"  ✗ Error on row {idx}: {e}")

print(f"\n✓ Successfully extracted line items for {updated_count}/{len(rows)} documents")

# Ensure required columns exist
required_fields = [
    "example_id",
    "doc_type",
    "raw_file",
    "vendor_or_buyer",
    "vendor_or_supplier",
    "invoice_po_number",
    "date",
    "due_or_delivery_date",
    "currency",
    "subtotal_or_na",
    "tax_or_na",
    "total",
    "line_or_items_json",
    "notes",
    "status",
]
if not fieldnames:
    fieldnames = required_fields
else:
    for col in required_fields:
        if col not in fieldnames:
            fieldnames.append(col)

with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"✓ Updated {CSV_PATH}")

print("\n" + "=" * 80)
print("LINE ITEMS EXTRACTION COMPLETE")
print("=" * 80)
print("\nNext steps:")
print("1. Open data/curation_template.csv in Excel")
print("2. Review the line_or_items_json column")
print("3. Change status from 'PENDING' to 'READY' after verification")
print("4. Run: python csv_to_jsonl.py")