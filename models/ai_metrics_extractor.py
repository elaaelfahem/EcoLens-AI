import os
import json
import torch
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
    TrainingArguments,
    Trainer,
    DataCollatorForTokenClassification,
    pipeline
)

# 1. SETUP LABELS
LABELS = ["O", "B-METRIC", "I-METRIC", "B-VALUE", "I-VALUE", "B-UNIT", "I-UNIT", "B-TIME", "I-TIME"]
id2label = {i: label for i, label in enumerate(LABELS)}
label2id = {label: i for i, label in enumerate(LABELS)}

# 2. INITIALIZE MODEL & TOKENIZER
MODEL_NAME = "climatebert/distilroberta-base-climate-f"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, add_prefix_space=True)
model = AutoModelForTokenClassification.from_pretrained(
    MODEL_NAME, 
    num_labels=len(LABELS), 
    id2label=id2label, 
    label2id=label2id
)

# 3. LOAD JSON DATA
with open('esg_dataset.json', 'r') as f:
    data_list = json.load(f)

formatted_data = {
    "tokens": [x["tokens"] for x in data_list],
    "ner_tags": [x["ner_tags"] for x in data_list]
}
raw_ds = Dataset.from_dict(formatted_data).train_test_split(test_size=0.2)

# 4. PREPROCESS
def align_labels(examples):
    tokenized = tokenizer(examples["tokens"], is_split_into_words=True, truncation=True, padding="max_length", max_length=64)
    all_labels = []
    for i, labels in enumerate(examples["ner_tags"]):
        word_ids = tokenized.word_ids(batch_index=i)
        label_ids = [labels[w] if w is not None else -100 for w in word_ids]
        all_labels.append(label_ids)
    tokenized["labels"] = all_labels
    return tokenized

train_ds = raw_ds["train"].map(align_labels, batched=True)
test_ds = raw_ds["test"].map(align_labels, batched=True)

# 5. TRAIN
args = TrainingArguments(
    output_dir="./results",
    evaluation_strategy="epoch",
    learning_rate=5e-5,
    per_device_train_batch_size=4,
    num_train_epochs=20, # Higher epochs for small datasets
    weight_decay=0.01,
    report_to="none"
)

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=train_ds,
    eval_dataset=test_ds,
    data_collator=DataCollatorForTokenClassification(tokenizer)
)

trainer.train()

# 6. SAVE & INFERENCE
model.save_pretrained("./models/esg_model_v1")
tokenizer.save_pretrained("./models/esg_model_v1")

print("\n--- TEST EXTRACTION ---")
nlp = pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy="simple")
text = "The group recycled 250 tons of plastic waste in 2023."
for ent in nlp(text):
    print(f"{ent['word']:<20} | {ent['entity_group']} ({ent['score']:.2f})")