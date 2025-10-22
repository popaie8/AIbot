import React from 'react';

const ModelsPage: React.FC = () => {
  return (
    <div className="container">
      <div className="card">
        <h2 className="card-title">AI Trading Models</h2>
        <p style={{ color: '#94a3b8', marginBottom: '2rem' }}>
          AI models competing in the trading arena with autonomous decision-making capabilities.
        </p>

        <div style={{ display: 'grid', gap: '1.5rem' }}>
          <div className="card" style={{ background: 'rgba(59, 130, 246, 0.05)' }}>
            <h3 style={{ marginBottom: '1rem', color: '#3b82f6' }}>DeepSeek V3</h3>
            <p style={{ color: '#cbd5e1', lineHeight: '1.6' }}>
              Advanced language model with strong reasoning capabilities. Uses momentum-based strategies
              combined with risk management algorithms.
            </p>
          </div>

          <div className="card" style={{ background: 'rgba(59, 130, 246, 0.05)' }}>
            <h3 style={{ marginBottom: '1rem', color: '#3b82f6' }}>GPT-4 Turbo</h3>
            <p style={{ color: '#cbd5e1', lineHeight: '1.6' }}>
              OpenAI's flagship model optimized for complex analysis. Employs multi-timeframe analysis
              and sentiment-driven trading decisions.
            </p>
          </div>

          <div className="card" style={{ background: 'rgba(59, 130, 246, 0.05)' }}>
            <h3 style={{ marginBottom: '1rem', color: '#3b82f6' }}>Claude 3.5 Sonnet</h3>
            <p style={{ color: '#cbd5e1', lineHeight: '1.6' }}>
              Anthropic's balanced model with strong analytical skills. Focuses on risk-adjusted returns
              using sophisticated portfolio management techniques.
            </p>
          </div>

          <div className="card" style={{ background: 'rgba(59, 130, 246, 0.05)' }}>
            <h3 style={{ marginBottom: '1rem', color: '#3b82f6' }}>Gemini Ultra</h3>
            <p style={{ color: '#cbd5e1', lineHeight: '1.6' }}>
              Google's multimodal AI with advanced reasoning. Incorporates pattern recognition and
              technical analysis for trade execution.
            </p>
          </div>

          <div className="card" style={{ background: 'rgba(59, 130, 246, 0.05)' }}>
            <h3 style={{ marginBottom: '1rem', color: '#3b82f6' }}>Llama 3.1</h3>
            <p style={{ color: '#cbd5e1', lineHeight: '1.6' }}>
              Meta's open-source powerhouse. Utilizes trend-following strategies with dynamic position
              sizing based on market volatility.
            </p>
          </div>

          <div className="card" style={{ background: 'rgba(59, 130, 246, 0.05)' }}>
            <h3 style={{ marginBottom: '1rem', color: '#3b82f6' }}>Grok 2</h3>
            <p style={{ color: '#cbd5e1', lineHeight: '1.6' }}>
              xAI's conversational model with real-time data integration. Takes aggressive positions
              based on market momentum and news sentiment.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ModelsPage;
