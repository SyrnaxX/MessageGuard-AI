import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download required NLTK data (run once during setup)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Initialize global objects
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def clean_text(text: str) -> str:
    """
    Clean text message for spam detection.
    EXACT same logic as used in training notebook.
    """
    if not isinstance(text, str):
        return ""
    
    # Step 1: Lowercase
    text = text.lower()
    
    # Step 2: Remove non-alphabetic characters (keep only letters and spaces)
    text = re.sub(r'[^a-z\s]', '', text)
    
    # Step 3: Tokenize
    tokens = nltk.word_tokenize(text)
    
    # Step 4: Remove stopwords AND lemmatize
    clean_tokens = [
        lemmatizer.lemmatize(word) 
        for word in tokens 
        if word not in stop_words
    ]
    
    # Step 5: Join back to string
    return " ".join(clean_tokens)

def extract_url(text: str) -> str | None:
    """
    Extract first URL from text message.
    Returns None if no URL found.
    """
    if not isinstance(text, str):
        return None
    
    # Simple regex to find URLs
    url_pattern = r'https?://[^\s]+'
    match = re.search(url_pattern, text)
    
    return match.group(0) if match else None
