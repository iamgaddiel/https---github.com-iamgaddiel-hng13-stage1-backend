
from fastapi import FastAPI, HTTPException, status
from fastapi.params import Query
from typing import List, Optional, Dict, Any
import hashlib
import datetime
from models import StringAnalysis, CreateStringRequest, StringProperties, NaturalLanguageQuery
from utils import analyze_string, parse_natural_language_query

app = FastAPI()

# In-memory storage
db: Dict[str, StringAnalysis] = {}

@app.post("/strings", response_model=StringAnalysis, status_code=status.HTTP_201_CREATED)
def create_string(request: CreateStringRequest):
    """
    Analyzes a new string and stores its properties.
    """
    value = request.value
    sha256_hash = hashlib.sha256(value.encode()).hexdigest()

    if sha256_hash in db:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="String already exists")

    properties = analyze_string(value)
    
    analysis = StringAnalysis(
        id=sha256_hash,
        value=value,
        properties=properties,
        created_at=datetime.datetime.now(datetime.timezone.utc)
    )
    
    db[sha256_hash] = analysis
    return analysis

@app.get("/strings/filter-by-natural-language", response_model=Dict[str, Any])
def filter_by_natural_language(query: str):
    """
    Filters strings based on a natural language query.
    """
    try:
        parsed_filters = parse_natural_language_query(query)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    # This is a simplified re-use of the existing filtering logic.
    # A more advanced implementation might have a more direct way to apply parsed filters.
    temp_query_params = {
        "is_palindrome": parsed_filters.get("is_palindrome"),
        "min_length": parsed_filters.get("min_length"),
        "max_length": parsed_filters.get("max_length"),
        "word_count": parsed_filters.get("word_count"),
        "contains_character": parsed_filters.get("contains_character"),
    }
    
    # Remove None values so they don't override defaults in the get_all_strings function
    temp_query_params = {k: v for k, v in temp_query_params.items() if v is not None}

    if not temp_query_params:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Query parsed but resulted in conflicting filters")

    results = get_all_strings(**temp_query_params)
    
    return {
        "data": results["data"],
        "count": results["count"],
        "interpreted_query": {
            "original": query,
            "parsed_filters": parsed_filters
        }
    }

@app.get("/strings/{string_value}", response_model=StringAnalysis)
def get_string(string_value: str):
    """
    Retrieves the analysis of a specific string.
    """
    sha256_hash = hashlib.sha256(string_value.encode()).hexdigest()
    if sha256_hash not in db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="String not found")
    return db[sha256_hash]

@app.get("/strings", response_model=Dict[str, Any])
def get_all_strings(
    is_palindrome: Optional[bool] = None,
    min_length: Optional[int] = None,
    max_length: Optional[int] = None,
    word_count: Optional[int] = None,
    contains_character: Optional[str] = Query(None, min_length=1, max_length=1)
):
    """
    Retrieves all strings, with optional filtering.
    """
    filtered_data = list(db.values())
    filters_applied = {}

    if is_palindrome is not None:
        filtered_data = [s for s in filtered_data if s.properties.is_palindrome == is_palindrome]
        filters_applied["is_palindrome"] = is_palindrome
    if min_length is not None:
        filtered_data = [s for s in filtered_data if s.properties.length >= min_length]
        filters_applied["min_length"] = min_length
    if max_length is not None:
        filtered_data = [s for s in filtered_data if s.properties.length <= max_length]
        filters_applied["max_length"] = max_length
    if word_count is not None:
        filtered_data = [s for s in filtered_data if s.properties.word_count == word_count]
        filters_applied["word_count"] = word_count
    if contains_character is not None and not isinstance(contains_character, Query):
        filtered_data = [s for s in filtered_data if contains_character.lower() in s.value.lower()]
        filters_applied["contains_character"] = contains_character

    return {
        "data": filtered_data,
        "count": len(filtered_data),
        "filters_applied": filters_applied
    }

@app.delete("/strings/{string_value}", status_code=status.HTTP_204_NO_CONTENT)
def delete_string(string_value: str):
    """
    Deletes a specific string from the system.
    """
    sha256_hash = hashlib.sha256(string_value.encode()).hexdigest()
    if sha256_hash not in db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="String not found")
    
    del db[sha256_hash]
    return
