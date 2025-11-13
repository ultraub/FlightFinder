export interface FlightSearchRequest {
  origin: string;
  destination: string;
  departure_date: string;
  return_date?: string;
  adults: number;
  children: number;
  direct_only: boolean;
  max_price?: number;
  currency: string;
  user_email?: string;
}

export interface FlightOffer {
  id: number;
  origin: string;
  destination: string;
  departure_date: string;
  return_date?: string;
  price: number;
  currency: string;
  outbound_carrier: string;
  inbound_carrier?: string;
  is_direct: boolean;
  duration_minutes?: number;
  booking_link?: string;
  api_provider: string;
}

export interface FlightSearchResponse {
  search_id: number;
  offers: FlightOffer[];
  total_results: number;
  search_time_ms: number;
}

export interface HealthCheckResponse {
  status: string;
  timestamp: string;
  version: string;
  api_providers: {
    amadeus: boolean;
    aviationstack: boolean;
    rapidapi: boolean;
  };
}
