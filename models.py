from pydantic import BaseModel, Field
from typing import Dict, Any
import datetime

class StringProperties(BaseModel):
    length: int
    is_palindrome: bool
    unique_characters: int
    word_count: int
    sha256_hash: str
    character_frequency_map: Dict[str, int]

class StringAnalysis(BaseModel):
    id: str
    value: str
    properties: StringProperties
    created_at: datetime.datetime

class CreateStringRequest(BaseModel):
    value: str = Field(..., min_length=1)

class NaturalLanguageQuery(BaseModel):
    query: str
