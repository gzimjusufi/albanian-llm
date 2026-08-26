import torch
import gradio as gr
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import PeftModel

BASE_MODEL = "Qwen/Qwen2.5-7B"
FINETUNED_MODEL = "GzimJusufi/albanian-qwen2.5-7b"

print("Loading model...")
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    quantization_config=BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_quant_type="nf4",
    ),
    device_map="auto",
)
model = PeftModel.from_pretrained(model, FINETUNED_MODEL)
model.eval()
print("Model ready!")

def generate(prompt, max_new_tokens=200, temperature=0.7):
    inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            do_sample=True,
            top_p=0.9,
            repetition_penalty=1.1,
        )
    response = tokenizer.decode(
        outputs[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )
    return response

demo = gr.Interface(
    fn=generate,
    inputs=[
        gr.Textbox(
            label="Shkruaj tekst në shqip",
            placeholder="Shkruaj diçka në gjuhën shqipe...",
            lines=3
        ),
        gr.Slider(50, 300, value=200, label="Max tokens"),
        gr.Slider(0.1, 1.0, value=0.7, label="Temperature"),
    ],
    outputs=gr.Textbox(label="Përgjigja", lines=5),
    title="Modeli Gjuhësor Shqip",
    description="Fine-tuned Qwen2.5-7B në gjuhën shqipe. Shkruaj tekst dhe modeli do të vazhdojë.",
    examples=[
        ["Shqipëria është një vend në"],
        ["Tirana është kryeqyteti"],
        ["Gjuha shqipe është"],
    ]
)

demo.launch()
