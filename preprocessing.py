import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download necessary NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

def clean_text(text):
    """
    Cleans resume or job description text.
    - Lowercasing
    - Removing special characters and numbers
    - Tokenizing
    - Removing stopwords
    """
    # Lowercase
    text = text.lower()
    
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Tokenize
    tokens = word_tokenize(text)
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [w for w in tokens if not w in stop_words]
    
    return " ".join(filtered_tokens)

if __name__ == "__main__":
    sample_text = "Python developer with 5+ years of experience in Machine Learning and Scikit-learn!"
    print(f"Original: {sample_text}")
    print(f"Cleaned: {clean_text(sample_text)}")
