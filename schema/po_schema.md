# Purchase Order Schema Documentation

## Purpose

This schema defines the required JSON structure for all purchase order (PO) training examples.
Every training example's output must conform to this schema exactly.
This ensures the fine-tuned model learns a consistent output format for PO extraction.

## Required Fields

### buyer

- **Description**: The company or entity that is purchasing (the organization creating the PO).
- **Data Type**: string
- **Format**: Proper capitalization (e.g., "Acme Corporation", "Global Tech Solutions")
- **Handling when absent**: Should NOT be null in any PO. If unclear, reject the example.
- **Example values**: "Acme Corporation", "Tech Ventures Ltd", "Manufacturing Inc."

### supplier

- **Description**: The company or entity that will supply the goods/services (the vendor receiving the PO).
- **Data Type**: string
- **Format**: Proper capitalization (e.g., "ABC Supplies Inc.", "XYZ Manufacturing")
- **Handling when absent**: Should NOT be null. If no supplier is specified, reject the example.
- **Example values**: "ABC Supplies Inc.", "Global Components Ltd", "Tech Parts Co."

### po_number

- **Description**: The unique identifier assigned to this purchase order by the buyer.
- **Data Type**: string
- **Format**: Can be alphanumeric (e.g., "PO-2024-001", "20240315-PO", "PO123456")
- **Handling when absent**: Should NOT be null. If no PO number is visible, reject the example.
- **Example values**: "PO-2024-001", "PO/2024/5678", "20240401-PO-1234"

### date

- **Description**: The date the purchase order was issued.
- **Data Type**: string in YYYY-MM-DD format
- **Format**: ISO 8601 (e.g., "2024-03-15")
- **Handling when absent**: Should NOT be null. If date is ambiguous or missing, reject the example.
- **Example values**: "2024-03-15", "2024-12-01", "2024-01-31"

### delivery_date

- **Description**: The expected date by which the ordered goods/services should be delivered.
- **Data Type**: string in YYYY-MM-DD format OR null
- **Format**: ISO 8601 (e.g., "2024-04-15") or null if not specified in the document
- **Handling when absent**: Use null (not empty string, not omitted from JSON)
- **Example values**: "2024-04-15", null

### currency

- **Description**: The 3-letter ISO 4217 currency code for the PO amount.
- **Data Type**: string (exactly 3 uppercase letters)
- **Format**: ISO 4217 standard (e.g., "USD", "GBP", "EUR", "INR", "JPY")
- **Handling when absent**: Should NOT be null. If currency is unclear, assume "USD" only if explicitly stated; otherwise reject.
- **Example values**: "USD", "GBP", "EUR", "INR", "JPY", "CAD"

### total

- **Description**: The total amount of the purchase order (sum of all item line amounts).
- **Data Type**: float (not string)
- **Format**: Numeric value (e.g., 5000.00, 25000.50, 100.00)
- **Handling when absent**: Should NOT be null. Always present in valid PO.
- **Example values**: 5000.00, 25000.50, 100.00

### items

- **Description**: Array of individual items (products/services) being ordered in the PO.
- **Data Type**: array of objects
- **Format**: Each object must contain:
  - **item_name** (string): Name/description of the item being ordered (e.g., "Steel Bolts M8", "Monthly Consulting Services")
  - **quantity** (float): How many units are ordered (e.g., 100, 2.5, 50)
  - **unit_price** (float): Price per unit (e.g., 25.00, 500.00, 150.50)
- **Handling when absent**: Should NOT be null. Even a single-item PO must have items as an array with one object.
- **Example structure**:

```json
"items": [
  {
    "item_name": "Steel Bolts M8",
    "quantity": 100,
    "unit_price": 25.00
  },
  {
    "item_name": "Stainless Steel Washers",
    "quantity": 500,
    "unit_price": 5.00
  }
]
```

## Complete Example (With All Fields)

```json
{
  "buyer": "Acme Manufacturing Corp",
  "supplier": "Global Components Ltd",
  "po_number": "PO-2024-0001",
  "date": "2024-03-15",
  "delivery_date": "2024-04-30",
  "currency": "USD",
  "total": 5500.0,
  "items": [
    {
      "item_name": "Steel Bolts M8",
      "quantity": 100,
      "unit_price": 25.0
    },
    {
      "item_name": "Stainless Steel Washers",
      "quantity": 500,
      "unit_price": 5.0
    },
    {
      "item_name": "Shipping and Handling",
      "quantity": 1,
      "unit_price": 500.0
    }
  ]
}
```

## Complete Example (With Missing Optional Fields)

```json
{
  "buyer": "Tech Ventures International",
  "supplier": "Quick Supply Solutions",
  "po_number": "PO/2024/5678",
  "date": "2024-03-20",
  "delivery_date": null,
  "currency": "EUR",
  "total": 3500.0,
  "items": [
    {
      "item_name": "Software License - 12 months",
      "quantity": 5,
      "unit_price": 700.0
    }
  ]
}
```
## Validation Checklist

Before adding any PO example to your training dataset, verify:

1. [ ] **All required keys present?** (buyer, supplier, po_number, date, delivery_date, currency, total, items)
2. [ ] **Data types correct?** (strings are strings, floats are floats, not wrapped in quotes)
3. [ ] **Dates in YYYY-MM-DD format?** (not "March 15, 2024", not "15/03/2024")
4. [ ] **Currency is exactly 3 uppercase letters?** (not "euros", not "EUR " with trailing space)
5. [ ] **Floats have no quotes?** (5000.00, not "5000.00")
6. [ ] **null values used, not empty strings or 0?** (null, not "", not 0.00)
7. [ ] **items is an array?** (even with 1 item: [{...}], not {...})
8. [ ] **Each item has item_name, quantity, unit_price?** (all three, always)
9. [ ] **Total matches sum of all item amounts?** (Mathematically correct, or documented if not)

## Notes on Edge Cases

- **Total ≠ Sum of item prices**: Some POs show a calculated total that doesn't match items due to discounts, freight adjustments, or taxes. In such cases, use the total *as written in the document*, not calculated. Document the discrepancy in your curation log.
- **Multiple delivery dates**: If a PO specifies different delivery dates for different items, reject the example (ambiguous ground truth for a single delivery_date field).
- **Negative amounts (returns/credits)**: Handle as floats (e.g., -100.00). Include them in items if they appear as line items. This is rare for POs but may occur for order cancellations.
- **Currency mismatch**: If a document shows amounts in multiple currencies, reject the example (ambiguous ground truth).
- **Buyer or Supplier unclear**: If the document does not clearly identify both the buyer and supplier, reject the example. Do not assume or infer.