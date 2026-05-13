import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { User } from '@/types';
import { authUtils } from '@/lib/auth';
import { api } from '@/lib/api';

interface AuthState {
  user: User | null;
  accessToken: string | null;
  refreshToken: string | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  setUser: (user: User | null) => void;
  setTokens: (accessToken: string, refreshToken: string) => void;
  login: (email: string, password: string) => Promise<void>;
  register: (data: RegisterData) => Promise<void>;
  logout: () => void;
  refreshAccessToken: () => Promise<void>;
}

interface RegisterData {
  email: string;
  password: string;
  first_name: string;
  last_name: string;
  role: 'student' | 'tutor';
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      accessToken: null,
      refreshToken: null,
      isLoading: false,
      isAuthenticated: false,

      setUser: (user) => set({ user, isAuthenticated: !!user }),

      setTokens: (accessToken, refreshToken) => {
        authUtils.setAccessToken(accessToken);
        authUtils.setRefreshToken(refreshToken);
        api.setToken(accessToken);
        set({ accessToken, refreshToken, isAuthenticated: true });
      },

      login: async (email, password) => {
        set({ isLoading: true });
        try {
          const response = await api.post('/auth/login', { email, password });
          if (response.success && response.data) {
            const { user, access_token, refresh_token } = response.data;
            get().setTokens(access_token, refresh_token);
            set({ user, isAuthenticated: true });
          } else {
            throw new Error(response.error?.message || 'Login failed');
          }
        } finally {
          set({ isLoading: false });
        }
      },

      register: async (data) => {
        set({ isLoading: true });
        try {
          const response = await api.post('/auth/register', data);
          if (response.success && response.data) {
            const { user, access_token, refresh_token } = response.data;
            get().setTokens(access_token, refresh_token);
            set({ user, isAuthenticated: true });
          } else {
            throw new Error(response.error?.message || 'Registration failed');
          }
        } finally {
          set({ isLoading: false });
        }
      },

      logout: () => {
        authUtils.clearTokens();
        api.clearToken();
        set({
          user: null,
          accessToken: null,
          refreshToken: null,
          isAuthenticated: false,
        });
      },

      refreshAccessToken: async () => {
        const refreshToken = get().refreshToken;
        if (!refreshToken) return;

        try {
          const response = await api.post('/auth/refresh', { refresh_token: refreshToken });
          if (response.success && response.data) {
            const { access_token, refresh_token } = response.data;
            get().setTokens(access_token, refresh_token);
          }
        } catch (error) {
          get().logout();
        }
      },
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({
        user: state.user,
        accessToken: state.accessToken,
        refreshToken: state.refreshToken,
      }),
    }
  )
);
