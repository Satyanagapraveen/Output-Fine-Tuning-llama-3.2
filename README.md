# Llama 3.2 Structured Data Extraction Fine-Tuning

## Objective
This project fine-tunes Llama-3.2-3B using LoRA to reliably extract structured JSON data from unstructured business documents (Invoices and Purchase Orders), ensuring the output strictly adheres to predefined schemas.

## Infrastructure & Configuration
Due to local hardware constraints (16GB CPU-only), training was pivoted to a Google Colab T4 GPU environment utilizing the Unsloth framework for optimized 4-bit quantization and rapid LoRA training.

**Hyperparameters:**
* **Method:** LoRA (Parameter-Efficient Fine-Tuning)
* **Rank (r):** 16 (Balances capturing schema complexity without memory bloat)
* **Alpha:** 32 (Standard 2x rank scaling)
* **Learning Rate:** 2e-4
* **Epochs:** 3.0 (Sufficient to learn JSON formatting without overfitting)
* **Batch Size:** 2 (with 4 gradient accumulation steps)

## Methodology
1. **Schema Design:** Defined strict JSON outputs with hard rules for missing fields (forcing `null` instead of hallucinations) and standardized formats (ISO dates, 3-letter currencies).
2. **Data Curation:** Compiled a dataset of JSONL pairs mapping unstructured text directly to schema-compliant JSON.
3. **Training:** Executed Supervised Fine-Tuning (SFT) focusing on mapping the input strings to the exact JSON structure.

## File Structure
* `/schema`: Contains the strict Markdown rules for JSON extraction.
* `/data`: Contains the `curated_train.jsonl` dataset used for fine-tuning.
* `/screenshots`: Evidence of training configuration and the loss curve.
* `/eval`: Contains the post-training extraction results.