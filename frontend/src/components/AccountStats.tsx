import React, { useEffect, useState } from 'react';
import apiService from '../services/api';
import type { AccountSummary } from '../types';

const AccountStats: React.FC = () => {
  const [summary, setSummary] = useState<AccountSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const data = await apiService.getAccountSummary();
        setSummary(data);
        setError(null);
      } catch (err) {
        setError('Failed to load account summary');
        console.error('Error fetching account summary:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 10000); // Refresh every 10 seconds

    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return (
      <div className="stats-grid">
        <div className="stat-card">
          <div className="loading">Loading...</div>
        </div>
      </div>
    );
  }

  if (error || !summary) {
    return (
      <div className="error">{error || 'No data available'}</div>
    );
  }

  return (
    <div className="stats-grid">
      <div className="stat-card">
        <div className="stat-label">Current Value</div>
        <div className="stat-value">
          ${summary.current_value.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
        </div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Total PnL</div>
        <div className="stat-value">
          <span className={summary.total_pnl >= 0 ? 'stat-change positive' : 'stat-change negative'}>
            {summary.total_pnl >= 0 ? '+' : ''}${summary.total_pnl.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </span>
        </div>
        <div className={summary.pnl_percent >= 0 ? 'stat-change positive' : 'stat-change negative'}>
          {summary.pnl_percent >= 0 ? '+' : ''}{summary.pnl_percent.toFixed(2)}%
        </div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Realized PnL</div>
        <div className="stat-value">
          <span className={summary.realized_pnl >= 0 ? 'stat-change positive' : 'stat-change negative'}>
            {summary.realized_pnl >= 0 ? '+' : ''}${summary.realized_pnl.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </span>
        </div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Unrealized PnL</div>
        <div className="stat-value">
          <span className={summary.unrealized_pnl >= 0 ? 'stat-change positive' : 'stat-change negative'}>
            {summary.unrealized_pnl >= 0 ? '+' : ''}${summary.unrealized_pnl.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </span>
        </div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Open Positions</div>
        <div className="stat-value">{summary.open_positions}</div>
      </div>

      <div className="stat-card">
        <div className="stat-label">Total Trades</div>
        <div className="stat-value">{summary.total_trades}</div>
      </div>
    </div>
  );
};

export default AccountStats;
