import React, { useEffect, useState } from 'react';
import apiService from '../services/api';
import type { Trade } from '../types';

const TradesTable: React.FC = () => {
  const [trades, setTrades] = useState<Trade[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const data = await apiService.getTrades(10); // Get last 10 trades
        setTrades(data);
        setError(null);
      } catch (err) {
        setError('Failed to load trades');
        console.error('Error fetching trades:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 30000); // Refresh every 30 seconds

    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return (
      <div className="card">
        <div className="loading">Loading trades...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="card">
        <div className="error">{error}</div>
      </div>
    );
  }

  if (trades.length === 0) {
    return (
      <div className="card">
        <h2 className="card-title">Recent Trades</h2>
        <p style={{ color: '#94a3b8', textAlign: 'center', padding: '2rem' }}>
          No completed trades
        </p>
      </div>
    );
  }

  return (
    <div className="card">
      <h2 className="card-title">Recent Trades</h2>
      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Symbol</th>
              <th>Side</th>
              <th>Entry</th>
              <th>Exit</th>
              <th>Quantity</th>
              <th>PnL</th>
              <th>PnL %</th>
              <th>Duration</th>
              <th>Exit Time</th>
            </tr>
          </thead>
          <tbody>
            {trades.map((trade) => (
              <tr key={trade.trade_id}>
                <td><strong>{trade.symbol}</strong></td>
                <td>
                  <span className={`badge ${trade.side}`}>
                    {trade.side}
                  </span>
                </td>
                <td>${trade.entry_price.toLocaleString()}</td>
                <td>${trade.exit_price.toLocaleString()}</td>
                <td>{trade.quantity}</td>
                <td>
                  <span className={trade.pnl >= 0 ? 'stat-change positive' : 'stat-change negative'}>
                    {trade.pnl >= 0 ? '+' : ''}${trade.pnl.toFixed(2)}
                  </span>
                </td>
                <td>
                  <span className={trade.pnl_percent >= 0 ? 'stat-change positive' : 'stat-change negative'}>
                    {trade.pnl_percent >= 0 ? '+' : ''}{trade.pnl_percent.toFixed(2)}%
                  </span>
                </td>
                <td>{trade.duration_hours}h</td>
                <td>{new Date(trade.exit_timestamp).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default TradesTable;
