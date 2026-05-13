import { useState, useEffect } from 'react';
import { api } from '@/lib/api';
import { Booking } from '@/types';

export const useBookings = (statusFilter?: string) => {
  const [bookings, setBookings] = useState<Booking[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchBookings = async () => {
      setIsLoading(true);
      setError(null);

      const queryParams = new URLSearchParams();
      if (statusFilter) queryParams.append('status', statusFilter);

      try {
        const response = await api.get(`/bookings?${queryParams.toString()}`);
        if (response.success && response.data) {
          setBookings(response.data.bookings || []);
        } else {
          setError(response.error?.message || 'Failed to fetch bookings');
        }
      } catch (err) {
        setError('Network error occurred');
      } finally {
        setIsLoading(false);
      }
    };

    fetchBookings();
  }, [statusFilter]);

  return { bookings, isLoading, error };
};
