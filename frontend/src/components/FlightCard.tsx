import React from 'react';
import { format } from 'date-fns';
import type { FlightOffer } from '../types';
import { Plane, Clock, DollarSign } from 'lucide-react';

interface FlightCardProps {
  flight: FlightOffer;
}

const FlightCard: React.FC<FlightCardProps> = ({ flight }) => {
  const formatDate = (dateString: string) => {
    try {
      return format(new Date(dateString), 'MMM dd, yyyy');
    } catch {
      return dateString;
    }
  };

  const formatDuration = (minutes?: number) => {
    if (!minutes) return 'N/A';
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return `${hours}h ${mins}m`;
  };

  return (
    <div className="flight-card">
      <div className="flight-header">
        <div className="flight-route">
          <span className="airport-code">{flight.origin}</span>
          <Plane className="plane-icon" size={20} />
          <span className="airport-code">{flight.destination}</span>
        </div>
        <div className="flight-price">
          <DollarSign size={16} />
          <span className="price-amount">{flight.price.toFixed(2)}</span>
          <span className="currency">{flight.currency}</span>
        </div>
      </div>

      <div className="flight-details">
        <div className="detail-row">
          <span className="label">Departure:</span>
          <span className="value">{formatDate(flight.departure_date)}</span>
        </div>

        {flight.return_date && (
          <div className="detail-row">
            <span className="label">Return:</span>
            <span className="value">{formatDate(flight.return_date)}</span>
          </div>
        )}

        <div className="detail-row">
          <span className="label">Outbound Carrier:</span>
          <span className="value">{flight.outbound_carrier}</span>
        </div>

        {flight.inbound_carrier && (
          <div className="detail-row">
            <span className="label">Return Carrier:</span>
            <span className="value">{flight.inbound_carrier}</span>
          </div>
        )}

        {flight.duration_minutes && (
          <div className="detail-row">
            <Clock size={14} />
            <span className="value">{formatDuration(flight.duration_minutes)}</span>
          </div>
        )}
      </div>

      <div className="flight-footer">
        {flight.is_direct && (
          <span className="badge badge-direct">Direct Flight</span>
        )}
        <span className="badge badge-provider">{flight.api_provider}</span>
      </div>
    </div>
  );
};

export default FlightCard;
