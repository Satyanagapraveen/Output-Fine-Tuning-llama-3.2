# auto_fill_csv.py
# Purpose: Auto-extract data from raw documents and pre-fill CSV
# You verify the extracted data, make corrections, then run csv_to_jsonl.py

import os
import csv
import re
import json

print("=" * 80)
print("AUTO-FILLING CSV FROM RAW DOCUMENTS")
print("=" * 80)

def extract_invoice_data(text, filename):
    """Extract invoice fields from raw text using regex"""
    data = {
        'vendor_or_buyer': '',
        'invoice_po_number': '',
        'date': '',
        'due_or_delivery_date': 'null',
        'currency': 'USD',
        'subtotal_or_na': '0',
        'tax_or_na': 'null',
        'total': '0',
        'line_or_items_json': '[]',
        'notes': ''
    }
    
    lines = text.split('\n')
    
    # Extract vendor (first non-empty line or after "INVOICE")
    for i, line in enumerate(lines):
        if 'INVOICE' in line.upper() and i > 0:
            data['vendor_or_buyer'] = lines[i-1].strip()
            break
        if line.strip() and not any(x in line.upper() for x in ['====', '----', 'ITEMS']):
            data['vendor_or_buyer'] = line.strip()
            break
    
    # Extract invoice number
    inv_match = re.search(r'Invoice Number[:\s]+([A-Za-z0-9\-]+)', text, re.IGNORECASE)
    if inv_match:
        data['invoice_po_number'] = inv_match.group(1).strip()
    
    # Extract date (look for patterns like "2024-01-15" or "January 15, 2024")
    date_match = re.search(r'Date[:\s]+(\d{4}-\d{2}-\d{2}|\w+\s+\d{1,2},?\s+\d{4})', text, re.IGNORECASE)
    if date_match:
        date_str = date_match.group(1).strip()
        # Convert "January 15, 2024" to "2024-01-15"
        if '-' not in date_str:
            from datetime import datetime
            try:
                date_obj = datetime.strptime(date_str, "%B %d, %Y")
                data['date'] = date_obj.strftime("%Y-%m-%d")
            except:
                data['date'] = date_str
        else:
            data['date'] = date_str
    
    # Extract due date
    due_match = re.search(r'Due Date[:\s]+(\d{4}-\d{2}-\d{2}|\w+\s+\d{1,2},?\s+\d{4}|null)', text, re.IGNORECASE)
    if due_match:
        due_str = due_match.group(1).strip()
        if due_str.lower() != 'null' and '-' not in due_str:
            from datetime import datetime
            try:
                date_obj = datetime.strptime(due_str, "%B %d, %Y")
                data['due_or_delivery_date'] = date_obj.strftime("%Y-%m-%d")
            except:
                data['due_or_delivery_date'] = due_str
        else:
            data['due_or_delivery_date'] = due_str
    
    # Extract currency
    currency_match = re.search(r'\b(USD|GBP|EUR|INR|JPY|AUD|CAD|CHF|SEK|NOK)\b', text)
    if currency_match:
        data['currency'] = currency_match.group(1)
    
    # Extract line items (look for pattern: description, quantity, unit price)
    line_items = []
    # Look for lines with quantities and prices
    for line in lines:
        if 'Quantity:' in line or 'Unit Price:' in line:
            # Try to extract from this section
            pass
    
    # Extract subtotal, tax, total (look for numeric values after these keywords)
    subtotal_match = re.search(r'Subtotal[:\s]+([0-9]+\.?[0-9]*)', text, re.IGNORECASE)
    if subtotal_match:
        data['subtotal_or_na'] = float(subtotal_match.group(1))
    
    tax_match = re.search(r'Tax[:\s]+([0-9]+\.?[0-9]*|null)', text, re.IGNORECASE)
    if tax_match:
        tax_val = tax_match.group(1).strip()
        data['tax_or_na'] = 'null' if tax_val.lower() == 'null' else float(tax_val)
    
    total_match = re.search(r'TOTAL[:\s]+([0-9]+\.?[0-9]*)', text, re.IGNORECASE)
    if total_match:
        data['total'] = float(total_match.group(1))
    
    # Extract line items - simplified version
    # Look for "Description" followed by quantity and price
    item_section = False
    current_item = None
    items = []
    
    for line in lines:
        if 'LINE ITEM' in line.upper() or 'ITEMS:' in line.upper():
            item_section = True
            continue
        
        if item_section:
            if '---' in line or '___' in line or 'Subtotal' in line:
                if current_item:
                    items.append(current_item)
                    current_item = None
                break
            
            line = line.strip()
            if not line:
                continue
            
            # If line has no quantity/price info, it's a description
            if 'Quantity:' not in line and 'Unit Price:' not in line and current_item is None:
                current_item = {'description': line, 'quantity': 0, 'unit_price': 0}
            
            # Extract quantity
            if 'Quantity:' in line:
                qty_match = re.search(r'Quantity[:\s]+([0-9]+\.?[0-9]*)', line)
                if qty_match and current_item:
                    current_item['quantity'] = float(qty_match.group(1))
            
            # Extract unit price
            if 'Unit Price:' in line:
                price_match = re.search(r'Unit Price[:\s]+([0-9]+\.?[0-9]*)', line)
                if price_match and current_item:
                    current_item['unit_price'] = float(price_match.group(1))
                    items.append(current_item)
                    current_item = None
    
    if items:
        data['line_or_items_json'] = json.dumps(items)
        data['notes'] = f"{len(items)} items"
    
    return data

