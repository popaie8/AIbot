import React, { useEffect, useState } from 'react';
import apiService from '../services/api';
import type { LeaderboardModel } from '../types';

const Leaderboard: React.FC = () => {
  const [models, setModels] = useState<LeaderboardModel[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const data = await apiService.getLeaderboard();
        setModels(data);
        setError(null);
      } catch (err) {
        setError('Failed to load leaderboard data');
        console.error('Error fetching leaderboard:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 30000); // Refresh every 30 seconds

    return () => clearInterval(interval);
  }, []);

  const getRankBadgeClass = (rank: number): string => {
    if (rank === 1) return 'rank-1';
    if (rank === 2) return 'rank-2';
    if (rank === 3) return 'rank-3';
    return 'rank-other';
  };

  if (loading) {
    return (
      <div className="card">
        <div className="loading">Loading leaderboard...</div>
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

  return (
    <div className="card">
      <h2 className="card-title">AI Models Leaderboard</h2>
      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Rank</th>
              <th>Model</th>
              <th>Current Value</th>
              <th>PnL</th>
              <th>Return %</th>
              <th>Trades</th>
              <th>Win Rate</th>
              <th>Sharpe Ratio</th>
              <th>Max DD</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {models.map((model) => (
              <tr key={model.model_name}>
                <td>
                  <span className={`rank-badge ${getRankBadgeClass(model.rank)}`}>
                    {model.rank}
                  </span>
                </td>
                <td>
                  <strong>{model.model_name}</strong>
                </td>
                <td>${model.current_value.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</td>
                <td>
                  <span className={model.pnl >= 0 ? 'stat-change positive' : 'stat-change negative'}>
                    {model.pnl >= 0 ? '+' : ''}${model.pnl.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </span>
                </td>
                <td>
                  <span className={model.pnl_percent >= 0 ? 'stat-change positive' : 'stat-change negative'}>
                    {model.pnl_percent >= 0 ? '+' : ''}{model.pnl_percent.toFixed(2)}%
                  </span>
                </td>
                <td>
                  {model.total_trades}
                  <span style={{ color: '#94a3b8', fontSize: '0.875rem', marginLeft: '0.5rem' }}>
                    ({model.winning_trades}W/{model.losing_trades}L)
                  </span>
                </td>
                <td>{model.win_rate.toFixed(2)}%</td>
                <td>
                  <span className={model.sharpe_ratio >= 1 ? 'stat-change positive' : model.sharpe_ratio >= 0 ? '' : 'stat-change negative'}>
                    {model.sharpe_ratio.toFixed(2)}
                  </span>
                </td>
                <td>
                  <span className="stat-change negative">
                    {model.max_drawdown.toFixed(2)}%
                  </span>
                </td>
                <td>
                  <span className={`badge ${model.status}`}>
                    {model.status}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Leaderboard;
