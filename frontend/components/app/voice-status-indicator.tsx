'use client';

import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { 
  MicrophoneIcon, 
  SpeakerHighIcon, 
  CircleNotchIcon,
  EarIcon 
} from '@phosphor-icons/react/dist/ssr';
import { useRemoteParticipants, useLocalParticipant } from '@livekit/components-react';
import { cn } from '@/lib/utils';

type VoiceState = 'idle' | 'listening' | 'thinking' | 'speaking';

const stateConfig = {
  idle: {
    icon: EarIcon,
    label: 'Ready to listen',
    description: 'Speak to start our conversation',
    color: 'text-muted-foreground',
    bgColor: 'bg-muted/20',
    pulseColor: 'bg-muted-foreground/20',
  },
  listening: {
    icon: MicrophoneIcon,
    label: 'Listening...',
    description: 'I can hear you speaking',
    color: 'text-chart-2',
    bgColor: 'bg-chart-2/10',
    pulseColor: 'bg-chart-2/30',
  },
  thinking: {
    icon: CircleNotchIcon,
    label: 'Thinking...',
    description: 'Processing your response',
    color: 'text-chart-4',
    bgColor: 'bg-chart-4/10',
    pulseColor: 'bg-chart-4/30',
  },
  speaking: {
    icon: SpeakerHighIcon,
    label: 'Speaking',
    description: 'Please listen carefully',
    color: 'text-chart-1',
    bgColor: 'bg-chart-1/10',
    pulseColor: 'bg-chart-1/30',
  },
};

export function VoiceStatusIndicator() {
  const [voiceState, setVoiceState] = useState<VoiceState>('idle');
  const remoteParticipants = useRemoteParticipants();
  const { localParticipant } = useLocalParticipant();

  // Monitor voice activity to determine state
  useEffect(() => {
    // This is a simplified state detection - in a real implementation,
    // you would monitor actual audio levels and agent states
    const agentParticipant = remoteParticipants.find(p => p.isAgent);
    
    if (agentParticipant?.isSpeaking) {
      setVoiceState('speaking');
    } else if (localParticipant?.isSpeaking) {
      setVoiceState('listening');
    } else {
      // Simulate thinking state briefly after user stops speaking
      const timer = setTimeout(() => {
        setVoiceState('idle');
      }, 1000);
      
      setVoiceState('thinking');
      return () => clearTimeout(timer);
    }
  }, [remoteParticipants, localParticipant]);

  const config = stateConfig[voiceState];
  const IconComponent = config.icon;

  return (
    <div className="flex flex-col items-center gap-4 md:gap-6">
      {/* Main Status Circle */}
      <div className="relative">
        {/* Pulse Animation */}
        <motion.div
          className={cn(
            'absolute inset-0 rounded-full',
            config.pulseColor
          )}
          animate={{
            scale: voiceState === 'listening' || voiceState === 'speaking' ? [1, 1.2, 1] : 1,
            opacity: voiceState === 'listening' || voiceState === 'speaking' ? [0.5, 0.2, 0.5] : 0.3,
          }}
          transition={{
            duration: 2,
            repeat: voiceState === 'listening' || voiceState === 'speaking' ? Infinity : 0,
            ease: 'easeInOut',
          }}
        />
        
        {/* Main Circle */}
        <motion.div
          className={cn(
            'relative flex items-center justify-center rounded-full border-2 border-border/20',
            'h-24 w-24 sm:h-28 sm:w-28 md:h-32 md:w-32 lg:h-40 lg:w-40',
            config.bgColor
          )}
          animate={{
            scale: voiceState === 'speaking' ? [1, 1.05, 1] : 1,
          }}
          transition={{
            duration: 1.5,
            repeat: voiceState === 'speaking' ? Infinity : 0,
            ease: 'easeInOut',
          }}
        >
          <motion.div
            key={voiceState}
            initial={{ scale: 0.8, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            exit={{ scale: 0.8, opacity: 0 }}
            transition={{ duration: 0.2 }}
          >
            <IconComponent
              size={32}
              weight="bold"
              className={cn(config.color, 'sm:text-4xl md:text-5xl lg:text-6xl')}
              style={{
                animation: voiceState === 'thinking' ? 'spin 2s linear infinite' : undefined,
              }}
            />
          </motion.div>
        </motion.div>
      </div>

      {/* Status Text */}
      <AnimatePresence mode="wait">
        <motion.div
          key={voiceState}
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -10 }}
          transition={{ duration: 0.3 }}
          className="text-center px-4"
        >
          <h2 className={cn('text-lg font-semibold sm:text-xl md:text-2xl', config.color)}>
            {config.label}
          </h2>
          <p className="text-muted-foreground mt-1 text-xs sm:text-sm md:text-base max-w-xs">
            {config.description}
          </p>
        </motion.div>
      </AnimatePresence>

      {/* Visual Waveform (for speaking state) */}
      {voiceState === 'speaking' && (
        <motion.div
          initial={{ opacity: 0, scale: 0.8 }}
          animate={{ opacity: 1, scale: 1 }}
          exit={{ opacity: 0, scale: 0.8 }}
          className="flex items-center gap-1"
        >
          {[...Array(5)].map((_, i) => (
            <motion.div
              key={i}
              className={cn('w-1 rounded-full', config.color.replace('text-', 'bg-'))}
              animate={{
                height: [6, 20, 6],
              }}
              transition={{
                duration: 0.8,
                repeat: Infinity,
                delay: i * 0.1,
                ease: 'easeInOut',
              }}
            />
          ))}
        </motion.div>
      )}
    </div>
  );
}