def extract_po_data(text, filename):
    """Extract PO fields from raw text"""
    data = {
        'vendor_or_buyer': '',
        'vendor_or_supplier': '',
        'invoice_po_number': '',
        'date': '',
        'due_or_delivery_date': 'null',
        'currency': 'USD',
        'subtotal_or_na': 'NA',
        'tax_or_na': 'NA',
        'total': '0',
        'line_or_items_json': '[]',
        'notes': ''
    }
    
    lines = text.split('\n')
    
    # Extract buyer
    buyer_match = re.search(r'Buyer[:\s]+([^\n]+)', text, re.IGNORECASE)
    if buyer_match:
        data['vendor_or_buyer'] = buyer_match.group(1).strip()
    
    # Extract supplier
    supplier_match = re.search(r'Supplier[:\s]+([^\n]+)', text, re.IGNORECASE)
    if supplier_match:
        data['vendor_or_supplier'] = supplier_match.group(1).strip()
    
    # Extract PO number
    po_match = re.search(r'PO Number[:\s]+([A-Za-z0-9\-\/]+)', text, re.IGNORECASE)
    if po_match:
        data['invoice_po_number'] = po_match.group(1).strip()
    
    # Extract date
    date_match = re.search(r'Date[:\s]+(\d{4}-\d{2}-\d{2}|\w+\s+\d{1,2},?\s+\d{4})', text, re.IGNORECASE)
    if date_match:
        date_str = date_match.group(1).strip()
        if '-' not in date_str:
            from datetime import datetime
            try:
                date_obj = datetime.strptime(date_str, "%B %d, %Y")
                data['date'] = date_obj.strftime("%Y-%m-%d")
            except:
                data['date'] = date_str
        else:
            data['date'] = date_str
    
    # Extract delivery date
    delivery_match = re.search(r'Delivery Date[:\s]+(\d{4}-\d{2}-\d{2}|\w+\s+\d{1,2},?\s+\d{4}|null)', text, re.IGNORECASE)
    if delivery_match:
        delivery_str = delivery_match.group(1).strip()
        if delivery_str.lower() != 'null' and '-' not in delivery_str:
            from datetime import datetime
            try:
                date_obj = datetime.strptime(delivery_str, "%B %d, %Y")
                data['due_or_delivery_date'] = date_obj.strftime("%Y-%m-%d")
            except:
                data['due_or_delivery_date'] = delivery_str
        else:
            data['due_or_delivery_date'] = delivery_str
    
    # Extract currency
    currency_match = re.search(r'\b(USD|GBP|EUR|INR|JPY|AUD|CAD|CHF|SEK|NOK)\b', text)
    if currency_match:
        data['currency'] = currency_match.group(1)
    
    # Extract total
    total_match = re.search(r'TOTAL[:\s]+([0-9]+\.?[0-9]*)', text, re.IGNORECASE)
    if total_match:
        data['total'] = float(total_match.group(1))
    
    # Extract items
    items = []
    item_section = False
    current_item = None
    
    for line in lines:
        if 'ITEMS:' in line.upper():
            item_section = True
            continue
        
        if item_section:
            if '___' in line or '---' in line or 'TOTAL' in line.upper():
                if current_item:
                    items.append(current_item)
                break
            
            line = line.strip()
            if not line:
                continue
            
            if 'Quantity:' not in line and 'Unit Price:' not in line and current_item is None:
                current_item = {'item_name': line, 'quantity': 0, 'unit_price': 0}
            
            if 'Quantity:' in line:
                qty_match = re.search(r'Quantity[:\s]+([0-9]+\.?[0-9]*)', line)
                if qty_match and current_item:
                    current_item['quantity'] = float(qty_match.group(1))
            
            if 'Unit Price:' in line:
                price_match = re.search(r'Unit Price[:\s]+([0-9]+\.?[0-9]*)', line)
                if price_match and current_item:
                    current_item['unit_price'] = float(price_match.group(1))
                    items.append(current_item)
                    current_item = None
    
    if items:
        data['line_or_items_json'] = json.dumps(items)
        data['notes'] = f"{len(items)} items"
    
    return data

