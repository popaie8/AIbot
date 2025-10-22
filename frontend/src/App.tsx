import { useState } from 'react';
import Navbar from './components/Navbar';
import LivePage from './pages/LivePage';
import LeaderboardPage from './pages/LeaderboardPage';
import ModelsPage from './pages/ModelsPage';
import './styles/App.css';

function App() {
  const [activeTab, setActiveTab] = useState('live');

  const renderPage = () => {
    switch (activeTab) {
      case 'live':
        return <LivePage />;
      case 'leaderboard':
        return <LeaderboardPage />;
      case 'models':
        return <ModelsPage />;
      default:
        return <LivePage />;
    }
  };

  return (
    <div className="app">
      <Navbar activeTab={activeTab} onTabChange={setActiveTab} />
      {renderPage()}
    </div>
  );
}

export default App;
