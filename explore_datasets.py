# explore_datasets.py
# Purpose: Quickly explore Hugging Face datasets and extract sample documents
# No need to load in browser — this loads data locally and prints it

from datasets import load_dataset
import json

print("=" * 80)
print("DATASET EXPLORATION SCRIPT")
print("=" * 80)

# ==============================================================================
# PART 1: Explore CORD Dataset (Invoices/Receipts)
# ==============================================================================

print("\n" + "=" * 80)
print("LOADING CORD DATASET (naver-clova-ix/cord-v2)")
print("=" * 80)

try:
    # Load only the training split, limit to first 5 examples
    cord_dataset = load_dataset("naver-clova-ix/cord-v2", split="train", streaming=True)
    
    print(f"\nCORD Dataset loaded successfully!")
    print(f"Exploring first 5 examples from CORD...\n")
    
    # Iterate through first 5 examples
    for idx, example in enumerate(cord_dataset.take(5)):
        print(f"\n{'='*80}")
        print(f"CORD Example {idx + 1}")
        print(f"{'='*80}")
        
        # Print all fields in the example
        print(f"Available fields: {list(example.keys())}")
        
        # Print ground truth (structured data)
        if "ground_truth" in example:
            print(f"\nGround Truth (Structured Data):")
            print(json.dumps(json.loads(example["ground_truth"]), indent=2))
        
        # If there's raw text, print it
        if "text" in example:
            print(f"\nRaw Text:")
            print(example["text"][:500])  # First 500 chars
        
        # Print image info if available
        if "image" in example:
            print(f"\nImage: Available (not displayed in text)")

except Exception as e:
    print(f"Error loading CORD: {e}")

# ==============================================================================
# PART 2: Explore SROIE Dataset (Receipts with OCR)
# ==============================================================================

print("\n" + "=" * 80)
print("LOADING SROIE DATASET (haocf/SROIE2019)")
print("=" * 80)

try:
    sroie_dataset = load_dataset("haocf/SROIE2019", split="train", streaming=True)
    
    print(f"\nSROIE Dataset loaded successfully!")
    print(f"Exploring first 5 examples from SROIE...\n")
    
    for idx, example in enumerate(sroie_dataset.take(5)):
        print(f"\n{'='*80}")
        print(f"SROIE Example {idx + 1}")
        print(f"{'='*80}")
        
        print(f"Available fields: {list(example.keys())}")
        
        # Print the text field
        if "text" in example:
            print(f"\nRaw OCR Text:")
            print(example["text"])
        
        # Print entities if available
        if "entities" in example:
            print(f"\nExtracted Entities:")
            print(json.dumps(example["entities"], indent=2))

except Exception as e:
    print(f"Error loading SROIE: {e}")

# ==============================================================================
# PART 3: Explore katanaml Dataset (Invoices and POs)
# ==============================================================================

print("\n" + "=" * 80)
print("LOADING KATANAML DATASET (katanaml-org/invoices-donut-data-v1)")
print("=" * 80)

try:
    katanaml_dataset = load_dataset("katanaml-org/invoices-donut-data-v1", split="train", streaming=True)
    
    print(f"\nKatanaml Dataset loaded successfully!")
    print(f"Exploring first 5 examples from Katanaml...\n")
    
    for idx, example in enumerate(katanaml_dataset.take(5)):
        print(f"\n{'='*80}")
        print(f"Katanaml Example {idx + 1}")
        print(f"{'='*80}")
        
        print(f"Available fields: {list(example.keys())}")
        
        # Print ground truth (structured JSON)
        if "ground_truth" in example:
            print(f"\nGround Truth (Structured JSON):")
            try:
                gt = json.loads(example["ground_truth"])
                print(json.dumps(gt, indent=2))
            except:
                print(example["ground_truth"])
        
        # Print document text if available
        if "text" in example:
            print(f"\nRaw Text:")
            print(example["text"][:500])

except Exception as e:
    print(f"Error loading Katanaml: {e}")

# ==============================================================================
# PART 4: Summary
# ==============================================================================

print("\n" + "=" * 80)
print("EXPLORATION COMPLETE")
print("=" * 80)
print("\nNext steps:")
print("1. Review the examples printed above")
print("2. Understand the raw text format in each dataset")
print("3. Identify which datasets have invoices vs. POs")
print("4. Start manual curation in data/curated_train.jsonl")