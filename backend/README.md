# Trading Dashboard Backend

FastAPI backend for AI trading dashboard and auto trading bot.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the server:
```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Or simply:
```bash
python app/main.py
```

## API Endpoints

- `GET /` - Root endpoint
- `GET /api/health` - Health check
- `GET /api/account/value` - Get account value history
- `GET /api/account/summary` - Get account summary
- `GET /api/positions` - Get open positions
- `GET /api/trades` - Get completed trades
- `GET /api/leaderboard` - Get AI models leaderboard
- `GET /api/market` - Get market data
- `GET /api/prices/{symbol}` - Get price history for symbol
- `GET /api/strategy/signal/{symbol}` - Get trading signal
- `GET /api/strategy/performance` - Get strategy performance

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
