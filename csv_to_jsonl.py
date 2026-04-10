# csv_to_jsonl.py
# Purpose: Convert curation CSV into JSONL training file
# This script reads your CSV template and creates the final JSONL file

import csv
import json
import os

print("=" * 80)
print("CONVERTING CURATION CSV TO JSONL")
print("=" * 80)

# Read CSV file
csv_path = "data/curation_template.csv"
jsonl_path = "data/curated_train.jsonl"

if not os.path.exists(csv_path):
    print(f"✗ ERROR: {csv_path} not found")
    print(f"Please create the CSV file first with curation data")
    exit(1)

# Open JSONL output file
with open(jsonl_path, 'w', encoding='utf-8') as jsonl_file:
    
    # Read CSV
    with open(csv_path, 'r', encoding='utf-8') as csv_file:
        reader = csv.DictReader(csv_file)
        
        example_count = 0
        error_count = 0
        
        for idx, row in enumerate(reader, start=2):  # start=2 to skip header
            
            try:
                example_id = row['example_id'].strip()
                doc_type = row['doc_type'].strip().lower()
                raw_file = row['raw_file'].strip()
                status = row['status'].strip().upper()
                
                # Skip if not READY
                if status != "READY":
                    print(f"⊘ Skipping {example_id} (status: {status})")
                    continue
                
                # Read raw document text
                raw_text_path = f"data/raw_documents/{raw_file}"
                if not os.path.exists(raw_text_path):
                    print(f"✗ ERROR Row {idx}: Raw file not found: {raw_text_path}")
                    error_count += 1
                    continue
                
                with open(raw_text_path, 'r', encoding='utf-8') as f:
                    raw_input_text = f.read()
                
                # Build output JSON based on doc type
                if doc_type == "invoice":
                    output_json = {
                        "vendor": row['vendor_or_buyer'].strip(),
                        "invoice_number": row['invoice_po_number'].strip(),
                        "date": row['date'].strip(),
                        "due_date": None if row['due_or_delivery_date'].strip().lower() == 'null' else row['due_or_delivery_date'].strip(),
                        "currency": row['currency'].strip(),
                        "subtotal": float(row['subtotal_or_na'].strip()),
                        "tax": None if row['tax_or_na'].strip().lower() == 'null' else float(row['tax_or_na'].strip()),
                        "total": float(row['total'].strip()),
                        "line_items": json.loads(row['line_or_items_json'].strip())
                    }
                
                elif doc_type == "po":
                    output_json = {
                        "buyer": row['vendor_or_buyer'].strip(),
                        "supplier": row['vendor_or_supplier'].strip(),
                        "po_number": row['invoice_po_number'].strip(),
                        "date": row['date'].strip(),
                        "delivery_date": None if row['due_or_delivery_date'].strip().lower() == 'null' else row['due_or_delivery_date'].strip(),
                        "currency": row['currency'].strip(),
                        "total": float(row['total'].strip()),
                        "items": json.loads(row['line_or_items_json'].strip())
                    }
                
                else:
                    print(f"✗ ERROR Row {idx}: Invalid doc_type: {doc_type}")
                    error_count += 1
                    continue
                
                # Validate output JSON
                try:
                    json.dumps(output_json)
                except json.JSONDecodeError as e:
                    print(f"✗ ERROR Row {idx} ({example_id}): Invalid JSON: {e}")
                    error_count += 1
                    continue
                
                # Build training example
                training_example = {
                    "instruction": "Extract all invoice fields and return ONLY a valid JSON object. No explanation, no markdown, no code fences." if doc_type == "invoice" else "Extract all purchase order fields and return ONLY a valid JSON object. No explanation, no markdown, no code fences.",
                    "input": raw_input_text,
                    "output": json.dumps(output_json)
                }
                
                # Write to JSONL
                jsonl_file.write(json.dumps(training_example) + '\n')
                
                example_count += 1
                if example_count % 10 == 0:
                    print(f"✓ Processed {example_count} examples")
            
            except Exception as e:
                print(f"✗ ERROR Row {idx}: {e}")
                error_count += 1
                continue

print("\n" + "=" * 80)
print("CONVERSION COMPLETE")
print("=" * 80)

print(f"\n✓ Successfully converted {example_count} examples to JSONL")
if error_count > 0:
    print(f"⚠ {error_count} examples had errors (check output above)")

print(f"\nOutput file: {jsonl_path}")

# Quick validation
if example_count > 0:
    print(f"\nQuick validation:")
    with open(jsonl_path, 'r') as f:
        first_line = f.readline()
        example = json.loads(first_line)
        print(f"  - First example has {len(example)} fields: {list(example.keys())}")
        print(f"  - Instruction field length: {len(example['instruction'])} chars")
        print(f"  - Input field length: {len(example['input'])} chars")
        output_json = json.loads(example['output'])
        print(f"  - Output JSON is valid with keys: {list(output_json.keys())}")

print(f"\nNext steps:")
print(f"1. Fill in curation_template.csv with data from raw documents")
print(f"2. Set status='READY' for completed rows")
print(f"3. Run: python csv_to_jsonl.py")
print(f"4. Verify data/curated_train.jsonl was created")