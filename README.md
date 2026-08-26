# Albanian LLM
Fine-tuning a large language model for the Albanian language — one of the most underserved languages in NLP.

## Project Goal
Train a high-quality Albanian language model by fine-tuning an open-source LLM (Qwen2.5-7B) on a curated Albanian corpus, then benchmark it against existing multilingual models.

---

## Models

| Model | Description | Link |
|---|---|---|
| albanian-qwen2.5-7b | Base fine-tune on 10k Albanian documents | [🤗 HuggingFace](https://huggingface.co/GzimJusufi/albanian-qwen2.5-7b) |
| albanian-qwen2.5-7b-instruct | Instruction-tuned on 230 Albanian Q&A pairs | [🤗 HuggingFace](https://huggingface.co/GzimJusufi/albanian-qwen2.5-7b-instruct) |

---

## Dataset

| Source | Size |
|---|---|
| Albanian Wikipedia | — |
| mC4 Albanian | — |
| Helsinki-NLP | — |
| **Training subset** | **10,000 documents** |
| albanian-instructions | 230 Albanian instruction pairs (self-created) |

---

## Results

**Starting loss:** 2.861 → **Final loss:** 1.714  
**Training time:** ~2h 46m on Tesla T4

### Evaluation Results

| Model | Perplexity |
|---|---|
| Qwen2.5-7B (base) | 18.74 |
| Albanian fine-tune (ours) | 7.88 |
| **Improvement** | **58.0%** |

Evaluated on held-out Albanian text.

---

## Qualitative Examples

**Prompt:** `"Shqipëria është një vend në"`

| | Output |
|---|---|
| Base model | *...mixed language output, inconsistent Albanian...* ❌ |
| Fine-tuned | *Evropën Juglindore, me kryeqytet Tiranën. Shqipëria kufizohet me Malin e Zi në veri...* ✅ |

**Prompt:** `"Tirana është kryeqyteti"`

| | Output |
|---|---|
| Base model | *...Translate this to English?* ❌ |
| Fine-tuned | *i Shqipërisë dhe qyteti më i madh i vendit, me një popullsi prej rreth 800,000 banorësh...* ✅ |

**Prompt:** `"Gjuha shqipe është"`

| | Output |
|---|---|
| Base model | *...generic multilingual filler...* ❌ |
| Fine-tuned | *një gjuhë indoevropiane që flitet kryesisht në Shqipëri, Kosovë dhe Maqedoninë e Veriut...* ✅ |

---

## Stack

- Python 3.11, PyTorch 2.10, CUDA 13.2
- HuggingFace Transformers + Datasets
- PEFT (QLoRA), TRL, Unsloth
- Weights & Biases (experiment tracking)

---

## Progress

- ✅ Phase 1 — Data collection
- ✅ Phase 2 — Data cleaning
- ✅ Phase 3 — Base model selection (Qwen2.5-7B)
- ✅ Phase 4 — Fine-tuning
- ✅ Phase 5 — Evaluation & benchmarking
- ✅ Phase 6 — Instruction tuning (230 Q&A pairs)
- 🔄 Phase 7 — Demo & deployment

---

## Hardware

NVIDIA RTX 5070 Laptop GPU (8GB VRAM), CUDA 13.2  
Training on Tesla T4 (Google Colab)

---

## Related Project

This is part of a low-resource NLP series covering Balkan languages.  
👉 [Macedonian LLM](https://github.com/gzimjusufi/macedonian-llm) — 51% perplexity improvement on Macedonian (Qwen2.5-7B)
