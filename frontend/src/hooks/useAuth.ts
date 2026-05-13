import { useAuthStore } from '@/stores/authStore';
import { useEffect } from 'react';

export const useAuth = () => {
  const { user, isAuthenticated, isLoading, refreshAccessToken } = useAuthStore();

  useEffect(() => {
    if (isAuthenticated) {
      // Optionally refresh token on mount
      refreshAccessToken();
    }
  }, [isAuthenticated, refreshAccessToken]);

  return {
    user,
    isAuthenticated,
    isLoading,
  };
};
