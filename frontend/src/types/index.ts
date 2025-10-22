export interface AccountValue {
  timestamp: string;
  value: number;
  pnl: number;
  pnl_percent: number;
}

export interface Position {
  position_id: string;
  symbol: string;
  side: string;
  entry_price: number;
  current_price: number;
  quantity: number;
  unrealized_pnl: number;
  pnl_percent: number;
  timestamp: string;
}

export interface Trade {
  trade_id: string;
  symbol: string;
  side: string;
  entry_price: number;
  exit_price: number;
  quantity: number;
  pnl: number;
  pnl_percent: number;
  entry_timestamp: string;
  exit_timestamp: string;
  duration_hours: number;
}

export interface LeaderboardModel {
  rank: number;
  model_name: string;
  initial_capital: number;
  current_value: number;
  pnl: number;
  pnl_percent: number;
  total_trades: number;
  winning_trades: number;
  losing_trades: number;
  win_rate: number;
  sharpe_ratio: number;
  max_drawdown: number;
  status: string;
}

export interface AccountSummary {
  current_value: number;
  initial_value: number;
  total_pnl: number;
  pnl_percent: number;
  realized_pnl: number;
  unrealized_pnl: number;
  open_positions: number;
  total_trades: number;
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  count?: number;
}
