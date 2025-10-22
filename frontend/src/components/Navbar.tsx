import React from 'react';

interface NavbarProps {
  activeTab: string;
  onTabChange: (tab: string) => void;
}

const Navbar: React.FC<NavbarProps> = ({ activeTab, onTabChange }) => {
  const tabs = [
    { id: 'live', label: 'Live' },
    { id: 'leaderboard', label: 'Leaderboard' },
    { id: 'models', label: 'Models' },
  ];

  return (
    <nav className="navbar">
      <div className="navbar-content">
        <div className="navbar-brand">AI Trading Dashboard</div>
        <div className="navbar-tabs">
          {tabs.map((tab) => (
            <button
              key={tab.id}
              className={`nav-tab ${activeTab === tab.id ? 'active' : ''}`}
              onClick={() => onTabChange(tab.id)}
            >
              {tab.label}
            </button>
          ))}
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
