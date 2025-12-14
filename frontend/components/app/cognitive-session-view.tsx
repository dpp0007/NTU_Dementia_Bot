'use client';

import React, { useEffect, useRef, useState } from 'react';
import { motion } from 'motion/react';
import type { AppConfig } from '@/app-config';
import { CognitiveTranscript } from '@/components/app/cognitive-transcript';
import { CognitiveHeader } from '@/components/app/cognitive-header';
import { VoiceAnimation } from '@/components/app/voice-animation';
import { CognitiveMicButton } from '@/components/app/cognitive-mic-button';
import { SessionProgress } from '@/components/app/session-progress';
import { useChatMessages } from '@/hooks/useChatMessages';
import { useConnectionTimeout } from '@/hooks/useConnectionTimout';
import { useDebugMode } from '@/hooks/useDebug';
import { cn } from '@/lib/utils';
import { ScrollArea } from '../livekit/scroll-area/scroll-area';
import { useSession } from './session-provider';

const MotionContainer = motion.create('div');

const CONTAINER_MOTION_PROPS = {
  variants: {
    visible: {
      opacity: 1,
      scale: 1,
    },
    hidden: {
      opacity: 0,
      scale: 0.95,
    },
  },
  initial: 'hidden',
  animate: 'visible',
  exit: 'hidden',
  transition: {
    duration: 0.4,
    ease: 'easeOut',
  },
};

interface CognitiveSessionViewProps {
  appConfig: AppConfig;
}

export const CognitiveSessionView = ({
  appConfig,
  ...props
}: React.ComponentProps<'section'> & CognitiveSessionViewProps) => {
  useConnectionTimeout(200_000);
  useDebugMode({ enabled: process.env.NODE_ENV !== 'production' });

  const messages = useChatMessages();
  const scrollAreaRef = useRef<HTMLDivElement>(null);
  const { endSession } = useSession();

  // Generate consistent user ID and room name for session
  const [userId] = useState(() => {
    // Try to get from localStorage or generate new one
    const stored = localStorage.getItem('cognitive_user_id');
    if (stored) return stored;
    
    const newId = `user_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
    localStorage.setItem('cognitive_user_id', newId);
    return newId;
  });

  const [roomName] = useState(() => {
    // Generate room name based on session
    return `cognitive_session_${Date.now()}`;
  });

  // Auto-scroll to latest message
  useEffect(() => {
    const lastMessage = messages.at(-1);
    if (scrollAreaRef.current && lastMessage) {
      scrollAreaRef.current.scrollTop = scrollAreaRef.current.scrollHeight;
    }
  }, [messages]);

  return (
    <MotionContainer
      {...CONTAINER_MOTION_PROPS}
      className="bg-background relative z-10 h-full w-full overflow-hidden"
      {...props}
    >
      {/* Header with session info */}
      <CognitiveHeader onEndSession={endSession} userId={userId} roomName={roomName} />

      {/* Main conversation area */}
      <div className="flex h-full flex-col px-3 pb-36 pt-24 md:px-8 md:pb-32 md:pt-20">
        {/* Voice Animation - Central focus */}
        <div className="flex flex-1 items-center justify-center py-4">
          <VoiceAnimation />
        </div>

        {/* Session Progress */}
        <div className="mb-4 md:mb-6">
          <SessionProgress userId={userId} roomName={roomName} />
        </div>

        {/* Conversation Transcript - Collapsible */}
        <div className="max-h-48 flex-shrink-0 md:max-h-64">
          <ScrollArea ref={scrollAreaRef} className="h-full">
            <CognitiveTranscript messages={messages} />
          </ScrollArea>
        </div>
      </div>

      {/* Bottom Controls - Fixed position */}
      <div className="fixed inset-x-0 bottom-0 z-50 safe-area-inset-bottom">
        <div className="bg-background/95 backdrop-blur-sm border-t border-border/50 px-3 py-4 md:px-8 md:py-6">
          <div className="mx-auto flex max-w-md items-center justify-center">
            <CognitiveMicButton />
          </div>
        </div>
      </div>
    </MotionContainer>
  );
};