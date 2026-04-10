# helper_prefill_csv.py
# Purpose: Pre-fill CSV template with file names and doc types
# You still fill in the actual data, but this saves time

import os
import csv

print("=" * 80)
print("PRE-FILLING CSV TEMPLATE")
print("=" * 80)

invoices = sorted([f for f in os.listdir("data/raw_documents/invoices") if f.endswith('.txt')])
pos = sorted([f for f in os.listdir("data/raw_documents/pos") if f.endswith('.txt')])

rows = []

# Add invoices
for i, inv_file in enumerate(invoices, start=1):
    rows.append({
        'example_id': f'INV-{i:03d}',
        'doc_type': 'invoice',
        'raw_file': f'invoices/{inv_file}',
        'vendor_or_buyer': '',  # YOU FILL THIS
        'vendor_or_supplier': '',  # Leave empty for invoices
        'invoice_po_number': '',  # YOU FILL THIS
        'date': '',  # YOU FILL THIS
        'due_or_delivery_date': '',  # YOU FILL THIS (or "null")
        'currency': '',  # YOU FILL THIS
        'subtotal_or_na': '',  # YOU FILL THIS
        'tax_or_na': '',  # YOU FILL THIS (or "null")
        'total': '',  # YOU FILL THIS
        'line_or_items_json': '[]',  # YOU FILL THIS
        'notes': '',  # Optional
        'status': 'PENDING'  # Change to READY when done
    })

# Add POs
for i, po_file in enumerate(pos, start=1):
    rows.append({
        'example_id': f'PO-{i:03d}',
        'doc_type': 'po',
        'raw_file': f'pos/{po_file}',
        'vendor_or_buyer': '',  # YOU FILL THIS
        'vendor_or_supplier': '',  # YOU FILL THIS
        'invoice_po_number': '',  # YOU FILL THIS
        'date': '',  # YOU FILL THIS
        'due_or_delivery_date': '',  # YOU FILL THIS (or "null")
        'currency': '',  # YOU FILL THIS
        'subtotal_or_na': 'NA',  # Always NA for POs
        'tax_or_na': 'NA',  # Always NA for POs
        'total': '',  # YOU FILL THIS
        'line_or_items_json': '[]',  # YOU FILL THIS
        'notes': '',  # Optional
        'status': 'PENDING'  # Change to READY when done
    })

# Write CSV
csv_path = 'data/curation_template.csv'
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=[
        'example_id', 'doc_type', 'raw_file', 'vendor_or_buyer', 
        'vendor_or_supplier', 'invoice_po_number', 'date', 'due_or_delivery_date',
        'currency', 'subtotal_or_na', 'tax_or_na', 'total', 'line_or_items_json',
        'notes', 'status'
    ])
    writer.writeheader()
    writer.writerows(rows)

print(f"\n✓ Created {csv_path}")
print(f"  - {len(invoices)} invoice rows")
print(f"  - {len(pos)} PO rows")
print(f"  - Total: {len(rows)} rows")

print(f"\nNext steps:")
print(f"1. Open {csv_path} in Excel or LibreOffice Calc")
print(f"2. For each row:")
print(f"   - Read data/raw_documents/{{}}/{{raw_file}}")
print(f"   - Fill in the empty cells")
print(f"   - Set status='READY' when done")
print(f"3. Save and close CSV")
print(f"4. Run: python csv_to_jsonl.py")