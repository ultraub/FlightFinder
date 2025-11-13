import { useState, useEffect } from 'react';
import SearchForm from './components/SearchForm';
import FlightCard from './components/FlightCard';
import { flightApi } from './services/api';
import type { FlightSearchRequest, FlightOffer, HealthCheckResponse } from './types';
import './App.css';

function App() {
  const [flights, setFlights] = useState<FlightOffer[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [searchTime, setSearchTime] = useState<number | null>(null);
  const [health, setHealth] = useState<HealthCheckResponse | null>(null);

  useEffect(() => {
    // Check API health on mount
    flightApi.healthCheck()
      .then(setHealth)
      .catch(err => console.error('Health check failed:', err));
  }, []);

  const handleSearch = async (searchRequest: FlightSearchRequest) => {
    setIsLoading(true);
    setError(null);
    setFlights([]);
    setSearchTime(null);

    try {
      const response = await flightApi.searchFlights(searchRequest);
      setFlights(response.offers);
      setSearchTime(response.search_time_ms);

      if (response.offers.length === 0) {
        setError('No flights found for your search criteria. Try adjusting your filters.');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred while searching');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1 className="app-title">✈️ FlightFinder</h1>
        <p className="app-subtitle">Modern Flight Search & Comparison</p>
        {health && (
          <div className="health-status">
            <span className={`status-badge ${health.status}`}>{health.status}</span>
            <span className="version">v{health.version}</span>
          </div>
        )}
      </header>

      <main className="app-main">
        <section className="search-section">
          <h2>Search Flights</h2>
          <SearchForm onSearch={handleSearch} isLoading={isLoading} />
        </section>

        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        {isLoading && (
          <div className="loading-container">
            <div className="loading-spinner"></div>
            <p>Searching for flights...</p>
          </div>
        )}

        {!isLoading && flights.length > 0 && (
          <section className="results-section">
            <div className="results-header">
              <h2>Flight Results</h2>
              <div className="results-meta">
                <span className="result-count">{flights.length} flights found</span>
                {searchTime && (
                  <span className="search-time">in {searchTime}ms</span>
                )}
              </div>
            </div>

            <div className="flights-grid">
              {flights.map(flight => (
                <FlightCard key={flight.id} flight={flight} />
              ))}
            </div>
          </section>
        )}

        {!isLoading && !error && flights.length === 0 && (
          <div className="empty-state">
            <p>Enter your flight details above to start searching</p>
          </div>
        )}
      </main>

      <footer className="app-footer">
        <p>FlightFinder v2.0 - Modern Flight Search with Amadeus API</p>
        {health && (
          <p className="api-status">
            API Status:{' '}
            {Object.entries(health.api_providers)
              .filter(([_, enabled]) => enabled)
              .map(([name]) => name)
              .join(', ') || 'No APIs configured'}
          </p>
        )}
      </footer>
    </div>
  );
}

export default App;
