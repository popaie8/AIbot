import React, { useEffect, useState } from 'react';
import apiService from '../services/api';
import type { Position } from '../types';

const PositionsTable: React.FC = () => {
  const [positions, setPositions] = useState<Position[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const data = await apiService.getPositions();
        setPositions(data);
        setError(null);
      } catch (err) {
        setError('Failed to load positions');
        console.error('Error fetching positions:', err);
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
      <div className="card">
        <div className="loading">Loading positions...</div>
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

  if (positions.length === 0) {
    return (
      <div className="card">
        <h2 className="card-title">Open Positions</h2>
        <p style={{ color: '#94a3b8', textAlign: 'center', padding: '2rem' }}>
          No open positions
        </p>
      </div>
    );
  }

  return (
    <div className="card">
      <h2 className="card-title">Open Positions ({positions.length})</h2>
      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Symbol</th>
              <th>Side</th>
              <th>Entry Price</th>
              <th>Current Price</th>
              <th>Quantity</th>
              <th>Unrealized PnL</th>
              <th>PnL %</th>
              <th>Time</th>
            </tr>
          </thead>
          <tbody>
            {positions.map((position) => (
              <tr key={position.position_id}>
                <td><strong>{position.symbol}</strong></td>
                <td>
                  <span className={`badge ${position.side}`}>
                    {position.side}
                  </span>
                </td>
                <td>${position.entry_price.toLocaleString()}</td>
                <td>${position.current_price.toLocaleString()}</td>
                <td>{position.quantity}</td>
                <td>
                  <span className={position.unrealized_pnl >= 0 ? 'stat-change positive' : 'stat-change negative'}>
                    {position.unrealized_pnl >= 0 ? '+' : ''}${position.unrealized_pnl.toFixed(2)}
                  </span>
                </td>
                <td>
                  <span className={position.pnl_percent >= 0 ? 'stat-change positive' : 'stat-change negative'}>
                    {position.pnl_percent >= 0 ? '+' : ''}{position.pnl_percent.toFixed(2)}%
                  </span>
                </td>
                <td>{new Date(position.timestamp).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default PositionsTable;
