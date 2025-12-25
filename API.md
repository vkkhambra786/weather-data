# API Documentation

## Overview

The UK MetOffice Weather Data API provides access to historical climate data for various regions across the United Kingdom.

## Base URL

```
http://localhost:8000/api/
```

For production, replace with your domain.

## Interactive Documentation

- **Swagger UI**: http://localhost:8000/api/docs/
- **API Schema**: http://localhost:8000/api/schema/

## Authentication

Currently, the API is read-only and does not require authentication. For write operations via Django Admin, standard Django authentication is used.

## Endpoints

### 1. Regions

**List all regions**
```
GET /api/regions/
```

**Response:**
```json
[
  {
    "id": 1,
    "code": "UK",
    "name": "UK",
    "description": ""
  },
  {
    "id": 2,
    "code": "England",
    "name": "England",
    "description": ""
  }
]
```

**Get specific region**
```
GET /api/regions/{id}/
```

### 2. Parameters

**List all weather parameters**
```
GET /api/parameters/
```

**Response:**
```json
[
  {
    "id": 1,
    "code": "Tmax",
    "name": "Maximum Temperature",
    "description": "Maximum Temperature",
    "unit": "degC"
  },
  {
    "id": 2,
    "code": "Rainfall",
    "name": "Rainfall",
    "description": "Rainfall",
    "unit": "mm"
  }
]
```

### 3. Weather Data

**List weather data**
```
GET /api/weather-data/
```

**Query Parameters:**
- `region` (integer): Filter by region ID
- `parameter` (integer): Filter by parameter ID
- `year` (integer): Filter by specific year
- `year_min` (integer): Filter by minimum year
- `year_max` (integer): Filter by maximum year
- `is_provisional` (boolean): Filter provisional data
- `search` (string): Search in region/parameter names
- `ordering` (string): Order by field (e.g., `-year`, `region__name`)
- `page` (integer): Page number for pagination
- `page_size` (integer): Results per page

**Example Request:**
```
GET /api/weather-data/?region=1&parameter=1&year_min=2000&year_max=2023
```

**Response:**
```json
{
  "count": 24,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "region": 1,
      "region_name": "UK",
      "region_code": "UK",
      "parameter": 1,
      "parameter_name": "Maximum Temperature",
      "parameter_code": "Tmax",
      "parameter_unit": "degC",
      "year": 2023,
      "jan": 9.2,
      "feb": 10.1,
      "mar": 11.5,
      "apr": 14.2,
      "may": 17.8,
      "jun": 19.1,
      "jul": 21.3,
      "aug": 22.1,
      "sep": 18.7,
      "oct": 14.3,
      "nov": 11.2,
      "dec": 9.8,
      "win": 8.7,
      "spr": 14.5,
      "sum": 20.8,
      "aut": 14.7,
      "ann": 14.7,
      "is_provisional": false,
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

**Get detailed weather data**
```
GET /api/weather-data/{id}/
```

### 4. Statistics

**Get statistical summary**
```
GET /api/weather-data/stats/
```

**Query Parameters:** Same as weather-data list

**Response:**
```json
[
  {
    "region": "UK",
    "parameter": "Maximum Temperature",
    "year_start": 1900,
    "year_end": 2023,
    "count": 124,
    "annual_avg": 13.45,
    "annual_min": 11.2,
    "annual_max": 15.8
  }
]
```

### 5. Time Series

**Get time series data for visualization**
```
GET /api/weather-data/timeseries/?region={id}&parameter={id}
```

**Required Parameters:**
- `region` (integer): Region ID
- `parameter` (integer): Parameter ID

**Optional Parameters:**
- `year_min` (integer): Start year
- `year_max` (integer): End year

**Response:**
```json
{
  "labels": [2020, 2021, 2022, 2023],
  "datasets": {
    "annual": [14.5, 14.9, 14.2, 14.7],
    "winter": [8.7, 8.5, 9.1, 8.9],
    "spring": [14.5, 14.0, 13.8, 14.2],
    "summer": [20.8, 21.5, 20.1, 20.6],
    "autumn": [14.7, 15.5, 14.9, 15.1]
  }
}
```

### 6. Import Logs

**List import logs**
```
GET /api/import-logs/
```

**Query Parameters:**
- `status` (string): Filter by status (pending, running, completed, failed)
- `parameter` (integer): Filter by parameter ID
- `region` (integer): Filter by region ID

## Error Responses

### 400 Bad Request
```json
{
  "error": "Both region and parameter are required"
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

## Rate Limiting

Currently, no rate limiting is implemented. For production, consider using Django REST Framework's throttling.

## Data Models

### Monthly Fields
- `jan`, `feb`, `mar`, `apr`, `may`, `jun`, `jul`, `aug`, `sep`, `oct`, `nov`, `dec`

### Seasonal Fields
- `win` - Winter average
- `spr` - Spring average
- `sum` - Summer average
- `aut` - Autumn average
- `ann` - Annual average

## Examples

### Python Example

```python
import requests

# Get all regions
response = requests.get('http://localhost:8000/api/regions/')
regions = response.json()

# Get UK temperature data for 2020-2023
response = requests.get(
    'http://localhost:8000/api/weather-data/',
    params={
        'region': 1,
        'parameter': 1,
        'year_min': 2020,
        'year_max': 2023
    }
)
data = response.json()
```

### JavaScript Example

```javascript
// Fetch time series data
fetch('/api/weather-data/timeseries/?region=1&parameter=1')
  .then(response => response.json())
  .then(data => {
    console.log(data.labels);
    console.log(data.datasets.annual);
  });
```

### cURL Example

```bash
# Get weather data
curl -X GET "http://localhost:8000/api/weather-data/?region=1&parameter=1&year_min=2020"

# Get statistics
curl -X GET "http://localhost:8000/api/weather-data/stats/?region=1"
```

## Pagination

All list endpoints support pagination:
- Default page size: 100 items
- Maximum page size: 1000 items

Use `page` and `page_size` parameters:
```
GET /api/weather-data/?page=2&page_size=50
```

## Filtering

Use query parameters to filter results:
```
GET /api/weather-data/?region=1&year_min=2000&year_max=2023&ordering=-year
```

## Search

Search across region and parameter names:
```
GET /api/weather-data/?search=England
```

## Ordering

Order results by any field:
```
GET /api/weather-data/?ordering=-year,region__name
```

Use `-` prefix for descending order.
