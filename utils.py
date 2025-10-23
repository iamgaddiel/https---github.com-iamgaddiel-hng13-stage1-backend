import hashlib
from typing import Dict, Any
import re

def analyze_string(value: str) -> Dict[str, Any]:
    """
    Computes all the required properties for a given string.
    """
    # Length
    length = len(value)

    # Palindrome check (case-insensitive)
    is_palindrome = value.lower() == value.lower()[::-1]

    # Unique characters
    unique_characters = len(set(value.lower()))

    # Word count
    word_count = len(value.split())

    # SHA-256 Hash
    sha256_hash = hashlib.sha256(value.encode()).hexdigest()

    # Character frequency map
    character_frequency_map = {}
    for char in value:
        character_frequency_map[char] = character_frequency_map.get(char, 0) + 1

    return {
        "length": length,
        "is_palindrome": is_palindrome,
        "unique_characters": unique_characters,
        "word_count": word_count,
        "sha256_hash": sha256_hash,
        "character_frequency_map": character_frequency_map,
    }

def parse_natural_language_query(query: str) -> Dict[str, Any]:
    """
    Parses a natural language query to extract filtering conditions.
    This is a simplified implementation.
    """
    filters = {}
    lower_query = query.lower()

    # Palindrome
    if "palindromic" in lower_query or "palindrome" in lower_query:
        filters["is_palindrome"] = True

    # Word count
    if "single word" in lower_query:
        filters["word_count"] = 1
    else:
        word_count_match = re.search(r'(\d+)\s+words?', lower_query)
        if word_count_match:
            filters["word_count"] = int(word_count_match.group(1))

    # Length
    longer_than_match = re.search(r'longer\s+than\s+(\d+)', lower_query)
    if longer_than_match:
        filters["min_length"] = int(longer_than_match.group(1)) + 1

    shorter_than_match = re.search(r'shorter\s+than\s+(\d+)', lower_query)
    if shorter_than_match:
        filters["max_length"] = int(shorter_than_match.group(1)) - 1

    # Contains character
    contains_match = re.search(r'contains?\s+(?:the\s+letter\s+|the\s+vowel\s+)?([a-z])', lower_query)
    if contains_match:
        filters["contains_character"] = contains_match.group(1)
    
    if not filters:
        raise ValueError("Unable to parse natural language query")

    return filters
