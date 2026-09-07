# AI Data Processor API

## Overview

This project is an API-based system that accepts text input, processes it, and generates useful insights.

It demonstrates a simple end-to-end data pipeline:

* Data ingestion via API
* Text cleaning and processing
* Keyword extraction
* Insight generation (summary + basic analysis)

---

## Tech Stack

* Python
* FastAPI
* Uvicorn

---

## How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run the server

```
python -m uvicorn main:app --reload
```

### 3. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### 1. POST /data

Store and process input text.

**Request:**

```
{
  "text": "AI is transforming industries rapidly."
}
```

---

### 2. GET /data

Retrieve all stored data.

---

### 3. GET /data/{id}

Retrieve specific data by ID.

---

### 4. POST /data/{id}/analyze

Generate insights for stored data.

**Response includes:**

* Summary of text
* Key insight based on keyword frequency

---

## Processing Logic

* Text normalization (lowercase, remove punctuation)
* Stop word filtering
* Keyword extraction using frequency count
* Top keywords stored per record

---

## Design Decisions

* Used in-memory storage for simplicity and fast access
* Separated ingestion, processing, and analysis steps
* Implemented modular helper functions for clarity
* Designed API structure to mimic real-world pipelines

---

## AI Usage

AI tools were used selectively during development for:

* Debugging specific issues
* Improving code structure and clarity
* Validating logic and edge cases

Core implementation, API design, and processing logic were developed independently, with AI assistance used only when necessary to resolve blockers or refine the approach.

---

## Limitations

* Data is stored in-memory (resets on server restart)
* Basic rule-based analysis (not full NLP/LLM)

---

## Future Improvements

* Add persistent database (SQLite/MongoDB)
* Integrate LLM-based summarization
* Add authentication
* Improve keyword extraction using NLP libraries
* Add caching to avoid repeated analysis

---

## Additional Features

- Input validation using Pydantic
- Proper error handling with HTTP status codes
- Avoids repeated analysis calls
- Basic logging added for tracking API activity

---

## Conclusion

This project demonstrates a complete data processing pipeline with API design, data transformation, and insight generation in a clean and scalable manner.