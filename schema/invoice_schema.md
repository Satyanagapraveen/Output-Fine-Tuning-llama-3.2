# Invoice Schema Documentation

## Purpose

This schema defines the required JSON structure for all invoice training examples.
Every training example's output must conform to this schema exactly.
This ensures the fine-tuned model learns a consistent output format.

## Required Fields

### vendor

- **Description**: The company or entity that issued the invoice.
- **Data Type**: string
- **Format**: Proper capitalization (e.g., "Tata Steel Ltd.", "Reliance Industries")
- **Handling when absent**: Should NOT be null in any invoice. If unclear, reject the example.
- **Example values**: "Tata Steel", "Infosys", "TCS", "Microsoft India Pvt Ltd"

### invoice_number

- **Description**: The unique identifier assigned to this invoice by the vendor.
- **Data Type**: string
- **Format**: Can be alphanumeric (e.g., "INV-2024-001", "20240315-ABC", "123456")
- **Handling when absent**: Should NOT be null. If no invoice number is visible, reject the example.
- **Example values**: "INV-2024-001", "2024-00456", "SC/2024/1234"

### date

- **Description**: The date the invoice was issued.
- **Data Type**: string in YYYY-MM-DD format
- **Format**: ISO 8601 (e.g., "2024-03-15")
- **Handling when absent**: Should NOT be null. If date is ambiguous or missing, reject the example.
- **Example values**: "2024-03-15", "2024-12-01", "2024-01-31"

### due_date

- **Description**: The date by which payment is due.
- **Data Type**: string in YYYY-MM-DD format OR null
- **Format**: ISO 8601 (e.g., "2024-04-15") or null if not specified in the document
- **Handling when absent**: Use null (not empty string, not omitted from JSON)
- **Example values**: "2024-04-15", null

### currency

- **Description**: The 3-letter ISO 4217 currency code.
- **Data Type**: string (exactly 3 uppercase letters)
- **Format**: ISO 4217 standard (e.g., "USD", "GBP", "EUR", "INR", "JPY")
- **Handling when absent**: Should NOT be null. If currency is unclear, assume "USD" only if explicitly stated; otherwise reject.
- **Example values**: "USD", "GBP", "EUR", "INR", "JPY", "CAD"

### subtotal

- **Description**: The sum of line item amounts before tax.
- **Data Type**: float (not string)
- **Format**: Numeric value, can have up to 2 decimal places (e.g., 1234.50, 100.00, 50)
- **Handling when absent**: Should NOT be null. If only total is provided and tax is unknown, set subtotal = total.
- **Example values**: 1234.50, 5000.00, 99.99

### tax

- **Description**: The tax amount (VAT, GST, sales tax, etc.) added to the invoice.
- **Data Type**: float (not string) OR null
- **Format**: Numeric value (e.g., 234.50) or null if not specified or tax is zero
- **Handling when absent**: Use null (not 0.00, not empty string)
- **Note**: If a document explicitly states "Tax: 0%" or "No tax", use null (not 0.00) to indicate the field was not applicable, not that it was calculated as zero.
- **Example values**: 234.50, 500.00, null

### total

- **Description**: The final amount due (subtotal + tax).
- **Data Type**: float (not string)
- **Format**: Numeric value (e.g., 1468.50, 5500.00)
- **Handling when absent**: Should NOT be null. Always present in valid invoice.
- **Example values**: 1468.50, 5500.00, 99.99

### line_items

- **Description**: Array of individual line items (products/services) listed in the invoice.
- **Data Type**: array of objects
- **Format**: Each object must contain:
  - **description** (string): What was sold (e.g., "Consulting Services - March 2024", "Product X - 10 units")
  - **quantity** (float): How many units (e.g., 10, 1.5, 100)
  - **unit_price** (float): Price per unit (e.g., 100.00, 50.50)
- **Handling when absent**: Should NOT be null. Even a single-item invoice must have line_items as an array with one object.
- **Example structure**:

```json
"line_items": [
  {
    "description": "Consulting Services - March 2024",
    "quantity": 1,
    "unit_price": 5000.00
  },
  {
    "description": "Software License - Annual",
    "quantity": 2,
    "unit_price": 234.50
  }
]
```

## Complete Example (With All Fields)

```json
{
  "vendor": "Tata Steel Ltd.",
  "invoice_number": "INV-2024-0001",
  "date": "2024-03-15",
  "due_date": "2024-04-15",
  "currency": "USD",
  "subtotal": 4550.0,
  "tax": 500.0,
  "total": 5050.0,
  "line_items": [
    {
      "description": "Steel Coils - Grade A",
      "quantity": 10,
      "unit_price": 450.0
    },
    {
      "description": "Delivery Charges",
      "quantity": 1,
      "unit_price": 50.0
    }
  ]
}
```

## Complete Example (With Missing Optional Fields)

```json
{
  "vendor": "Reliance Industries",
  "invoice_number": "REL-2024-5678",
  "date": "2024-03-20",
  "due_date": null,
  "currency": "INR",
  "subtotal": 10000.0,
  "tax": null,
  "total": 10000.0,
  "line_items": [
    {
      "description": "Consulting Hours - 40 hours",
      "quantity": 40,
      "unit_price": 250.0
    }
  ]
}
```
## Validation Checklist

Before adding any invoice example to your training dataset, verify:

1. [ ] **All required keys present?** (vendor, invoice_number, date, due_date, currency, subtotal, tax, total, line_items)
2. [ ] **Data types correct?** (strings are strings, floats are floats, not wrapped in quotes)
3. [ ] **Dates in YYYY-MM-DD format?** (not "March 15, 2024", not "15/03/2024")
4. [ ] **Currency is exactly 3 uppercase letters?** (not "us dollar", not "USD " with trailing space)
5. [ ] **Floats have no quotes?** (5000.00, not "5000.00")
6. [ ] **null values used, not empty strings or 0?** (null, not "", not 0.00)
7. [ ] **line_items is an array?** (even with 1 item: [{...}], not {...})
8. [ ] **Each line item has description, quantity, unit_price?** (all three, always)
9. [ ] **Subtotal + Tax = Total?** (Mathematically correct, or documented if not)

## Notes on Edge Cases

- **Subtotal ≠ Sum of line items**: Some invoices show a calculated subtotal that doesn't match line items due to discounts. In such cases, use the subtotal *as written in the document*, not calculated. Document the discrepancy in your curation log.
- **Multiple tax types**: If an invoice shows multiple taxes (VAT + GST), sum them into a single `tax` field.
- **Negative amounts (credits/adjustments)**: Handle as floats (e.g., -100.00). Include them in line_items if they appear as line items.
- **Currency mismatch**: If a document shows amounts in multiple currencies, reject the example (ambiguous ground truth).