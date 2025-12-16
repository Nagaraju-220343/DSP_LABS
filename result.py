device_index = (model.device.index
if model.device.type != 'cpu'
else -1)
gpt2_gen = pipeline('text-generation',
                    model=model,
                    tokenizer=auto_tokenizer,
                    device=device_index)
result = gpt2_gen('hi, how are you doing')
print(result[0]['generated_text'])
