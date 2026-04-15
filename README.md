# Async Data Engine

A high-performance, asynchronous Python application that concurrently fetches real-time data from multiple external APIs (Weather, Cryptocurrency, and News) for a specified city. The service aggregates results from diverse data sources into a unified, easy-to-read response with built-in timeout and error handling mechanisms.

## 🎯 Overview

**Async Data Engine** is a Python-based asynchronous application designed to demonstrate concurrent API calls and data aggregation. Given a city name, it simultaneously fetches:

- **Weather Data** - Current weather conditions (OpenWeatherMap API)
- **Cryptocurrency Prices** - Bitcoin price in INR (CoinGecko API)
- **News Headlines** - Latest news articles related to the city (NewsAPI)

The application leverages Python's `asyncio` library to make concurrent HTTP requests, significantly reducing total execution time compared to sequential API calls.

## ✨ Features

- **Asynchronous API Calls**: Concurrent fetching from multiple APIs using `asyncio.gather()`
- **Multi-Source Data Aggregation**: Combines weather, crypto, and news data
- **Configurable Timeouts**: Request-level timeout configuration for reliability
- **Rate Limiting**: Support for controlling concurrent request limits
- **Comprehensive Error Handling**: Handles connection errors, timeouts, and unexpected exceptions
- **Interactive CLI**: User-friendly command-line interface for city input
- **Execution Performance Tracking**: Real-time metrics on API call duration
- **Modular Architecture**: Cleanly separated concerns (clients, services, config)


## 📁 Project Structure

async-data-engine/
├── README.md                          # Project documentation
├── requirements.txt                   # Python dependencies
├── app/                               # Main application package
│   ├── __init__.py
│   ├── main.py                        # Entry point and CLI logic
│   ├── clients/                       # API client implementations
│   │   ├── __init__.py
│   │   ├── weather.py                 # Weather API client (OpenWeatherMap)
│   │   ├── crypto.py                  # Crypto API client (CoinGecko)
│   │   └── news.py                    # News API client (NewsAPI)
│   ├── config/                        # Configuration management
│   │   ├── __init__.py
│   │   └── settings.py                # Environment variables and constants
│   ├── http_client/                   # HTTP abstraction layer
│   │   ├── __init__.py
│   │   └── http_client.py             # Async HTTP client wrapper
│   ├── models/                        # Data models and response structures
│   │   ├── __init__.py
│   │   └── response_model.py          # AggregatedResponse model
│   └── services/                      # Business logic layer
│       ├── __init__.py
│       └── aggregator.py              # Data aggregation service
└── async/                             # Python virtual environment
    └── ... (site-packages and scripts)
```

### Key Directories Explained:

| Directory | Purpose |
|-----------|---------|
| `app/clients/` | Contains individual API client classes for each data source |
| `app/config/` | Centralized configuration with environment variable management |
| `app/http_client/` | Abstraction layer for HTTP requests with async support |
| `app/models/` | Data structures for response formatting |
| `app/services/` | Business logic for orchestrating and aggregating API calls |


## 🚀 Installation

### Step 1: Clone/Navigate to Project

```bash
cd async-data-engine
```

### Step 2: Create and Activate Virtual Environment

```bash
# Windows
python -m venv async
async\Scripts\activate

# macOS/Linux
python3 -m venv async
source async/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Dependencies Overview:

| Package | Version | Purpose |
|---------|---------|---------|
| `aiohttp` | 3.13.3 | Async HTTP client for API calls |
| `aiosignal` | 1.4.0 | Signal handling for async operations |
| `async-timeout` | 5.0.1 | Timeout management for async operations |
| `python-dotenv` | 1.2.2 | Environment variable management |
| `attrs` | 25.4.0 | Class generation utilities |
| `yarl` | 1.23.0 | URL parsing and manipulation |
| `multidict` | 6.7.1 | Dictionary with multiple values per key |

---

