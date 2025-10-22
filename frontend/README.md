# Trading Dashboard Frontend

React + TypeScript frontend for the AI trading dashboard.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Start development server:
```bash
npm run dev
```

3. Build for production:
```bash
npm run build
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## Environment Variables

Create a `.env` file in the frontend directory:

```
VITE_API_URL=http://localhost:8000
```

## Project Structure

```
src/
├── components/          # Reusable React components
│   ├── AccountStats.tsx
│   ├── AccountValueChart.tsx
│   ├── Leaderboard.tsx
│   ├── Navbar.tsx
│   ├── PositionsTable.tsx
│   └── TradesTable.tsx
├── pages/              # Page components
│   ├── LivePage.tsx
│   ├── LeaderboardPage.tsx
│   └── ModelsPage.tsx
├── services/           # API services
│   └── api.ts
├── types/             # TypeScript type definitions
│   └── index.ts
├── styles/            # CSS styles
│   └── App.css
├── App.tsx            # Main App component
└── main.tsx           # Entry point
```

## Tech Stack

- React 18
- TypeScript
- Vite
- Chart.js
- Axios
