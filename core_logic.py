import random
import time
from datetime import datetime

try:
    from textblob import TextBlob
    NLP_AVAILABLE = True
except ImportError:
    NLP_AVAILABLE = False

# --- AI Data & Context ---
AI_CONTEXT = {
    "taglines": [
        "Revolutionizing [Industry] through NLP-driven insights.",
        "Empowering [Target] with intelligent [Tech] solutions.",
        "The future of [Industry] is adaptive and smart.",
        "Next-gen [Tech] ecosystem for [Target].",
        "Seamless intelligence for [Industry] pros."
    ],
    "features": {
        "Artificial Intelligence": ["Neural network optimization", "Real-time NLP sentiment hooks", "Predictive behavioral modeling", "Automated cognitive workflows"],
        "Blockchain": ["Smart contract NLP validation", "Decentralized identity verification", "Immutable transaction logging", "Tokenized data pipelines"],
        "Cloud Computing": ["Edge-based NLP processing", "Serverless cognitive scaling", "Global distributed intelligence", "Elastic resource auto-tuning"],
        "IoT": ["Smart sensor semantic analysis", "Connected device NLP control", "Remote automated diagnostics", "Edge computing data synthesis"],
        "Data Analytics": ["Semantic data discovery", "Visual NLP storytelling", "High-velocity insight engine", "Pattern-driven trend forecasting"],
        "Mobile Apps": ["NLP-powered voice interface", "Hyper-personalized user journey", "Cross-platform cloud sync", "Intelligent offline caching"]
    },
    "revenue_models": ["B2B Enterprise Licensing", "Usage-Based AI API Tiers", "SaaS Hybrid Subscription", "Premium Precision Analytics"],
    "market_potentials": ["Disrupting the $[Market]B [Industry] sector.", "Exponential growth in AI-native [Industry] markets.", "Scalable global leadership in [Tech]."]
}

PREFIXES = ["Nova", "Apex", "Cyber", "Zen", "Aura", "Flux", "Core", "Byte", "Synapse", "Vector"]
SUFFIXES = ["Mind", "Loop", "Flow", "Pulse", "Base", "Logic", "Graph", "Lab", "Hub", "Node"]

# --- NLP Logic ---
def analyze_text(text):
    if not NLP_AVAILABLE or not text:
        return {"sentiment": 0.0, "subjectivity": 0.0, "phrases": [], "tone": "Neutral"}
    
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    tone = "Positive" if sentiment > 0.1 else "Negative" if sentiment < -0.1 else "Neutral"
    
    # Simple noun phrase mimic if too short
    phrases = list(blob.noun_phrases) if len(blob.noun_phrases) > 0 else text.split()[:3]
    
    return {
        "sentiment": round(sentiment, 2),
        "subjectivity": round(blob.sentiment.subjectivity, 2),
        "phrases": phrases[:5],
        "tone": tone
    }

def generate_idea(problem, industry, target, tech, market):
    nlp_data = analyze_text(problem)
    
    # Influence generation with NLP
    prefix = random.choice(PREFIXES)
    if nlp_data["tone"] == "Positive": prefix = "Vibe"
    elif nlp_data["tone"] == "Negative": prefix = "Fix"
    
    name = f"{prefix}{random.choice(SUFFIXES)}"
    tagline = random.choice(AI_CONTEXT["taglines"]).replace("[Industry]", industry).replace("[Target]", target).replace("[Tech]", tech)
    
    problem_stmt = problem if problem else f"Addressing major inefficiencies in {industry}."
    solution = f"A {tech} platform that uses NLP to streamline {industry} workflows for {target}."
    
    tech_features = AI_CONTEXT["features"].get(tech, ["Advanced AI Logic", "Scalable Core"])
    selected_features = random.sample(tech_features, k=min(len(tech_features), 4))
    
    revenue = random.choice(AI_CONTEXT["revenue_models"])
    potential = random.choice(AI_CONTEXT["market_potentials"]).replace("[Market]", "500").replace("[Industry]", industry).replace("[Tech]", tech)
    
    return {
        "id": int(time.time()),
        "name": name,
        "tagline": tagline,
        "problem": problem_stmt,
        "solution": solution,
        "features": selected_features,
        "target": target,
        "tech": tech,
        "industry": industry,
        "market": market,
        "revenue": revenue,
        "potential": potential,
        "nlp": nlp_data,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
