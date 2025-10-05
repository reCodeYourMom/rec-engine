import os
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

MODEL_ROOT = os.getenv('MODEL_ROOT', 'models/lora')

def load_lora_model(version: str):
    path = os.path.join(MODEL_ROOT, version)
    tokenizer = AutoTokenizer.from_pretrained(path)
    base_model = AutoModelForCausalLM.from_pretrained(path, device_map='auto')
    model = PeftModel.from_pretrained(base_model, path)
    model.eval()
    return model, tokenizer