'use client';

import React, { useState, useEffect } from 'react';
import { motion } from 'motion/react';
import { PhoneDisconnectIcon, ClockIcon } from '@phosphor-icons/react/dist/ssr';
import { Button } from '@/components/livekit/button';
import { useSessionState, useSessionLanguage } from '@/hooks/useSessionState';

interface CognitiveHeaderProps {
  onEndSession: () => void;
  userId?: string;
  roomName?: string;
}

export function CognitiveHeader({ onEndSession, userId = 'default_user', roomName = 'default_room' }: CognitiveHeaderProps) {
  const [sessionTime, setSessionTime] = useState(0);
  const { sessionState } = useSessionState(userId, roomName);
  const { sessionLanguage } = useSessionLanguage(userId, roomName);

  // Use backend data or fallback to defaults
  const currentMode = sessionState?.mode_description || 'Language Selection';
  const selectedLanguage = sessionLanguage?.available_languages?.find(
    lang => lang.code === sessionLanguage.language
  )?.native_name || sessionLanguage?.language || 'English';

  // Session timer
  useEffect(() => {
    const interval = setInterval(() => {
      setSessionTime((prev) => prev + 1);
    }, 1000);

    return () => clearInterval(interval);
  }, []);

  const formatTime = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  return (
    <motion.header
      initial={{ opacity: 0, y: -20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3, delay: 0.1 }}
      className="bg-background/95 backdrop-blur-sm border-b border-border/50 fixed inset-x-0 top-0 z-40 safe-area-inset-top"
    >
      {/* Mobile Layout */}
      <div className="block md:hidden">
        <div className="flex items-center justify-between px-3 py-3">
          {/* Left: Title */}
          <div className="flex-1 min-w-0">
            <h1 className="text-base font-semibold text-foreground truncate">
              Cognitive Companion
            </h1>
          </div>
          
          {/* Center: Timer */}
          <div className="flex-shrink-0 mx-2">
            <div className="bg-muted/50 flex items-center gap-1.5 rounded-full px-2.5 py-1.5 text-xs font-mono">
              <ClockIcon size={12} className="text-muted-foreground" />
              <span className="text-foreground">{formatTime(sessionTime)}</span>
            </div>
          </div>
          
          {/* Right: End Button */}
          <div className="flex-shrink-0">
            <Button
              variant="destructive"
              size="sm"
              onClick={onEndSession}
              className="bg-red-500 hover:bg-red-600 text-white border-2 border-red-500 hover:border-red-600 flex items-center gap-1.5 rounded-full px-3 py-1.5 text-xs font-bold min-w-[60px] h-8 shadow-md transition-all duration-200"
            >
              <PhoneDisconnectIcon size={12} weight="bold" className="text-white" />
              <span className="text-white font-bold drop-shadow-sm">End</span>
            </Button>
          </div>
        </div>
        
        {/* Mobile Status Row */}
        <div className="px-3 pb-2">
          <div className="flex items-center gap-3 text-xs text-muted-foreground">
            <div className="flex items-center gap-1">
              <div className="bg-chart-2 h-1.5 w-1.5 rounded-full" />
              <span className="font-medium">{currentMode}</span>
            </div>
            <div className="flex items-center gap-1">
              <span>Language:</span>
              <span className="font-medium text-foreground">{selectedLanguage}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Desktop Layout */}
      <div className="hidden md:block">
        <div className="mx-auto flex max-w-4xl items-center justify-between px-6 py-4 lg:px-8">
          {/* Session Info */}
          <div className="flex flex-col gap-1">
            <h1 className="text-lg font-semibold text-foreground lg:text-xl">
              Cognitive Companion
            </h1>
            <div className="flex items-center gap-4 text-sm text-muted-foreground">
              <div className="flex items-center gap-1">
                <div className="bg-chart-2 h-2 w-2 rounded-full" />
                <span className="font-medium">{currentMode}</span>
              </div>
              <div className="flex items-center gap-1">
                <span>Language:</span>
                <span className="font-medium text-foreground">{selectedLanguage}</span>
              </div>
            </div>
          </div>

          {/* Session Timer & Controls */}
          <div className="flex items-center gap-4">
            <div className="bg-muted/50 flex items-center gap-2 rounded-full px-4 py-2 text-sm font-mono">
              <ClockIcon size={16} className="text-muted-foreground" />
              <span className="text-foreground">{formatTime(sessionTime)}</span>
            </div>
            
            <Button
              variant="destructive"
              size="sm"
              onClick={onEndSession}
              className="bg-red-500 hover:bg-red-600 text-white border-2 border-red-500 hover:border-red-600 flex items-center gap-2 rounded-full px-4 py-2 text-sm font-bold shadow-md transition-all duration-200"
            >
              <PhoneDisconnectIcon size={16} weight="bold" className="text-white" />
              <span className="text-white font-bold drop-shadow-sm">End Session</span>
            </Button>
          </div>
        </div>
      </div>
    </motion.header>
  );
}