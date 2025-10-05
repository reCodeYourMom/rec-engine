import argparse
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import get_peft_config, get_peft_model, LoraConfig, TaskType, prepare_model_for_int8_training
from datasets import load_dataset
import torch

def fine_tune(args):
    tokenizer = AutoTokenizer.from_pretrained(args.base_model)
    model = AutoModelForCausalLM.from_pretrained(
        args.base_model,
        load_in_8bit=True,
        device_map="auto"
    )
    model = prepare_model_for_int8_training(model)

    peft_config = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        inference_mode=False,
        r=args.r,
        lora_alpha=args.alpha,
        lora_dropout=args.dropout
    )
    model = get_peft_model(model, peft_config)

    ds = load_dataset('json', data_files={'train': args.train_data})['train']
    def tokenize(example): return tokenizer(example['text'], truncation=True, padding='max_length', max_length=args.max_length)
    ds = ds.map(tokenize, batched=True)
    ds.set_format(type='torch', columns=['input_ids','attention_mask'])

    trainer = torch.nn.parallel.DistributedDataParallel if False else None  # for simplicity, single-GPU training
    model.train()
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr)
    dataloader = torch.utils.data.DataLoader(ds, batch_size=args.batch_size, shuffle=True)
    for epoch in range(args.epochs):
        for batch in dataloader:
            outputs = model(**batch)
            loss = outputs.loss
            loss.backward()
            optimizer.step()
            optimizer.zero_grad()
        print(f"Epoch {epoch} Loss: {loss.item()}")

    save_dir = f"../models/lora/{args.version}"
    model.save_pretrained(save_dir)
    tokenizer.save_pretrained(save_dir)
    print(f"Saved LoRA model to {save_dir}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--base_model', type=str, default='gpt2')
    parser.add_argument('--train_data', type=str, required=True)
    parser.add_argument('--version', type=str, default='v0.1')
    parser.add_argument('--r', type=int, default=8)
    parser.add_argument('--alpha', type=int, default=16)
    parser.add_argument('--dropout', type=float, default=0.05)
    parser.add_argument('--batch_size', type=int, default=8)
    parser.add_argument('--lr', type=float, default=3e-4)
    parser.add_argument('--epochs', type=int, default=3)
    parser.add_argument('--max_length', type=int, default=128)
    args = parser.parse_args()
    fine_tune(args)