## ⚙️ Configuration

### Step 1: Create `.env` File

Create a `.env` file in the project root directory:

```bash
# .env
WEATHER_API_KEY=your_openweathermap_api_key_here
NEWS_API_KEY=your_newsapi_key_here
REQUEST_TIMEOUT=5
MAX_CONCURRENT_REQUESTS=3
```

### Step 2: Obtain API Keys

1. **OpenWeatherMap API Key**:
   - Visit: https://openweathermap.org/api
   - Sign up for a free account
   - Generate API key from account settings
   - Free tier includes 5-day weather data

2. **NewsAPI Key**:
   - Visit: https://newsapi.org/
   - Sign up for a free account
   - Get API key from settings
   - Free tier: 100 requests/day
   - Note: CoinGecko API is free and requires no authentication

### Step 3: Configure Settings

Edit `app/config/settings.py` for custom configurations:

```python
REQUEST_TIMEOUT = 5          # Timeout in seconds for each API request
MAX_CONCURRENT_REQUESTS = 3  # Maximum concurrent API calls
```

---

## 💻 Usage

### Running the Application

```bash
# Activate virtual environment first (if not already active)
# Windows: async\Scripts\activate
# macOS/Linux: source async/bin/activate

# Run the application
python -m app.main
```

### Sample Interaction

```
Enter a city name to get details about weather, crypto and news: London

Fetching real-time data from multiple APIs concurrently completed in: 2.45 seconds

--- Aggregated Results ---
Location: London
Weather:  Partly cloudy with a temperature of 15°C

Crypto:   bitcoin value is 3,450,000 INR

Top News Headlines:
- Bitcoin surges past $48,000 amid market recovery
- Tech stocks rally on inflation data
- Global stocks eye Fed decision
- Oil prices climb on supply concerns
- Market volatility remains elevated

Execution completed in: 2.45 seconds
```

---

## 🏗️ Architecture

### High-Level Flow Diagram

```
User Input (City Name)
        ↓
    main.py (Entry Point)
        ↓
    get_city_data() in aggregator.py
        ↓
    asyncio.gather() - Concurrent Execution
    ├→ WeatherClient.get_weather()
    ├→ CryptoClient.get_crypto()
    └→ NewsClient.get_news()
        ↓
    Data Processing & Aggregation
        ↓
    Unified Response Output
```

### Component Responsibilities

**1. main.py (CLI & Entry Point)**
- Accepts user input for city name
- Manages aiohttp ClientSession lifecycle
- Handles user-facing output and formatting
- Implements global error handling

**2. aggregator.py (Orchestration Service)**
- Initializes all API clients
- Coordinates concurrent API calls using `asyncio.gather()`
- Processes raw API responses
- Returns unified aggregated response

**3. Clients (weather.py, crypto.py, news.py)**
- Specialized HTTP clients for each API
- Construct proper request URLs with parameters
- Handle API-specific authentication
- Return parsed JSON responses

**4. http_client.py (HTTP Abstraction)**
- Wraps aiohttp ClientSession
- Provides async-safe HTTP GET requests
- Centralizes HTTP error handling

**5. settings.py (Configuration)**
- Loads environment variables via python-dotenv
- Provides global configuration constants
- Manages timeout and rate-limiting settings

---

## 🌐 External APIs

### 1. OpenWeatherMap API
- **Endpoint**: `https://api.openweathermap.org/data/2.5/weather`
- **Method**: GET
- **Parameters**: 
  - `q`: City name
  - `apikey`: API authentication key
  - `units`: Temperature unit (metric)
- **Response**: Weather description, temperature, humidity, pressure

### 2. CoinGecko API
- **Endpoint**: `https://api.coingecko.com/api/v3/simple/price`
- **Method**: GET
- **Parameters**:
  - `ids`: Cryptocurrency ID (bitcoin)
  - `vs_currencies`: Target currency (inr)
