---
title: Albanian Llm Demo
emoji: 🦅
colorFrom: red
colorTo: black
sdk: gradio
sdk_version: 6.9.0
app_file: app.py
pinned: false
license: mit
---

# Albanian LLM — Fine-tuned Qwen2.5-7B

A fine-tuned version of [Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B) on Albanian language data, achieving a **58% perplexity improvement** over the base model (18.74 → 7.88).

## About

This is part of a low-resource NLP research project focused on Balkan languages. The same fine-tuning pipeline was previously applied to Macedonian ([see Macedonian LLM](https://huggingface.co/GzimJusufi/macedonian-qwen2.5-7b)).

- **Base model:** Qwen/Qwen2.5-7B
- **Fine-tuned on:** ~10,000 Albanian documents
- **Method:** QLoRA via Unsloth
- **Perplexity:** 18.74 → 7.88 (58% reduction)

## Usage

Type any Albanian text and the model will continue it.

## Author

[Gëzim Jusufi](https://huggingface.co/GzimJusufi) — AI/ML Engineer & NLP Researcher

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
