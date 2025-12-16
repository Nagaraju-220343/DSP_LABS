import os
import nltk
from nltk import sent_tokenize
nltk.download('punkt')
nltk.download('punkt_tab')
dataset_path='/content/drive/MyDrive/bot_dataset'

def sentence_tokenize(source,quote_char='\\',sep_char=',',include_header=True,include_source=True,extensions=('txt'),**kwargs):



    # If source is a folder, goes through all files inside it
    # that match the desired extensions ('txt' by default)
   if os.path.isdir(source):
            filenames = [f for f in os.listdir(source)
   if os.path.isfile(os.path.join(source, f))
    and os.path.splitext(f)[1][1:] in extensions]
   elif isinstance(source, str):
            filenames = [source]

   config_file=os.path.join(source,'Lines.cfg')
   config={}
   if os.path.exists(config_file):
      with open(config_file,'r') as f:
        rows=f.readlines()
        for r in rows[1:]:
          fname,start,end=r.strip().split(',')
          config.update({fname:(int(start),int(end),)})

   new_fnames=[]
   for fname in filenames:
      try:
          start,end=config[fname]
      except KeyError:
        start=None
        end=None
      with open(os.path.join(source, fname), 'r') as f:
            contents = (''.join(f.readlines()[slice(start, end, None)]).replace('\n', ' ').replace('\r', ''))
            corpus = sent_tokenize(contents, **kwargs)
      base = os.path.splitext(fname)[0]
      new_fname = f'{base}.sent.csv'
      new_fname = os.path.join(source, new_fname)
      with open(new_fname, 'w') as f:
        # Header of the file
          if include_header:
            if include_source:
                f.write('sentence,source\n')
            else:
                f.write('sentence\n')
          for sentence in corpus:
                  if include_source:
                                      f.write(f'{quote_char}{sentence}{quote_char}{sep_char}{fname}\n')
                  else:
                                      f.write(f'{quote_char}{sentence} {quote_char}\n')
      new_fnames.append(new_fname)
   return sorted(new_fnames)
new_fnames=sentence_tokenize(dataset_path)
