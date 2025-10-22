"""
Data fetching module - provides dummy market data and price information
"""
from datetime import datetime, timedelta
from typing import List, Dict
import random


def get_sample_price_data(symbol: str = "BTC/USD", days: int = 30) -> List[Dict]:
    """
    Generate sample price data for a given symbol

    Args:
        symbol: Trading pair symbol
        days: Number of days of historical data

    Returns:
        List of price data dictionaries
    """
    base_price = 45000 if symbol == "BTC/USD" else 2500
    variance = 2000 if symbol == "BTC/USD" else 100

    data = []
    current_time = datetime.now() - timedelta(days=days)
    current_price = base_price

    for i in range(days * 24):  # Hourly data
        # Random walk with slight upward bias
        change = random.uniform(-variance * 0.02, variance * 0.025)
        current_price = max(current_price + change, base_price * 0.7)

        data.append({
            "timestamp": current_time.isoformat(),
            "symbol": symbol,
            "price": round(current_price, 2),
            "volume": random.uniform(100, 1000)
        })

        current_time += timedelta(hours=1)

    return data


def get_account_value_history(days: int = 30) -> List[Dict]:
    """
    Generate sample account value history

    Args:
        days: Number of days of history

    Returns:
        List of account value data points
    """
    initial_value = 10000
    current_value = initial_value
    data = []

    current_time = datetime.now() - timedelta(days=days)

    for i in range(days * 24):  # Hourly data
        # Simulate trading performance with volatility
        change_percent = random.uniform(-0.02, 0.025)  # -2% to +2.5% per hour
        current_value *= (1 + change_percent)

        data.append({
            "timestamp": current_time.isoformat(),
            "value": round(current_value, 2),
            "pnl": round(current_value - initial_value, 2),
            "pnl_percent": round(((current_value - initial_value) / initial_value) * 100, 2)
        })

        current_time += timedelta(hours=1)

    return data


def get_market_data(symbols: List[str] = None) -> Dict:
    """
    Get current market data for multiple symbols

    Args:
        symbols: List of trading pair symbols

    Returns:
        Dictionary of market data by symbol
    """
    if symbols is None:
        symbols = ["BTC/USD", "ETH/USD", "SOL/USD"]

    market_data = {}

    for symbol in symbols:
        base_price = {"BTC/USD": 45000, "ETH/USD": 2500, "SOL/USD": 100}.get(symbol, 1000)
        current_price = base_price * random.uniform(0.95, 1.05)

        market_data[symbol] = {
            "symbol": symbol,
            "price": round(current_price, 2),
            "change_24h": round(random.uniform(-5, 5), 2),
            "volume_24h": round(random.uniform(1000000, 10000000), 2),
            "high_24h": round(current_price * 1.05, 2),
            "low_24h": round(current_price * 0.95, 2)
        }

    return market_data


def get_dummy_positions() -> List[Dict]:
    """
    Generate dummy open positions

    Returns:
        List of open position dictionaries
    """
    positions = [
        {
            "position_id": "pos_001",
            "symbol": "BTC/USD",
            "side": "long",
            "entry_price": 44500.00,
            "current_price": 45200.00,
            "quantity": 0.05,
            "unrealized_pnl": 35.00,
            "pnl_percent": 1.57,
            "timestamp": (datetime.now() - timedelta(hours=12)).isoformat()
        },
        {
            "position_id": "pos_002",
            "symbol": "ETH/USD",
            "side": "long",
            "entry_price": 2480.00,
            "current_price": 2520.00,
            "quantity": 2.0,
            "unrealized_pnl": 80.00,
            "pnl_percent": 1.61,
            "timestamp": (datetime.now() - timedelta(hours=8)).isoformat()
        },
        {
            "position_id": "pos_003",
            "symbol": "SOL/USD",
            "side": "short",
            "entry_price": 102.00,
            "current_price": 98.50,
            "quantity": 10.0,
            "unrealized_pnl": 35.00,
            "pnl_percent": 3.43,
            "timestamp": (datetime.now() - timedelta(hours=4)).isoformat()
        }
    ]
    return positions


