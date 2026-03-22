from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
import re

def clean_text(text:str)->str:
    """
    Simple text preprocessing:
    -Lowercase
    -Remove non-alphanumeric
    -Remove stopwords
    """

    text=text.lower()
    text=re.sub(r'[^a-z0-9\s]','',text)
    #remove stopwords
    words=[w for w in text.split() if w not in ENGLISH_STOP_WORDS]
    return "".join(words)