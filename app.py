
from flask import Flask, render_template, request
import spacy
from collections import Counter

app = Flask(__name__)

print("Loading spaCy model...")
try:
    nlp = spacy.load("en_core_web_sm")
    print("Model loaded successfully.")
except OSError:
    print("Model not found. Please run 'python -m spacy download en_core_web_sm'")
    nlp = None

def extract_keywords(text): 
    """Extracts ALL keywords from text and returns them with their frequency."""
    if nlp is None:
        return []
        
    doc = nlp(text)
    keywords = []
    for token in doc:
        if not token.is_stop and not token.is_punct and not token.is_space:
            keywords.append(token.lemma_.lower())
            
    word_freq = Counter(keywords)
    
    return word_freq.most_common()


@app.route('/', methods=['GET', 'POST'])
def index():
    top_keywords_list = []
    all_keywords_list = [] 
    submitted_text = ""

    if request.method == 'POST':
        submitted_text = request.form['text_input']
        num_keywords = int(request.form['num_keywords'])

        if submitted_text.strip():
           
            all_keywords_list = extract_keywords(submitted_text)
            
            top_keywords_from_all = all_keywords_list[:num_keywords]
            
    
            top_keywords_list = [word for word, freq in top_keywords_from_all]

    # Pass BOTH lists to the template
    return render_template('index.html', 
                           top_keywords=top_keywords_list, 
                           all_keywords=all_keywords_list, 
                           text=submitted_text)

if __name__ == '__main__':
    app.run(debug=True)