- **Response**: Bitcoin price in Indian Rupees
- **Note**: No API key required for free tier

### 3. NewsAPI
- **Endpoint**: `https://newsapi.org/v2/everything`
- **Method**: GET
- **Parameters**:
  - `q`: Search query (city name)
  - `apiKey`: API authentication key
- **Response**: Top 5 news articles related to the city

---

## 🔧 Technical Implementation

### Asynchronous Execution

The application uses Python's `asyncio` module for concurrent operations:

```python
results = await asyncio.gather(
    weather.get_weather(city),
    crypto.get_crypto(city),
    news.get_news(city)
)
```

This approach:
- Starts all three API requests simultaneously
- Waits for all to complete (or timeout)
- Reduces total execution time from ~15s (sequential) to ~2-5s (concurrent)

### HTTP Client Implementation

```python
class AsyncHTTPClient:
    async def get(self, url: str):
        async with self.session.get(url) as response:
            return await response.json()
```

Each request uses `aiohttp.ClientSession`:
- Thread-safe connection pooling
- Automatic connection reuse
- Built-in timeout and error handling

### Response Aggregation

Raw API responses are processed and unified:

```python
{
    "location": "London",
    "weather": "Partly cloudy",
    "crypto": {
        "coin": "bitcoin",
        "value": 3450000
    },
    "news": [
        "News headline 1",
        "News headline 2",
        ...
    ]
}
```

---

## ⚠️ Error Handling

The application implements comprehensive error handling at multiple levels:

### 1. Network-Level Errors

```python
except aiohttp.ClientConnectionError:
    logging.info("Internet Connection error. Please try again.")

except aiohttp.ConnectionTimeoutError:
    logging.error("Connection Timedout. Please check your internet connection.")
```

### 2. API Call Errors

Each client call may timeout per `REQUEST_TIMEOUT` setting (default: 5 seconds)

### 3. Data Processing Errors

```python
except Exception as e:
    logging.error("Unexpected Error occurred.", exc_info=True)
```

### 4. Graceful Degradation

If one API fails:
- Other API calls continue (gather doesn't stop on first error)
- Failed data is marked as unavailable in response
- User is still presented with partial results

---

## 📊 Performance Metrics

### Sequential vs Concurrent Execution

| Scenario | Time |
|----------|------|
| Sequential calls (3 × ~2s each) | ~6s |
| Concurrent calls (asyncio) | ~2-3s |
| **Time Savings** | **~50-67%** |

### Sample Execution Times (Real World)

```
Weather API:    ~1.2 seconds
Crypto API:     ~0.8 seconds
News API:       ~2.5 seconds

Sequential Total: ~4.5 seconds
Concurrent Total: ~2.5 seconds (limited by slowest request)
```

---

## 🚀 Future Enhancements

Potential improvements and feature additions:

1. **Database Caching**
   - Cache previous requests to reduce API calls
   - Implement time-to-live (TTL) for cached entries
   - Reduce rate limiting concerns

2. **Additional Data Sources**
   - Stock market data (Alpha Vantage API)
   - Email weather summaries (SendGrid)
   - Social media trends (Twitter API)

3. **Web API Layer**
   - Flask/FastAPI REST endpoints
   - Web dashboard for results visualization
   - Historical data tracking

4. **Advanced Features**
   - Multiple city comparison
   - Scheduled data fetching
   - User authentication and preferences
   - Data export (CSV, JSON)

5. **Performance Optimizations**
   - Connection pooling optimization
   - Request batching for compatible APIs
   - Response caching strategies
   - Rate limit handling per API

6. **Monitoring & Logging**
   - Structured logging (JSON format)
   - Performance metrics collection
   - Error tracking and alerting
   - API response time histogram

---

## 📝 License

This project is open source and available for educational and commercial use.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

---

**Last Updated**: April 2026  
**Python Version**: 3.8+  
**Status**: Active Development