def get_dummy_completed_trades() -> List[Dict]:
    """
    Generate dummy completed trades

    Returns:
        List of completed trade dictionaries
    """
    trades = [
        {
            "trade_id": "trade_001",
            "symbol": "BTC/USD",
            "side": "long",
            "entry_price": 43800.00,
            "exit_price": 44500.00,
            "quantity": 0.1,
            "pnl": 70.00,
            "pnl_percent": 1.60,
            "entry_timestamp": (datetime.now() - timedelta(days=2)).isoformat(),
            "exit_timestamp": (datetime.now() - timedelta(days=1)).isoformat(),
            "duration_hours": 24
        },
        {
            "trade_id": "trade_002",
            "symbol": "ETH/USD",
            "side": "long",
            "entry_price": 2400.00,
            "exit_price": 2520.00,
            "quantity": 3.0,
            "pnl": 360.00,
            "pnl_percent": 5.00,
            "entry_timestamp": (datetime.now() - timedelta(days=5)).isoformat(),
            "exit_timestamp": (datetime.now() - timedelta(days=3)).isoformat(),
            "duration_hours": 48
        },
        {
            "trade_id": "trade_003",
            "symbol": "SOL/USD",
            "side": "long",
            "entry_price": 95.00,
            "exit_price": 92.00,
            "quantity": 20.0,
            "pnl": -60.00,
            "pnl_percent": -3.16,
            "entry_timestamp": (datetime.now() - timedelta(days=7)).isoformat(),
            "exit_timestamp": (datetime.now() - timedelta(days=6)).isoformat(),
            "duration_hours": 16
        },
        {
            "trade_id": "trade_004",
            "symbol": "BTC/USD",
            "side": "short",
            "entry_price": 46000.00,
            "exit_price": 44800.00,
            "quantity": 0.08,
            "pnl": 96.00,
            "pnl_percent": 2.61,
            "entry_timestamp": (datetime.now() - timedelta(days=10)).isoformat(),
            "exit_timestamp": (datetime.now() - timedelta(days=8)).isoformat(),
            "duration_hours": 36
        },
        {
            "trade_id": "trade_005",
            "symbol": "ETH/USD",
            "side": "short",
            "entry_price": 2600.00,
            "exit_price": 2550.00,
            "quantity": 2.5,
            "pnl": 125.00,
            "pnl_percent": 1.92,
            "entry_timestamp": (datetime.now() - timedelta(days=12)).isoformat(),
            "exit_timestamp": (datetime.now() - timedelta(days=11)).isoformat(),
            "duration_hours": 20
        }
    ]
    return trades


def get_dummy_leaderboard() -> List[Dict]:
    """
    Generate dummy leaderboard data for AI models

    Returns:
        List of model performance dictionaries
    """
    models = [
        {
            "rank": 1,
            "model_name": "DeepSeek V3",
            "initial_capital": 10000.00,
            "current_value": 13250.00,
            "pnl": 3250.00,
            "pnl_percent": 32.50,
            "total_trades": 45,
            "winning_trades": 32,
            "losing_trades": 13,
            "win_rate": 71.11,
            "sharpe_ratio": 1.85,
            "max_drawdown": -8.5,
            "status": "active"
        },
        {
            "rank": 2,
            "model_name": "GPT-4 Turbo",
            "initial_capital": 10000.00,
            "current_value": 12100.00,
            "pnl": 2100.00,
            "pnl_percent": 21.00,
            "total_trades": 38,
            "winning_trades": 25,
            "losing_trades": 13,
            "win_rate": 65.79,
            "sharpe_ratio": 1.52,
            "max_drawdown": -12.3,
            "status": "active"
        },
        {
            "rank": 3,
            "model_name": "Claude 3.5 Sonnet",
            "initial_capital": 10000.00,
            "current_value": 11850.00,
            "pnl": 1850.00,
            "pnl_percent": 18.50,
            "total_trades": 42,
            "winning_trades": 28,
            "losing_trades": 14,
            "win_rate": 66.67,
            "sharpe_ratio": 1.48,
            "max_drawdown": -9.2,
            "status": "active"
        },
        {
            "rank": 4,
            "model_name": "Gemini Ultra",
            "initial_capital": 10000.00,
            "current_value": 10650.00,
            "pnl": 650.00,
            "pnl_percent": 6.50,
            "total_trades": 35,
            "winning_trades": 20,
            "losing_trades": 15,
            "win_rate": 57.14,
            "sharpe_ratio": 0.92,
            "max_drawdown": -15.8,
            "status": "active"
        },
        {
            "rank": 5,
            "model_name": "Llama 3.1",
            "initial_capital": 10000.00,
            "current_value": 9850.00,
            "pnl": -150.00,
            "pnl_percent": -1.50,
            "total_trades": 40,
            "winning_trades": 18,
            "losing_trades": 22,
            "win_rate": 45.00,
            "sharpe_ratio": -0.35,
            "max_drawdown": -18.5,
            "status": "active"
        },
        {
            "rank": 6,
            "model_name": "Grok 2",
            "initial_capital": 10000.00,
            "current_value": 8920.00,
            "pnl": -1080.00,
            "pnl_percent": -10.80,
            "total_trades": 52,
            "winning_trades": 22,
            "losing_trades": 30,
            "win_rate": 42.31,
            "sharpe_ratio": -0.78,
            "max_drawdown": -22.4,
            "status": "liquidated"
        }
    ]
    return models
