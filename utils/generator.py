import os
from dotenv import load_dotenv
from textblob import TextBlob
from duckduckgo_search import DDGS
import cohere

# Load environment variables
load_dotenv()

# Initialize Cohere client (for creative generation)
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
co = cohere.Client(COHERE_API_KEY) if COHERE_API_KEY else None

# --- Heuristics for factual detection (used only when task="Auto") ---
FACTUAL_KEYWORDS = {
    "who", "what", "when", "where", "how", "why", "time", "date", "capital",
    "president", "prime minister", "country", "population", "define", "meaning",
    "age", "year", "distance", "price", "height", "largest", "smallest", "formula"
}

def is_factual(query: str) -> bool:
    q = (query or "").lower()
    return any(word in q for word in FACTUAL_KEYWORDS)

# --- DuckDuckGo search (returns list of results) ---
def search_duckduckgo(query: str, max_results: int = 3):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return results if results else []
    except Exception as e:
        return [{"title": "Error", "body": f"DuckDuckGo error: {e}", "href": "#"}]

# --- Cohere (creative generation via Chat API) ---
def generate_with_cohere(prompt: str) -> str:
    if not co:
        return (
            "⚠️ Cohere API key not found. Add COHERE_API_KEY in your .env "
            "to enable creative text generation."
        )
    try:
        response = co.chat(
            model="command-r-plus",   # stable chat model
            message=prompt,
            temperature=0.7
        )
        return (response.text or "").strip()
    except Exception as e:
        return f"Cohere error: {e}"

# --- Lightweight NLP analysis with TextBlob ---
def analyze_nlp(text: str) -> str:
    if not text or not text.strip():
        return "Please provide some text to analyze."
    blob = TextBlob(text)
    sentiment = blob.sentiment  # polarity [-1..1], subjectivity [0..1]
    keywords = blob.noun_phrases

    lines = [
        "🧠 **NLP Analysis**",
        "",
        f"**Sentiment Polarity:** {sentiment.polarity:.2f}",
        f"**Subjectivity:** {sentiment.subjectivity:.2f}",
        f"**Keywords:** {', '.join(keywords) if keywords else 'None'}"
    ]
    return "\n".join(lines)

# --- Main router ---
# task can be: "Generate", "Factual Answer", "NLP Analysis", or "Auto"
def generate_response(prompt: str, task: str = "Auto"):
    task = (task or "Auto").strip()

    if task == "NLP Analysis":
        return analyze_nlp(prompt)

    if task == "Factual Answer":
        return search_duckduckgo(prompt, max_results=3)

    if task == "Generate":
        return generate_with_cohere(prompt)

    # Auto mode → decide based on prompt
    if is_factual(prompt):
        results = search_duckduckgo(prompt, max_results=3)
        if not results:
            # fallback to creative if no results
            return generate_with_cohere(prompt)
        return results
    return generate_with_cohere(prompt)
