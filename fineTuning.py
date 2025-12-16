from transformers import AutoModelForCausalLM
model = AutoModelForCausalLM.from_pretrained('gpt2')

data_collator = DataCollatorForLanguageModeling(tokenizer=auto_tokenizer, mlm=False)

training_args = TrainingArguments(
    output_dir='output',
    num_train_epochs=1,
    per_device_train_batch_size=1,
    per_device_eval_batch_size=8,
    eval_steps=50,
    logging_steps=50,
    gradient_accumulation_steps=4,
    prediction_loss_only=True,
    report_to="none" # This disables wandb logging
)
trainer = Trainer(model=model,
                  args=training_args,
                  train_dataset=tokenized_train_dataset,
                  eval_dataset=tokenized_test_dataset,
                  data_collator=data_collator)
trainer.train()
trainer.evaluate()
