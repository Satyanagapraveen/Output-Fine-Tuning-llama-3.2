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