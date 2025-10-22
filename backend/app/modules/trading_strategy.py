"""
Trading strategy module - skeleton for trading logic
"""
from typing import Dict, List, Optional
from enum import Enum
from datetime import datetime


class SignalType(Enum):
    """Trading signal types"""
    BUY = "buy"
    SELL = "sell"
    HOLD = "hold"


class Position:
    """Represents a trading position"""

    def __init__(
        self,
        position_id: str,
        symbol: str,
        side: str,
        entry_price: float,
        quantity: float,
        timestamp: datetime
    ):
        self.position_id = position_id
        self.symbol = symbol
        self.side = side  # "long" or "short"
        self.entry_price = entry_price
        self.quantity = quantity
        self.timestamp = timestamp
        self.exit_price: Optional[float] = None
        self.exit_timestamp: Optional[datetime] = None
        self.pnl: Optional[float] = None

    def to_dict(self) -> Dict:
        """Convert position to dictionary"""
        return {
            "position_id": self.position_id,
            "symbol": self.symbol,
            "side": self.side,
            "entry_price": self.entry_price,
            "quantity": self.quantity,
            "timestamp": self.timestamp.isoformat(),
            "exit_price": self.exit_price,
            "exit_timestamp": self.exit_timestamp.isoformat() if self.exit_timestamp else None,
            "pnl": self.pnl
        }


class TradingStrategy:
    """Base trading strategy class"""

    def __init__(self, name: str, initial_capital: float = 10000):
        self.name = name
        self.initial_capital = initial_capital
        self.current_capital = initial_capital
        self.positions: List[Position] = []
        self.closed_positions: List[Position] = []

    def compute_signal(self, price_data: List[Dict]) -> SignalType:
        """
        Compute trading signal based on price data

        Args:
            price_data: List of historical price data

        Returns:
            SignalType indicating buy, sell, or hold
        """
        # Placeholder implementation - simple momentum strategy
        if len(price_data) < 2:
            return SignalType.HOLD

        # Simple moving average crossover logic (placeholder)
        recent_prices = [d["price"] for d in price_data[-10:]]
        avg_price = sum(recent_prices) / len(recent_prices)
        current_price = price_data[-1]["price"]

        if current_price > avg_price * 1.02:
            return SignalType.BUY
        elif current_price < avg_price * 0.98:
            return SignalType.SELL
        else:
            return SignalType.HOLD

    def calculate_position_size(
        self,
        signal: SignalType,
        current_price: float,
        account_value: float
    ) -> float:
        """
        Calculate position size based on risk management rules

        Args:
            signal: Trading signal
            current_price: Current market price
            account_value: Current account value

        Returns:
            Position size (quantity to trade)
        """
        # Placeholder: Use 10% of account per trade
        risk_percent = 0.10
        position_value = account_value * risk_percent

        if signal == SignalType.HOLD:
            return 0.0

        quantity = position_value / current_price
        return round(quantity, 8)

    def apply_stop_loss(self, position: Position, current_price: float) -> bool:
        """
        Check if stop loss should be triggered

        Args:
            position: Current position
            current_price: Current market price

        Returns:
            True if stop loss triggered, False otherwise
        """
        # Placeholder: 5% stop loss
        stop_loss_percent = 0.05

        if position.side == "long":
            loss_percent = (position.entry_price - current_price) / position.entry_price
            return loss_percent >= stop_loss_percent
        else:  # short
            loss_percent = (current_price - position.entry_price) / position.entry_price
            return loss_percent >= stop_loss_percent

    def apply_take_profit(self, position: Position, current_price: float) -> bool:
        """
        Check if take profit should be triggered

        Args:
            position: Current position
            current_price: Current market price

        Returns:
            True if take profit triggered, False otherwise
        """
        # Placeholder: 10% take profit
        take_profit_percent = 0.10

        if position.side == "long":
            profit_percent = (current_price - position.entry_price) / position.entry_price
            return profit_percent >= take_profit_percent
        else:  # short
            profit_percent = (position.entry_price - current_price) / position.entry_price
            return profit_percent >= take_profit_percent

    def get_open_positions(self) -> List[Dict]:
        """Get all open positions"""
        return [p.to_dict() for p in self.positions]

    def get_closed_positions(self) -> List[Dict]:
        """Get all closed positions"""
        return [p.to_dict() for p in self.closed_positions]

    def get_performance_metrics(self) -> Dict:
        """
        Calculate strategy performance metrics

        Returns:
            Dictionary of performance metrics
        """
        total_pnl = sum(p.pnl for p in self.closed_positions if p.pnl is not None)
        win_count = sum(1 for p in self.closed_positions if p.pnl and p.pnl > 0)
        total_trades = len(self.closed_positions)

        return {
            "total_pnl": round(total_pnl, 2),
            "total_trades": total_trades,
            "winning_trades": win_count,
            "losing_trades": total_trades - win_count,
            "win_rate": round(win_count / total_trades * 100, 2) if total_trades > 0 else 0,
            "current_capital": round(self.current_capital, 2),
            "return_percent": round(
                ((self.current_capital - self.initial_capital) / self.initial_capital) * 100, 2
            )
        }
