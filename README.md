# AI Trading Dashboard

A comprehensive trading dashboard and auto trading bot similar to nof1.ai, featuring AI-powered trading strategies, real-time performance tracking, and competitive leaderboards.

## Features

- **Live Trading Dashboard**: Real-time account value tracking with interactive charts
- **AI Trading Models**: Multiple AI models competing with different strategies
- **Leaderboard**: Performance comparison across different AI models
- **Position Tracking**: Monitor open positions and completed trades
- **Performance Analytics**: Detailed metrics including PnL, win rate, Sharpe ratio, and more

## Project Structure

```
AIbot/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── main.py         # Main FastAPI application
│   │   └── modules/
│   │       ├── data_fetcher.py      # Dummy data generation
│   │       └── trading_strategy.py  # Trading strategy skeleton
│   ├── requirements.txt    # Python dependencies
│   └── README.md
├── frontend/               # React + TypeScript frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API service
│   │   ├── types/         # TypeScript types
│   │   └── styles/        # CSS styles
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the backend server:
```bash
python app/main.py
```

The API will be available at `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

- `GET /api/account/value` - Get account value history
- `GET /api/account/summary` - Get account summary statistics
- `GET /api/positions` - Get open positions
- `GET /api/trades` - Get completed trades
- `GET /api/leaderboard` - Get AI models leaderboard
- `GET /api/market` - Get market data
- `GET /api/prices/{symbol}` - Get price history for a symbol
- `GET /api/strategy/signal/{symbol}` - Get trading signal for a symbol
- `GET /api/strategy/performance` - Get strategy performance metrics

## Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **Python**: Core programming language
- **Uvicorn**: ASGI server

### Frontend
- **React**: UI library
- **TypeScript**: Type-safe JavaScript
- **Vite**: Build tool and dev server
- **Chart.js**: Charting library for visualizations
- **Axios**: HTTP client

## Features Implementation

### Current Features (v1.0)
- ✅ Dummy data generation for testing
- ✅ Account value tracking with charts
- ✅ Position and trade management
- ✅ AI model leaderboard
- ✅ Real-time dashboard updates
- ✅ Responsive UI design

### Planned Features
- [ ] Real exchange API integration
- [ ] Live trading execution
- [ ] Advanced trading strategies
- [ ] Risk management systems
- [ ] Historical backtesting
- [ ] Model performance analytics
- [ ] WebSocket for real-time updates
- [ ] User authentication
- [ ] Portfolio optimization
- [ ] Multi-exchange support

## Development

### Adding New Trading Strategies

1. Extend the `TradingStrategy` class in `backend/app/modules/trading_strategy.py`
2. Implement `compute_signal()` method with your logic
3. Add risk management in `calculate_position_size()`

### Adding New API Endpoints

1. Add endpoint in `backend/app/main.py`
2. Create corresponding service function in `frontend/src/services/api.ts`
3. Update TypeScript types in `frontend/src/types/index.ts`

### Customizing the UI

- Modify styles in `frontend/src/styles/App.css`
- Update components in `frontend/src/components/`
- Add new pages in `frontend/src/pages/`

## Contributing

This is a development project. Future contributions welcome for:
- New trading strategies
- Exchange integrations
- UI/UX improvements
- Performance optimizations
- Documentation

## License

MIT License - See LICENSE file for details

## Acknowledgments

Inspired by nof1.ai's Alpha Arena platform for AI trading competitions.

## Support

For issues and questions, please open an issue in the repository.
