import React, { useState } from 'react';
import type { FlightSearchRequest } from '../types';

interface SearchFormProps {
  onSearch: (request: FlightSearchRequest) => void;
  isLoading: boolean;
}

const SearchForm: React.FC<SearchFormProps> = ({ onSearch, isLoading }) => {
  const [formData, setFormData] = useState<FlightSearchRequest>({
    origin: '',
    destination: '',
    departure_date: '',
    return_date: '',
    adults: 1,
    children: 0,
    direct_only: false,
    max_price: undefined,
    currency: 'USD',
    user_email: '',
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    // Clean up empty optional fields
    const cleanedData: FlightSearchRequest = {
      ...formData,
      return_date: formData.return_date || undefined,
      max_price: formData.max_price || undefined,
      user_email: formData.user_email || undefined,
    };

    onSearch(cleanedData);
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value, type } = e.target;

    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox'
        ? (e.target as HTMLInputElement).checked
        : type === 'number'
          ? Number(value)
          : value
    }));
  };

  return (
    <form onSubmit={handleSubmit} className="search-form">
      <div className="form-grid">
        <div className="form-group">
          <label htmlFor="origin">Origin Airport *</label>
          <input
            type="text"
            id="origin"
            name="origin"
            placeholder="e.g., JFK"
            value={formData.origin}
            onChange={handleChange}
            maxLength={3}
            required
            disabled={isLoading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="destination">Destination Airport *</label>
          <input
            type="text"
            id="destination"
            name="destination"
            placeholder="e.g., LAX"
            value={formData.destination}
            onChange={handleChange}
            maxLength={3}
            required
            disabled={isLoading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="departure_date">Departure Date *</label>
          <input
            type="date"
            id="departure_date"
            name="departure_date"
            value={formData.departure_date}
            onChange={handleChange}
            min={new Date().toISOString().split('T')[0]}
            required
            disabled={isLoading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="return_date">Return Date</label>
          <input
            type="date"
            id="return_date"
            name="return_date"
            value={formData.return_date}
            onChange={handleChange}
            min={formData.departure_date}
            disabled={isLoading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="adults">Adults</label>
          <input
            type="number"
            id="adults"
            name="adults"
            value={formData.adults}
            onChange={handleChange}
            min={1}
            max={9}
            disabled={isLoading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="children">Children</label>
          <input
            type="number"
            id="children"
            name="children"
            value={formData.children}
            onChange={handleChange}
            min={0}
            max={9}
            disabled={isLoading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="max_price">Max Price ({formData.currency})</label>
          <input
            type="number"
            id="max_price"
            name="max_price"
            placeholder="Optional"
            value={formData.max_price || ''}
            onChange={handleChange}
            min={0}
            step={10}
            disabled={isLoading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="currency">Currency</label>
          <select
            id="currency"
            name="currency"
            value={formData.currency}
            onChange={handleChange}
            disabled={isLoading}
          >
            <option value="USD">USD</option>
            <option value="EUR">EUR</option>
            <option value="GBP">GBP</option>
            <option value="CAD">CAD</option>
          </select>
        </div>
      </div>

      <div className="form-options">
        <label className="checkbox-label">
          <input
            type="checkbox"
            name="direct_only"
            checked={formData.direct_only}
            onChange={handleChange}
            disabled={isLoading}
          />
          <span>Direct flights only</span>
        </label>
      </div>

      <div className="form-group">
        <label htmlFor="user_email">Email (optional, for notifications)</label>
        <input
          type="email"
          id="user_email"
          name="user_email"
          placeholder="your@email.com"
          value={formData.user_email}
          onChange={handleChange}
          disabled={isLoading}
        />
      </div>

      <button type="submit" className="search-button" disabled={isLoading}>
        {isLoading ? 'Searching...' : 'Search Flights'}
      </button>
    </form>
  );
};

export default SearchForm;
