'use client';

import React, { useRef, useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import Lottie, { LottieRefCurrentProps } from 'lottie-react';
import { useRemoteParticipants, useLocalParticipant } from '@livekit/components-react';
import { cn } from '@/lib/utils';

type VoiceState = 'idle' | 'listening' | 'thinking' | 'speaking';

const stateConfig = {
  idle: {
    label: 'Ready to listen',
    description: 'Speak to start our conversation',
    color: 'text-muted-foreground',
    bgColor: 'bg-muted/20',
    pulseColor: 'bg-muted-foreground/20',
  },
  listening: {
    label: 'Listening...',
    description: 'I can hear you speaking',
    color: 'text-chart-2',
    bgColor: 'bg-chart-2/10',
    pulseColor: 'bg-chart-2/30',
  },
  thinking: {
    label: 'Thinking...',
    description: 'Processing your response',
    color: 'text-chart-4',
    bgColor: 'bg-chart-4/10',
    pulseColor: 'bg-chart-4/30',
  },
  speaking: {
    label: 'Speaking',
    description: 'Please listen carefully',
    color: 'text-chart-1',
    bgColor: 'bg-chart-1/10',
    pulseColor: 'bg-chart-1/30',
  },
};

export function VoiceAnimation() {
  const [voiceState, setVoiceState] = useState<VoiceState>('idle');
  const [animationData, setAnimationData] = useState(null);
  const [isReducedMotion, setIsReducedMotion] = useState(false);
  const lottieRef = useRef<LottieRefCurrentProps>(null);
  const remoteParticipants = useRemoteParticipants();
  const { localParticipant } = useLocalParticipant();

  // Check for reduced motion preference
  useEffect(() => {
    const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
    setIsReducedMotion(mediaQuery.matches);
    
    const handleChange = (e: MediaQueryListEvent) => {
      setIsReducedMotion(e.matches);
    };
    
    mediaQuery.addEventListener('change', handleChange);
    return () => mediaQuery.removeEventListener('change', handleChange);
  }, []);

  // Load Lottie animation
  useEffect(() => {
    const loadAnimation = async () => {
      try {
        const response = await fetch('/Orb.lottie');
        if (response.ok) {
          const contentType = response.headers.get('content-type');
          
          // Handle both .lottie and .json formats
          if (contentType?.includes('application/json')) {
            const data = await response.json();
            setAnimationData(data);
          } else {
            // For .lottie files (binary format), try to parse as JSON first
            // If that fails, the file might be in the newer .lottie binary format
            try {
              const data = await response.json();
              setAnimationData(data);
            } catch {
              // If JSON parsing fails, try as text and then parse
              try {
                const text = await response.text();
                const data = JSON.parse(text);
                setAnimationData(data);
              } catch {
                console.warn('Orb.lottie file format not supported, using fallback animation');
              }
            }
          }
        } else {
          console.warn('Could not load Orb.lottie animation');
        }
      } catch (error) {
        console.warn('Error loading Lottie animation:', error);
      }
    };

    loadAnimation();
  }, []);

  // Monitor voice activity to determine state
  useEffect(() => {
    const agentParticipant = remoteParticipants.find(p => p.isAgent);
    
    // Check if agent is actively speaking (has audio track and is speaking)
    const agentAudioTrack = agentParticipant?.audioTrackPublications.values().next().value;
    const isAgentSpeaking = agentParticipant?.isSpeaking && agentAudioTrack?.isEnabled;
    
    // Check if user is speaking
    const isUserSpeaking = localParticipant?.isSpeaking;
    
    if (isAgentSpeaking) {
      setVoiceState('speaking');
    } else if (isUserSpeaking) {
      setVoiceState('listening');
    } else {
      // Brief thinking state after user stops speaking, then idle
      const timer = setTimeout(() => {
        setVoiceState('idle');
      }, 800);
      
      setVoiceState('thinking');
      return () => clearTimeout(timer);
    }
  }, [remoteParticipants, localParticipant]);

  // Control Lottie animation based on voice state
  useEffect(() => {
    if (!lottieRef.current || isReducedMotion) return;

    switch (voiceState) {
      case 'idle':
        // Very slow, calm animation
        lottieRef.current.setSpeed(0.2);
        lottieRef.current.play();
        break;
      case 'listening':
        // Gentle, responsive pulsing
        lottieRef.current.setSpeed(0.6);
        lottieRef.current.play();
        break;
      case 'thinking':
        // Subtle, contemplative motion
        lottieRef.current.setSpeed(0.3);
        lottieRef.current.play();
        break;
      case 'speaking':
        // Active, engaging animation
        lottieRef.current.setSpeed(1.2);
        lottieRef.current.play();
        break;
    }
  }, [voiceState, isReducedMotion, animationData]);

  const config = stateConfig[voiceState];

  // Fallback to simple circle if animation fails to load or reduced motion is preferred
  const renderFallback = () => (
    <motion.div
      className={cn(
        'flex items-center justify-center rounded-full border-2 border-border/20',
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
      <div className={cn('w-8 h-8 rounded-full', config.color.replace('text-', 'bg-'))} />
    </motion.div>
  );

  return (
    <div className="flex flex-col items-center gap-4 md:gap-6">
      {/* Main Animation Circle */}
      <div className="relative">
        {/* Pulse Animation */}
        {!isReducedMotion && (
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
        )}
        
        {/* Lottie Animation or Fallback */}
        <div className="relative">
          {animationData && !isReducedMotion ? (
            <motion.div
              className="h-24 w-24 sm:h-28 sm:w-28 md:h-32 md:w-32 lg:h-40 lg:w-40"
              animate={{
                scale: voiceState === 'speaking' ? [1, 1.02, 1] : 1,
              }}
              transition={{
                duration: 1.5,
                repeat: voiceState === 'speaking' ? Infinity : 0,
                ease: 'easeInOut',
              }}
            >
              <Lottie
                lottieRef={lottieRef}
                animationData={animationData}
                loop={true}
                autoplay={false}
                className="w-full h-full"
                style={{
                  filter: `hue-rotate(${
                    voiceState === 'speaking' ? '0deg' :
                    voiceState === 'listening' ? '120deg' :
                    voiceState === 'thinking' ? '240deg' : '0deg'
                  })`,
                }}
              />
            </motion.div>
          ) : (
            renderFallback()
          )}
        </div>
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
      {voiceState === 'speaking' && !isReducedMotion && (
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

      {/* Screen Reader Support */}
      <div className="sr-only" aria-live="polite" aria-atomic="true">
        Agent is currently {voiceState}. {config.description}
      </div>
    </div>
  );
}