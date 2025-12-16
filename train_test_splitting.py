import pandas as pd
from datasets import Dataset, Split

# Load the CSV file using pandas
df = pd.read_csv(
    '/content/drive/MyDrive/bot_dataset/dialogs.sent.csv',
    quotechar='\\'
)

# Create a Dataset object from the pandas DataFrame
dataset = Dataset.from_pandas(df)

shuffled_dataset = dataset.shuffle(seed=42)
split_dataset = shuffled_dataset.train_test_split(test_size=0.2)
train_dataset = split_dataset['train']
test_dataset = split_dataset['test']