# ==============================================================================
# PROCESS ALL DOCUMENTS
# ==============================================================================

rows = []

# Process invoices
print("\nProcessing invoices...")
invoice_dir = "data/raw_documents/invoices"
invoice_count = 0
for i, filename in enumerate(sorted(os.listdir(invoice_dir)), start=1):
    if not filename.endswith('.txt'):
        continue
    
    filepath = os.path.join(invoice_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()
    
    extracted = extract_invoice_data(text, filename)
    
    row = {
        'example_id': f'INV-{i:03d}',
        'doc_type': 'invoice',
        'raw_file': f'invoices/{filename}',
        'vendor_or_buyer': extracted['vendor_or_buyer'],
        'vendor_or_supplier': '',
        'invoice_po_number': extracted['invoice_po_number'],
        'date': extracted['date'],
        'due_or_delivery_date': extracted['due_or_delivery_date'],
        'currency': extracted['currency'],
        'subtotal_or_na': extracted['subtotal_or_na'],
        'tax_or_na': extracted['tax_or_na'],
        'total': extracted['total'],
        'line_or_items_json': extracted['line_or_items_json'],
        'notes': extracted['notes'],
        'status': 'PENDING'  # You'll change to READY after review
    }
    rows.append(row)
    invoice_count = i
    
    if i % 10 == 0:
        print(f"  ✓ Processed {i} invoices")

print(f"  ✓ Total invoices: {invoice_count}")

# Process POs
print("\nProcessing purchase orders...")
po_dir = "data/raw_documents/pos"
po_count = 0
for i, filename in enumerate(sorted(os.listdir(po_dir)), start=1):
    if not filename.endswith('.txt'):
        continue
    
    filepath = os.path.join(po_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()
    
    extracted = extract_po_data(text, filename)
    
    row = {
        'example_id': f'PO-{i:03d}',
        'doc_type': 'po',
        'raw_file': f'pos/{filename}',
        'vendor_or_buyer': extracted['vendor_or_buyer'],
        'vendor_or_supplier': extracted['vendor_or_supplier'],
        'invoice_po_number': extracted['invoice_po_number'],
        'date': extracted['date'],
        'due_or_delivery_date': extracted['due_or_delivery_date'],
        'currency': extracted['currency'],
        'subtotal_or_na': 'NA',
        'tax_or_na': 'NA',
        'total': extracted['total'],
        'line_or_items_json': extracted['line_or_items_json'],
        'notes': extracted['notes'],
        'status': 'PENDING'
    }
    rows.append(row)
    po_count = i
    
    if i % 10 == 0:
        print(f"  ✓ Processed {i} POs")

print(f"  ✓ Total POs: {po_count}")

# ==============================================================================
# WRITE CSV
# ==============================================================================

csv_path = 'data/curation_template.csv'
fieldnames = [
    'example_id', 'doc_type', 'raw_file', 'vendor_or_buyer',
    'vendor_or_supplier', 'invoice_po_number', 'date', 'due_or_delivery_date',
    'currency', 'subtotal_or_na', 'tax_or_na', 'total', 'line_or_items_json',
    'notes', 'status'
]

def write_csv(path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

try:
    write_csv(csv_path)
except PermissionError:
    # Common on Windows when the CSV is open in Excel/LibreOffice.
    from datetime import datetime
    fallback_path = f"data/curation_template_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    write_csv(fallback_path)
    csv_path = fallback_path
    print("\n! data/curation_template.csv is locked by another application.")
    print(f"! Wrote output to: {csv_path}")

print("\n" + "=" * 80)
print("AUTO-FILL COMPLETE")
print("=" * 80)

print(f"\n✓ Updated {csv_path}")
print(f"  - {invoice_count} invoices")
print(f"  - {po_count} purchase orders")
print(f"  - Total: {len(rows)} rows")

print(f"\nNEXT STEPS:")
print(f"1. Open data/curation_template.csv in Excel or LibreOffice Calc")
print(f"2. REVIEW each row (especially line_or_items_json and dates)")
print(f"3. Fix any incorrect extractions (auto-extraction isn't perfect)")
print(f"4. Change status from 'PENDING' to 'READY' for rows you've verified")
print(f"5. Save the CSV")
print(f"6. Run: python csv_to_jsonl.py")

print(f"\nIMPORTANT:")
print(f"- The script tried to auto-extract data using regex")
print(f"- Some fields may be wrong or empty")
print(f"- YOU need to verify and fix them")
print(f"- Only mark status='READY' after you've manually checked the row")