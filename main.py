from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict
import uuid
import re
from collections import Counter
import logging

# -------------------------
# Logging (Step 4)
# -------------------------
logging.basicConfig(level=logging.INFO)


# -------------------------
# Stop Words
# -------------------------
STOP_WORDS = {
    "the", "and", "is", "at", "which", "on", "a", "an", "as", "are",
    "was", "were", "been", "be", "have", "has", "had", "do", "does", "did"
}


# -------------------------
# Processing Functions
# -------------------------
def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text


def extract_keywords(text: str):
    words = text.split()
    filtered = [w for w in words if w not in STOP_WORDS and len(w) >= 2]
    freq = Counter(filtered)
    return dict(freq.most_common(5))


def generate_summary(text: str) -> str:
    sentences = text.split(".")
    return sentences[0] if sentences else text


def generate_insights(keywords: dict) -> str:
    if not keywords:
        return "No significant insights found."

    top_word = max(keywords, key=keywords.get)
    return f"Main topic appears to be '{top_word}' with frequency {keywords[top_word]}."


# -------------------------
# FastAPI App
# -------------------------
app = FastAPI()

# In-memory DB
database: Dict[str, dict] = {}


# -------------------------
# Request Model
# -------------------------
class DataInput(BaseModel):
    text: str = Field(..., min_length=1, description="Input text cannot be empty")



# -------------------------
# Routes
# -------------------------
@app.get("/")
def home():
    return {"message": "API is running"}


# POST /data
@app.post("/data")
def create_data(data: DataInput):
    logging.info(f"New data received: {data.text}")   # Step 4

    data_id = str(uuid.uuid4())

    cleaned = clean_text(data.text)
    keywords = extract_keywords(cleaned)

    database[data_id] = {
        "id": data_id,
        "original_text": data.text,
        "cleaned_text": cleaned,
        "keywords": keywords
    }

    return {
        "message": "Data stored successfully",
        "id": data_id,
        "keywords": keywords
    }


# GET /data
@app.get("/data")
def get_all_data():
    return database


# GET /data/{id}
@app.get("/data/{data_id}")
def get_data(data_id: str):
    if data_id not in database:
        raise HTTPException(status_code=404, detail="Data not found")

    return database[data_id]


# POST /data/{id}/analyze
@app.post("/data/{data_id}/analyze")
def analyze_data(data_id: str):
    if data_id not in database:
        raise HTTPException(status_code=404, detail="Data not found")

    record = database[data_id]

    # -------------------------
    # Step 3: Avoid reprocessing
    # -------------------------
    if "analysis" in record:
        return {
            "id": data_id,
            "analysis": record["analysis"],
            "message": "Already analyzed"
        }

    # Perform analysis
    summary = generate_summary(record["original_text"])
    insights = generate_insights(record["keywords"])

    record["analysis"] = {
        "summary": summary,
        "insights": insights
    }

    logging.info(f"Analysis performed for ID: {data_id}")   # Step 4

    return {
        "id": data_id,
        "analysis": record["analysis"]
    }