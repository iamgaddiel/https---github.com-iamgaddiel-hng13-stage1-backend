# String Analysis API

This is a RESTful API service built with FastAPI that analyzes strings and stores their computed properties.

## Description

The String Analysis API provides a set of endpoints to compute and store various properties of strings. For each analyzed string, the following properties are computed and stored:

- **length**: Number of characters in the string.
- **is_palindrome**: Boolean indicating if the string reads the same forwards and backwards (case-insensitive).
- **unique_characters**: Count of distinct characters in the string.
- **word_count**: Number of words separated by whitespace.
- **sha256_hash**: SHA-256 hash of the string for unique identification.
- **character_frequency_map**: An object/dictionary mapping each character to its occurrence count.

## Features

- Analyze and store string properties.
- Retrieve analysis for a specific string.
- Get a list of all analyzed strings with advanced filtering options.
- Filter strings using natural language queries.
- Delete specific strings from the system.

## API Routes/Endpoints

Below is a detailed list of all the available API routes and their required values.

### 1. Create/Analyze String

- **Method**: `POST`
- **URL**: `/strings`
- **Required Value**: A JSON object in the request body with a `"value"` key containing the string to be analyzed.

  ```json
  {
    "value": "your string here"
  }
  ```

### 2. Get Specific String

- **Method**: `GET`
- **URL**: `/strings/{string_value}`
- **Required Value**: The `string_value` to be retrieved, passed as a URL path parameter.

### 3. Get All Strings with Filtering

- **Method**: `GET`
- **URL**: `/strings`
- **Required Values**: Optional query parameters for filtering.
  - `is_palindrome`: `boolean`
  - `min_length`: `integer`
  - `max_length`: `integer`
  - `word_count`: `integer`
  - `contains_character`: `string`

### 4. Natural Language Filtering

- **Method**: `GET`
- **URL**: `/strings/filter-by-natural-language`
- **Required Value**: A `query` parameter in the URL containing the natural language string.

### 5. Delete String

- **Method**: `DELETE`
- **URL**: `/strings/{string_value}`
- **Required Value**: The `string_value` to be deleted, passed as a URL path parameter.

## API Endpoints

### 1. Create/Analyze String

- **Method**: `POST`
- **Path**: `/strings`
- **Content-Type**: `application/json`

**Request Body**:

```json
{
  "value": "string to analyze"
}
```

**Success Response (201 Created)**:

```json
{
  "id": "sha256_hash_value",
  "value": "string to analyze",
  "properties": {
    "length": 16,
    "is_palindrome": false,
    "unique_characters": 12,
    "word_count": 3,
    "sha256_hash": "abc123...",
    "character_frequency_map": {
      "s": 2,
      "t": 3,
      "r": 2
    }
  },
  "created_at": "2025-08-27T10:00:00Z"
}
```

**Error Responses**:

- `409 Conflict`: String already exists in the system.
- `400 Bad Request`: Invalid request body or missing `"value"` field.
- `422 Unprocessable Entity`: Invalid data type for `"value"` (must be a string).

### 2. Get Specific String

- **Method**: `GET`
- **Path**: `/strings/{string_value}`

**Success Response (200 OK)**:

```json
{
  "id": "sha256_hash_value",
  "value": "requested string",
  "properties": { /* same as above */ },
  "created_at": "2025-08-27T10:00:00Z"
}
```

**Error Responses**:

- `404 Not Found`: String does not exist in the system.

### 3. Get All Strings with Filtering

- **Method**: `GET`
- **Path**: `/strings`

**Query Parameters**:

- `is_palindrome`: `boolean` (true/false)
- `min_length`: `integer` (minimum string length)
- `max_length`: `integer` (maximum string length)
- `word_count`: `integer` (exact word count)
- `contains_character`: `string` (single character to search for)

**Example Request**:

`/strings?is_palindrome=true&min_length=5&max_length=20&word_count=2&contains_character=a`

**Success Response (200 OK)**:

```json
{
  "data": [
    {
      "id": "hash1",
      "value": "string1",
      "properties": { /* ... */ },
      "created_at": "2025-08-27T10:00:00Z"
    }
  ],
  "count": 1,
  "filters_applied": {
    "is_palindrome": true,
    "min_length": 5,
    "max_length": 20,
    "word_count": 2,
    "contains_character": "a"
  }
}
```

**Error Response**:

- `400 Bad Request`: Invalid query parameter values or types.

### 4. Natural Language Filtering

- **Method**: `GET`
- **Path**: `/strings/filter-by-natural-language`

**Query Parameter**:

- `query`: `string` (natural language query)

**Example Request**:

`/strings/filter-by-natural-language?query=all%20single%20word%20palindromic%20strings`

**Success Response (200 OK)**:

```json
{
  "data": [ /* array of matching strings */ ],
  "count": 1,
  "interpreted_query": {
    "original": "all single word palindromic strings",
    "parsed_filters": {
      "word_count": 1,
      "is_palindrome": true
    }
  }
}
```

**Supported Queries**:

- "all single word palindromic strings" -> `word_count=1`, `is_palindrome=true`
- "strings longer than 10 characters" -> `min_length=11`
- "palindromic strings that contain the first vowel" -> `is_palindrome=true`, `contains_character=a`
- "strings containing the letter z" -> `contains_character=z`

**Error Responses**:

- `400 Bad Request`: Unable to parse natural language query.
- `422 Unprocessable Entity`: Query parsed but resulted in conflicting filters.

### 5. Delete String

- **Method**: `DELETE`
- **Path**: `/strings/{string_value}`

**Success Response (204 No Content)**: (Empty response body)

**Error Responses**:

- `404 Not Found`: String does not exist in the system.

## Getting Started

### Prerequisites

- Python 3.9+
- `pipenv`

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/diel-01/HNG13-string-api.git
   cd HNG13-string-api
   ```

2. Install the dependencies using `pipenv`:

   ```bash
   pipenv install
   ```

### Running the Application

To run the application, use the following command:

```bash
pipenv run uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## Running Tests

To run the automated tests, use `pytest`:

```bash
pipenv run pytest
```