'use client';

import React from 'react';
import { motion } from 'motion/react';
import { Track } from 'livekit-client';
import { useTrackToggle } from '@livekit/components-react';
import { MicrophoneIcon, MicrophoneSlashIcon } from '@phosphor-icons/react/dist/ssr';
import { cn } from '@/lib/utils';

export function CognitiveMicButton() {
  // Use LiveKit's useTrackToggle hook with error handling
  const microphoneToggle = useTrackToggle({
    source: Track.Source.Microphone,
    onDeviceError: (error) => {
      console.error('Microphone device error:', error);
    },
  });

  // Debug logging
  React.useEffect(() => {
    console.log('Microphone toggle state:', {
      enabled: microphoneToggle.enabled,
      pending: microphoneToggle.pending,
    });
  }, [microphoneToggle.enabled, microphoneToggle.pending]);

  return (
    <div className="flex flex-col items-center gap-3 md:gap-4">
      {/* Single Microphone Button using LiveKit hook */}
      <motion.div
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        className="relative"
      >
        {/* Pulse ring for active state */}
        {microphoneToggle.enabled && (
          <motion.div
            className="bg-chart-2/20 absolute inset-0 rounded-full"
            animate={{
              scale: [1, 1.3, 1],
              opacity: [0.5, 0.2, 0.5],
            }}
            transition={{
              duration: 2,
              repeat: Infinity,
              ease: 'easeInOut',
            }}
          />
        )}
        
        <button
          onClick={() => {
            console.log('Microphone button clicked, current state:', microphoneToggle.enabled);
            microphoneToggle.toggle();
          }}
          disabled={microphoneToggle.pending}
          className={cn(
            'relative rounded-full border-4 transition-all duration-300 flex items-center justify-center',
            'h-16 w-16 sm:h-18 sm:w-18 md:h-20 md:w-20 lg:h-24 lg:w-24',
            microphoneToggle.enabled
              ? 'border-chart-2 bg-chart-2 text-white shadow-lg shadow-chart-2/25'
              : 'border-muted bg-muted text-muted-foreground',
            microphoneToggle.pending && 'opacity-50',
            'focus:outline-none focus:ring-2 focus:ring-chart-2 focus:ring-offset-2'
          )}
          aria-label={microphoneToggle.enabled ? 'Mute microphone' : 'Unmute microphone'}
        >
          {microphoneToggle.pending ? (
            <motion.div
              animate={{ rotate: 360 }}
              transition={{ duration: 1, repeat: Infinity, ease: 'linear' }}
            >
              <MicrophoneIcon size={24} weight="bold" className="sm:text-3xl md:text-4xl" />
            </motion.div>
          ) : microphoneToggle.enabled ? (
            <MicrophoneIcon size={24} weight="bold" className="sm:text-3xl md:text-4xl" />
          ) : (
            <MicrophoneSlashIcon size={24} weight="bold" className="sm:text-3xl md:text-4xl" />
          )}
        </button>
      </motion.div>

      {/* Status Text */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.2 }}
        className="text-center px-4"
      >
        <p className={cn(
          'text-xs font-medium sm:text-sm md:text-base',
          microphoneToggle.enabled ? 'text-chart-2' : 'text-muted-foreground'
        )}>
          {microphoneToggle.pending 
            ? 'Connecting...' 
            : microphoneToggle.enabled 
              ? 'Microphone On' 
              : 'Microphone Off'
          }
        </p>
        <p className="text-muted-foreground mt-0.5 text-xs">
          {microphoneToggle.enabled 
            ? 'Tap to mute' 
            : 'Tap to unmute'
          }
        </p>
      </motion.div>

      {/* Accessibility Helper */}
      <div className="sr-only" aria-live="polite">
        Microphone is {microphoneToggle.enabled ? 'enabled' : 'disabled'}
      </div>
    </div>
  );
}