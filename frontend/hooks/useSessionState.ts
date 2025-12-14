import { useState, useEffect, useCallback } from 'react';

export interface SessionState {
  session_id: string;
  user_id: string;
  current_mode: string;
  current_step: string;
  language: string;
  language_confirmed: boolean;
  exercise_count: number;
  session_score: number;
  difficulty: string;
  session_duration_minutes: number;
  progress_percentage: number;
  mode_description: string;
  step_description: string;
}

export interface SessionProgress {
  current_mode: string;
  current_step: string;
  progress_percentage: number;
  total_exercises: number;
  completed_exercises: number;
  estimated_remaining_minutes: number;
  mode_description: string;
}

export interface SessionLanguage {
  language: string;
  language_confirmed: boolean;
  available_languages: Array<{
    code: string;
    name: string;
    native_name: string;
  }>;
}

const API_BASE_URL = process.env.NEXT_PUBLIC_SESSION_API_URL || 'http://localhost:8001';

export function useSessionState(userId?: string, roomName?: string) {
  const [sessionState, setSessionState] = useState<SessionState | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchSessionState = useCallback(async () => {
    if (!userId || !roomName) return;

    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_BASE_URL}/session/${userId}/${roomName}/state`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
        },
        // Add timeout to prevent hanging
        signal: AbortSignal.timeout(5000), // 5 second timeout
      });
      
      if (!response.ok) {
        throw new Error(`Failed to fetch session state: ${response.statusText}`);
      }

      const data: SessionState = await response.json();
      setSessionState(data);
    } catch (err) {
      // Don't log errors if it's just the API being unavailable
      if (err instanceof Error && err.name !== 'AbortError') {
        console.warn('Session API unavailable, using fallback data:', err.message);
      }
      setError('API unavailable');
      
      // Set fallback data when API is not available
      setSessionState({
        session_id: 'fallback_session',
        user_id: userId,
        current_mode: 'language_selection',
        current_step: 'greeting',
        language: 'en',
        language_confirmed: false,
        exercise_count: 0,
        session_score: 0,
        difficulty: 'easy',
        session_duration_minutes: 0,
        progress_percentage: 5,
        mode_description: 'Language Selection',
        step_description: 'Welcome'
      });
    } finally {
      setLoading(false);
    }
  }, [userId, roomName]);

  useEffect(() => {
    fetchSessionState();
    
    // Only poll if API is available (no error or not "API unavailable")
    const shouldPoll = !error || error !== 'API unavailable';
    
    if (shouldPoll) {
      // Poll for updates every 10 seconds (reduced frequency)
      const interval = setInterval(fetchSessionState, 10000);
      return () => clearInterval(interval);
    }
  }, [fetchSessionState, error]);

  return {
    sessionState,
    loading,
    error,
    refetch: fetchSessionState,
  };
}

export function useSessionProgress(userId?: string, roomName?: string) {
  const [sessionProgress, setSessionProgress] = useState<SessionProgress | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchSessionProgress = useCallback(async () => {
    if (!userId || !roomName) return;

    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_BASE_URL}/session/${userId}/${roomName}/progress`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
        },
        signal: AbortSignal.timeout(5000),
      });
      
      if (!response.ok) {
        throw new Error(`Failed to fetch session progress: ${response.statusText}`);
      }

      const data: SessionProgress = await response.json();
      setSessionProgress(data);
    } catch (err) {
      if (err instanceof Error && err.name !== 'AbortError') {
        console.warn('Session API unavailable, using fallback progress:', err.message);
      }
      setError('API unavailable');
      
      // Set fallback progress data
      setSessionProgress({
        current_mode: 'language_selection',
        current_step: 'greeting',
        progress_percentage: 5,
        total_exercises: 5,
        completed_exercises: 0,
        estimated_remaining_minutes: 15,
        mode_description: 'Language Selection'
      });
    } finally {
      setLoading(false);
    }
  }, [userId, roomName]);

  useEffect(() => {
    fetchSessionProgress();
    
    // Only poll if API is available
    const shouldPoll = !error || error !== 'API unavailable';
    
    if (shouldPoll) {
      // Poll for updates every 8 seconds (reduced frequency)
      const interval = setInterval(fetchSessionProgress, 8000);
      return () => clearInterval(interval);
    }
  }, [fetchSessionProgress, error]);

  return {
    sessionProgress,
    loading,
    error,
    refetch: fetchSessionProgress,
  };
}

export function useSessionLanguage(userId?: string, roomName?: string) {
  const [sessionLanguage, setSessionLanguage] = useState<SessionLanguage | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchSessionLanguage = useCallback(async () => {
    if (!userId || !roomName) return;

    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_BASE_URL}/session/${userId}/${roomName}/language`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
        },
        signal: AbortSignal.timeout(5000),
      });
      
      if (!response.ok) {
        throw new Error(`Failed to fetch session language: ${response.statusText}`);
      }

      const data: SessionLanguage = await response.json();
      setSessionLanguage(data);
    } catch (err) {
      if (err instanceof Error && err.name !== 'AbortError') {
        console.warn('Session API unavailable, using fallback language:', err.message);
      }
      setError('API unavailable');
      
      // Set fallback language data
      setSessionLanguage({
        language: 'en',
        language_confirmed: false,
        available_languages: [
          { code: 'en', name: 'English', native_name: 'English' },
          { code: 'hi', name: 'Hindi', native_name: 'हिंदी' },
          { code: 'ta', name: 'Tamil', native_name: 'தமிழ்' },
          { code: 'te', name: 'Telugu', native_name: 'తెలుగు' },
          { code: 'bn', name: 'Bengali', native_name: 'বাংলা' },
          { code: 'mr', name: 'Marathi', native_name: 'मराठी' },
          { code: 'gu', name: 'Gujarati', native_name: 'ગુજરાતી' },
          { code: 'kn', name: 'Kannada', native_name: 'ಕನ್ನಡ' },
          { code: 'ml', name: 'Malayalam', native_name: 'മലയാളം' },
          { code: 'pa', name: 'Punjabi', native_name: 'ਪੰਜਾਬੀ' }
        ]
      });
    } finally {
      setLoading(false);
    }
  }, [userId, roomName]);

  useEffect(() => {
    fetchSessionLanguage();
    
    // Only poll if API is available
    const shouldPoll = !error || error !== 'API unavailable';
    
    if (shouldPoll) {
      // Poll for updates every 15 seconds (less frequent for language)
      const interval = setInterval(fetchSessionLanguage, 15000);
      return () => clearInterval(interval);
    }
  }, [fetchSessionLanguage, error]);

  return {
    sessionLanguage,
    loading,
    error,
    refetch: fetchSessionLanguage,
  };
}