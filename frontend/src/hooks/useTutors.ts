import { useState, useEffect } from 'react';
import { api } from '@/lib/api';
import { TutorProfile } from '@/types';

interface UseTutorsParams {
  search?: string;
  subject_id?: string;
  min_price?: number;
  max_price?: number;
  min_rating?: number;
  session_format?: 'online' | 'in_person' | 'both';
  language?: string;
  sort_by?: string;
  page?: number;
  limit?: number;
}

export const useTutors = (params: UseTutorsParams = {}) => {
  const [tutors, setTutors] = useState<TutorProfile[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [meta, setMeta] = useState<{ page: number; limit: number; total: number } | null>(null);

  useEffect(() => {
    const fetchTutors = async () => {
      setIsLoading(true);
      setError(null);

      const queryParams = new URLSearchParams();
      if (params.search) queryParams.append('search', params.search);
      if (params.subject_id) queryParams.append('subject_id', params.subject_id);
      if (params.min_price) queryParams.append('min_price', params.min_price.toString());
      if (params.max_price) queryParams.append('max_price', params.max_price.toString());
      if (params.min_rating) queryParams.append('min_rating', params.min_rating.toString());
      if (params.session_format) queryParams.append('session_format', params.session_format);
      if (params.language) queryParams.append('language', params.language);
      if (params.sort_by) queryParams.append('sort_by', params.sort_by);
      queryParams.append('page', (params.page || 1).toString());
      queryParams.append('limit', (params.limit || 20).toString());

      try {
        const response = await api.get(`/tutors?${queryParams.toString()}`);
        if (response.success && response.data) {
          setTutors(response.data.tutors || []);
          setMeta(response.data.meta || null);
        } else {
          setError(response.error?.message || 'Failed to fetch tutors');
        }
      } catch (err) {
        setError('Network error occurred');
      } finally {
        setIsLoading(false);
      }
    };

    fetchTutors();
  }, [
    params.search,
    params.subject_id,
    params.min_price,
    params.max_price,
    params.min_rating,
    params.session_format,
    params.language,
    params.sort_by,
    params.page,
    params.limit,
  ]);

  return { tutors, isLoading, error, meta };
};
