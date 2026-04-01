# generate_curated_dataset.py
# Purpose: Generate 80 realistic synthetic invoice and PO documents
# + framework for manual curation and JSONL creation

import os
import json
from datetime import datetime, timedelta
import random

os.makedirs("data/raw_documents/invoices", exist_ok=True)
os.makedirs("data/raw_documents/pos", exist_ok=True)

print("=" * 80)
print("GENERATING SYNTHETIC INVOICES AND POS FOR CURATION")
print("=" * 80)

# ==============================================================================
# REALISTIC VENDOR AND ITEM DATA
# ==============================================================================

vendors = [
    "Acme Corporation", "TechFlow Solutions", "Global Supplies Ltd",
    "Innovation Labs Inc", "Digital Services Co", "Enterprise Systems",
    "CloudTech Industries", "DataFlow Analytics", "Smart Manufacturing",
    "Future Tech Group", "Precision Engineering", "Quality Components Ltd",
    "Advanced Logistics", "Professional Services Inc", "Technology Partners",
    "Industrial Solutions", "Global Trade Ltd", "Expert Consulting",
    "Integrated Systems", "Modern Industries"
]

suppliers = [
    "Global Components Ltd", "Industrial Parts Inc", "Supply Chain Solutions",
    "Manufacturing Excellence", "Tech Components Ltd", "Quality Suppliers",
    "Premium Materials Inc", "Reliable Vendors", "Expert Parts Co",
    "Standard Supplies Ltd", "Trusted Manufacturers", "Leading Distributors",
    "Quality Assurance Co", "Bulk Supply Ltd", "Professional Suppliers"
]

service_items = [
    "Consulting Services",
    "Software Development",
    "System Integration",
    "Technical Support",
    "Project Management",
    "Quality Assurance",
    "Maintenance Services",
    "Training Programs",
    "Implementation Services",
    "Design Services"
]

product_items = [
    "Industrial Equipment",
    "Electronic Components",
    "Raw Materials",
    "Manufactured Parts",
    "Assembly Materials",
    "Safety Equipment",
    "Testing Equipment",
    "Packaging Materials",
    "Shipping Supplies",
    "Office Equipment"
]

currencies = ["USD", "EUR", "GBP", "INR", "JPY", "AUD", "CAD"]

# ==============================================================================
# INVOICE GENERATOR
# ==============================================================================

def generate_invoice(invoice_id):
    """Generate realistic synthetic invoice"""
    vendor = random.choice(vendors)
    inv_number = f"INV-{random.randint(1000, 9999)}-{invoice_id}"
    
    # Random date in 2024
    base_date = datetime(2024, 1, 1)
    random_days = random.randint(0, 365)
    issue_date = base_date + timedelta(days=random_days)
    due_days = random.choice([30, 45, 60, None])  # None means no due date
    due_date = issue_date + timedelta(days=due_days) if due_days is not None else None
    
    currency = random.choice(currencies)
    
    # Generate line items
    num_items = random.choice([1, 2, 3, 3, 4, 5])  # More items = more diversity
    line_items = []
    subtotal = 0
    
    for i in range(num_items):
        if random.random() > 0.6:
            description = f"{random.choice(service_items)} - {random.randint(1, 100)} hours"
            quantity = random.randint(1, 100)
            unit_price = round(random.uniform(50, 500), 2)
        else:
            description = f"{random.choice(product_items)}"
            quantity = random.randint(1, 50)
            unit_price = round(random.uniform(10, 1000), 2)
        
        line_items.append({
            "description": description,
            "quantity": quantity,
            "unit_price": unit_price
        })
        subtotal += quantity * unit_price
    
    subtotal = round(subtotal, 2)
    
    # Tax handling: 30% chance of no tax
    if random.random() > 0.7:
        tax = None
        total = subtotal
    else:
        tax_rate = random.choice([0.05, 0.08, 0.10, 0.12, 0.15, 0.18])
        tax = round(subtotal * tax_rate, 2)
        total = round(subtotal + tax, 2)
    
    # Format as readable invoice text
    text = f"{vendor}\n"
    text += f"{'='*60}\n\n"
    text += f"INVOICE\n"
    text += f"Invoice Number: {inv_number}\n"
    text += f"Date: {issue_date.strftime('%B %d, %Y')}\n"
    if due_date:
        text += f"Due Date: {due_date.strftime('%B %d, %Y')}\n"
    text += f"\n"
    
    text += f"LINE ITEMS:\n"
    text += f"{'-'*60}\n"
    for item in line_items:
        text += f"{item['description']}\n"
        text += f"  Quantity: {item['quantity']}\n"
        text += f"  Unit Price: {item['unit_price']} {currency}\n\n"
    
    text += f"{'_'*60}\n"
    text += f"Subtotal: {subtotal} {currency}\n"
    if tax:
        text += f"Tax: {tax} {currency}\n"
    text += f"TOTAL: {total} {currency}\n"
    
    return {
        "text": text,
        "vendor": vendor,
        "invoice_number": inv_number,
        "date": issue_date.strftime("%Y-%m-%d"),
        "due_date": due_date.strftime("%Y-%m-%d") if due_date else None,
        "currency": currency,
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
        "line_items": line_items
    }

