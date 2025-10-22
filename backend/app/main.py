"""
FastAPI main application - Trading Dashboard API
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Optional
from datetime import datetime

from app.modules.data_fetcher import (
    get_sample_price_data,
    get_account_value_history,
    get_market_data,
    get_dummy_positions,
    get_dummy_completed_trades,
    get_dummy_leaderboard
)
from app.modules.trading_strategy import TradingStrategy, SignalType

# Initialize FastAPI app
app = FastAPI(
    title="AI Trading Dashboard API",
    description="Backend API for AI trading dashboard and auto trading bot",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize trading strategy instance
strategy = TradingStrategy(name="SMA Crossover", initial_capital=10000)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Trading Dashboard API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/account/value")
async def get_account_value(days: int = 30):
    """
    Get account value history

    Args:
        days: Number of days of history (default: 30)

    Returns:
        List of account value data points
    """
    try:
        data = get_account_value_history(days=days)
        return {
            "success": True,
            "data": data,
            "count": len(data)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/account/summary")
async def get_account_summary():
    """
    Get current account summary

    Returns:
        Account summary with current value, PnL, and statistics
    """
    try:
        history = get_account_value_history(days=1)
        current = history[-1] if history else {"value": 10000, "pnl": 0, "pnl_percent": 0}

        positions = get_dummy_positions()
        total_unrealized_pnl = sum(p["unrealized_pnl"] for p in positions)

        trades = get_dummy_completed_trades()
        total_realized_pnl = sum(t["pnl"] for t in trades)

        return {
            "success": True,
            "data": {
                "current_value": current["value"],
                "initial_value": 10000,
                "total_pnl": current["pnl"],
                "pnl_percent": current["pnl_percent"],
                "realized_pnl": total_realized_pnl,
                "unrealized_pnl": total_unrealized_pnl,
                "open_positions": len(positions),
                "total_trades": len(trades)
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/positions")
async def get_positions():
    """
    Get all open positions

    Returns:
        List of open positions
    """
    try:
        positions = get_dummy_positions()
        return {
            "success": True,
            "data": positions,
            "count": len(positions)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/trades")
async def get_trades(limit: Optional[int] = None):
    """
    Get completed trades

    Args:
        limit: Maximum number of trades to return

    Returns:
        List of completed trades
    """
    try:
        trades = get_dummy_completed_trades()

        if limit:
            trades = trades[:limit]

        return {
            "success": True,
            "data": trades,
            "count": len(trades)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/leaderboard")
async def get_leaderboard():
    """
    Get AI models leaderboard

    Returns:
        List of AI models with performance metrics
    """
    try:
        leaderboard = get_dummy_leaderboard()
        return {
            "success": True,
            "data": leaderboard,
            "count": len(leaderboard)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/market")
async def get_market(symbols: Optional[str] = None):
    """
    Get market data for symbols

    Args:
        symbols: Comma-separated list of symbols (e.g., "BTC/USD,ETH/USD")

    Returns:
        Dictionary of market data by symbol
    """
    try:
        symbol_list = symbols.split(",") if symbols else None
        market_data = get_market_data(symbols=symbol_list)

        return {
            "success": True,
            "data": market_data,
            "count": len(market_data)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/prices/{symbol}")
async def get_price_history(symbol: str, days: int = 30):
    """
    Get price history for a symbol

    Args:
        symbol: Trading pair symbol (e.g., "BTC/USD")
        days: Number of days of history

    Returns:
        List of price data points
    """
    try:
        data = get_sample_price_data(symbol=symbol, days=days)
        return {
            "success": True,
            "symbol": symbol,
            "data": data,
            "count": len(data)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/strategy/signal/{symbol}")
async def get_trading_signal(symbol: str):
    """
    Get trading signal for a symbol

    Args:
        symbol: Trading pair symbol

    Returns:
        Trading signal (buy, sell, hold)
    """
    try:
        # Get price data for analysis
        price_data = get_sample_price_data(symbol=symbol, days=7)

        # Compute signal using strategy
        signal = strategy.compute_signal(price_data)

        # Get current price
        current_price = price_data[-1]["price"]

        # Calculate position size
        position_size = strategy.calculate_position_size(
            signal=signal,
            current_price=current_price,
            account_value=10000
        )

        return {
            "success": True,
            "data": {
                "symbol": symbol,
                "signal": signal.value,
                "current_price": current_price,
                "position_size": position_size,
                "timestamp": datetime.now().isoformat()
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/strategy/performance")
async def get_strategy_performance():
    """
    Get strategy performance metrics

    Returns:
        Strategy performance statistics
    """
    try:
        metrics = strategy.get_performance_metrics()
        return {
            "success": True,
            "data": metrics
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
