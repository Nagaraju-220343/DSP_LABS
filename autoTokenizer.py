auto_tokenizer=AutoTokenizer.from_pretrained('gpt2')
auto_tokenizer.pad_token = auto_tokenizer.eos_token # Set pad_token to eos_token
def tokenize(row):
  return auto_tokenizer(row['sentence'])

tokenized_train_dataset=train_dataset.map(tokenize,remove_columns=['source','sentence'])
tokenized_test_dataset=test_dataset.map(tokenize,remove_columns=['source','sentence'])