# ==============================================================================
# PO GENERATOR
# ==============================================================================

def generate_po(po_id):
    """Generate realistic synthetic purchase order"""
    buyer = random.choice(vendors)
    supplier = random.choice(suppliers)
    po_number = f"PO-{random.randint(1000, 9999)}-{po_id}"
    
    # Random date in 2024
    base_date = datetime(2024, 1, 1)
    random_days = random.randint(0, 365)
    issue_date = base_date + timedelta(days=random_days)
    delivery_days = random.choice([7, 14, 30, 45, None])  # None = no delivery date
    delivery_date = issue_date + timedelta(days=delivery_days) if delivery_days is not None else None
    
    currency = random.choice(currencies)
    
    # Generate items
    num_items = random.choice([1, 2, 3, 3, 4])
    items = []
    total = 0
    
    for i in range(num_items):
        item_name = f"{random.choice(product_items)} - Batch {i+1}"
        quantity = random.randint(5, 200)
        unit_price = round(random.uniform(10, 500), 2)
        
        items.append({
            "item_name": item_name,
            "quantity": quantity,
            "unit_price": unit_price
        })
        total += quantity * unit_price
    
    total = round(total, 2)
    
    # Format as readable PO text
    text = f"PURCHASE ORDER\n"
    text += f"{'='*60}\n\n"
    text += f"Buyer: {buyer}\n"
    text += f"Supplier: {supplier}\n"
    text += f"PO Number: {po_number}\n"
    text += f"Date: {issue_date.strftime('%B %d, %Y')}\n"
    if delivery_date:
        text += f"Delivery Date: {delivery_date.strftime('%B %d, %Y')}\n"
    text += f"\n"
    
    text += f"ITEMS:\n"
    text += f"{'-'*60}\n"
    for item in items:
        text += f"{item['item_name']}\n"
        text += f"  Quantity: {item['quantity']}\n"
        text += f"  Unit Price: {item['unit_price']} {currency}\n\n"
    
    text += f"{'_'*60}\n"
    text += f"TOTAL: {total} {currency}\n"
    
    return {
        "text": text,
        "buyer": buyer,
        "supplier": supplier,
        "po_number": po_number,
        "date": issue_date.strftime("%Y-%m-%d"),
        "delivery_date": delivery_date.strftime("%Y-%m-%d") if delivery_date else None,
        "currency": currency,
        "total": total,
        "items": items
    }

# ==============================================================================
# GENERATE AND SAVE
# ==============================================================================

print("\n[1/2] Generating 50 synthetic invoices...")
print("-" * 80)

invoices_metadata = []
for i in range(1, 51):
    invoice_data = generate_invoice(i)
    filename = f"data/raw_documents/invoices/inv_{i:03d}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(invoice_data["text"])
    
    # Store metadata for reference
    invoices_metadata.append({
        "file": filename,
        "ground_truth": {k: v for k, v in invoice_data.items() if k != "text"}
    })
    
    if i % 10 == 0:
        print(f"✓ Generated {i}/50 invoices")

print(f"✓ All 50 invoices generated")

print("\n[2/2] Generating 30 synthetic purchase orders...")
print("-" * 80)

pos_metadata = []
for i in range(1, 31):
    po_data = generate_po(i)
    filename = f"data/raw_documents/pos/po_{i:03d}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(po_data["text"])
    
    # Store metadata for reference
    pos_metadata.append({
        "file": filename,
        "ground_truth": {k: v for k, v in po_data.items() if k != "text"}
    })
    
    if i % 10 == 0:
        print(f"✓ Generated {i}/30 POs")

print(f"✓ All 30 POs generated")

# ==============================================================================
# SAVE METADATA (for reference during curation)
# ==============================================================================

print("\n[3/3] Saving metadata references...")
print("-" * 80)

all_metadata = {
    "invoices": invoices_metadata,
    "pos": pos_metadata
}

with open("data/generation_metadata.json", 'w', encoding='utf-8') as f:
    json.dump(all_metadata, f, indent=2)

print(f"✓ Metadata saved to data/generation_metadata.json")

# ==============================================================================
# SUMMARY
# ==============================================================================

print("\n" + "=" * 80)
print("GENERATION COMPLETE")
print("=" * 80)

print(f"\n✓ Generated 50 clean, realistic synthetic invoices")
print(f"✓ Generated 30 clean, realistic synthetic purchase orders")
print(f"✓ Total: 80 documents ready for manual curation")

print(f"\nNext steps:")
print(f"1. Review data/raw_documents/invoices/inv_001.txt and data/raw_documents/pos/po_001.txt")
print(f"2. For each document:")
print(f"   - Read the raw text")
print(f"   - Write JSON conforming to your schema")
print(f"   - Validate against schema checklist")
print(f"   - Add to data/curated_train.jsonl")
print(f"   - Log in data/curation_log.md")
print(f"3. Reference data/generation_metadata.json for expected structure (optional)")

print(f"\nEstimated curation time: 5-7 hours (manual JSON writing)")
print(f"Each example: ~4 minutes (read text, write JSON, validate, log)")