
"""
GPT-2 Text Generation
Training script for Google Colab GPU.
"""

import torch
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    Trainer,
    TrainingArguments,
    DataCollatorForLanguageModeling
)

MODEL_NAME = "gpt2"
DATASET_PATH = "dataset/training_data.txt"
OUTPUT_DIR = "./gpt2-finetuned"

print("Loading GPT-2...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

tokenizer.pad_token = tokenizer.eos_token
model.config.pad_token_id = tokenizer.pad_token_id

# Read dataset
with open(DATASET_PATH, "r", encoding="utf-8") as file:
    text = file.read()

paragraphs = [
    p.strip() for p in text.split("\n\n") if p.strip()
]

dataset = Dataset.from_dict({"text": paragraphs})

# Tokenize dataset
def tokenize_function(examples):
    return tokenizer(
        examples["text"],
        truncation=True,
        padding="max_length",
        max_length=128
    )

tokenized_dataset = dataset.map(
    tokenize_function,
    batched=True,
    remove_columns=["text"]
)

data_collator = DataCollatorForLanguageModeling(
    tokenizer=tokenizer,
    mlm=False
)

training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    num_train_epochs=5,
    per_device_train_batch_size=2,
    learning_rate=5e-5,
    weight_decay=0.01,
    logging_steps=1,
    save_strategy="epoch",
    fp16=torch.cuda.is_available(),
    report_to="none"
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    data_collator=data_collator
)

print("Starting training...")
trainer.train()

trainer.save_model("./gpt2-final-model")
tokenizer.save_pretrained("./gpt2-final-model")

print("Training completed successfully!")
