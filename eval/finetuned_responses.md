FastLanguageModel.for_inference(model)

# A fresh test document the model hasn't seen
test_text = """
TechCorp Solutions
INVOICE: TC-9921
Date: 2024-08-15
Due: 2024-09-15

- Database Migration | Qty: 1 | 4500.00 USD
- Cloud Hosting (1yr) | Qty: 1 | 1200.00 USD

Total Due: 5700.00 USD
"""

inputs = tokenizer(
[
    prompt_template.format(
        instruction="Extract all fields as JSON. No explanation, no markdown, no code fences.",
        input=test_text,
        output="" # Leave output blank for generation
    )
], return_tensors = "pt").to("cuda")

print("Generating extraction...")
outputs = model.generate(**inputs, max_new_tokens = 512, use_cache = True)
print("\n--- FINE-TUNED MODEL OUTPUT ---")
print(tokenizer.batch_decode(outputs, skip_special_tokens = True)[0].split("assistant\n")[-1])


--- FINE-TUNED MODEL OUTPUT ---
{"vendor": "TechCorp Solutions", "invoice_number": "TC-9921", "date": "2024-08-15", "due_date": "2024-09-15", "due_date_in_days": 90, "line_items": [{"description": "Database Migration", "quantity": 1, "unit_price": 4500.0}, {"description": "Cloud Hosting (1yr)", "quantity": 1, "unit_price": 1200.0}], "total": 5700.0}