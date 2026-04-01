# Invoice & Purchase Order Curation Log

## Overview
This log documents the curation process for the training dataset.
- Total invoices curated: 50
- Total POs curated: 30
- Total examples: 80
- Curation period: [Start Date] to [End Date]

## Curation Log Format

| example_id | document_type | source_dataset | source_record_id | kept_or_rejected | reason | schema_issues_found | notes |
|---|---|---|---|---|---|---|---|
| INV-001 | invoice | CORD | cord_00001 | KEPT | High quality, clear fields, diverse layout | None | Multi-item invoice with 3 line items |
| INV-002 | invoice | CORD | cord_00002 | REJECTED | Ambiguous vendor name, unclear date | Vendor field unclear | Document is OCR'd with poor quality |

## Legend for Columns

- **example_id**: Unique identifier (INV-001 to INV-050 for invoices, PO-001 to PO-030 for POs)
- **document_type**: "invoice" or "po"
- **source_dataset**: Which Hugging Face dataset (CORD, SROIE, DocVQA, katanaml)
- **source_record_id**: The record ID from the original dataset
- **kept_or_rejected**: KEPT or REJECTED
- **reason**: Why you kept or rejected (e.g., "Clear fields, matches schema", "Ambiguous ground truth", "Missing required field")
- **schema_issues_found**: Any schema violations or edge cases (e.g., "Tax field missing, set to null", "Subtotal mismatch documented", "None")
- **notes**: Additional observations (e.g., "Currency: GBP", "No due_date specified", "3 line items for diversity")

## Diversity Tracking

### Invoice Diversity Checklist
- [ ] At least 10 invoices with single line item
- [ ] At least 15 invoices with 3+ line items
- [ ] At least 15 invoices with missing due_date (due_date: null)
- [ ] At least 10 invoices with missing tax (tax: null)
- [ ] At least 5 invoices with currencies other than USD
  - [ ] 1+ in GBP
  - [ ] 1+ in EUR
  - [ ] 1+ in INR
  - [ ] 1+ in JPY
- [ ] Diverse vendor types: manufacturing, services, retail, tech
- [ ] Diverse layouts: columnar, bulleted, tabular

### PO Diversity Checklist
- [ ] At least 5 POs with single item
- [ ] At least 10 POs with 3+ items
- [ ] At least 8 POs with missing delivery_date (delivery_date: null)
- [ ] At least 3 POs with currencies other than USD
- [ ] Diverse supplier types

## Curation Log Entries

### INVOICES

| example_id | document_type | source_dataset | source_record_id | kept_or_rejected | reason | schema_issues_found | notes |
|---|---|---|---|---|---|---|---|
| [To be filled during curation] | | | | | | | |

### PURCHASE ORDERS

| example_id | document_type | source_dataset | source_record_id | kept_or_rejected | reason | schema_issues_found | notes |
|---|---|---|---|---|---|---|---|
| [To be filled during curation] | | | | | | | |

## Summary Statistics

- **Total examples reviewed**: (to be updated)
- **Total examples kept**: (to be updated)
- **Total examples rejected**: (to be updated)
- **Acceptance rate**: (to be updated)
- **Examples with null optional fields**: (to be updated)
- **Examples with 3+ items**: (to be updated)
- **Examples with non-USD currency**: (to be updated)