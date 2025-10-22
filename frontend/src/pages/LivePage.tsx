import React from 'react';
import AccountStats from '../components/AccountStats';
import AccountValueChart from '../components/AccountValueChart';
import PositionsTable from '../components/PositionsTable';
import TradesTable from '../components/TradesTable';

const LivePage: React.FC = () => {
  return (
    <div className="container">
      <AccountStats />
      <AccountValueChart />
      <PositionsTable />
      <TradesTable />
    </div>
  );
};

export default LivePage;
