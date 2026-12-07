import { useEffect, useState } from 'react';
import { getHealthStatus } from './services/api';
import './App.css';

function App() {
  const [health, setHealth] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function checkBackend() {
      try {
        const data = await getHealthStatus();
        setHealth(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    checkBackend();
  }, []);

  return (
    <main>
      <h1>RescueBite</h1>
      <p>Frontend and Backend Integration Test</p>

      {loading && <p>Connecting to backend...</p>}

      {error && (
        <p style={{ color: 'red' }}>
          Connection failed: {error}
        </p>
      )}

      {health && (
        <section>
          <h2 style={{ color: 'green' }}>
            Backend Connected
          </h2>

          <p>Application: {health.application}</p>
          <p>Status: {health.status}</p>
          <p>Message: {health.message}</p>
          <p>Timestamp: {health.timestamp}</p>
        </section>
      )}
    </main>
  );
}

export default App;