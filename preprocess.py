import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('stopwords')

def clean_text(text):
    """Remove noise from resume/JD text."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)   # keep only letters/numbers
    text = re.sub(r'\s+', ' ', text).strip()     # collapse whitespace
    return text

def tokenize_and_filter(text):
    """Tokenize and remove stopwords."""
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    filtered = [t for t in tokens if t not in stop_words and len(t) > 2]
    return filtered