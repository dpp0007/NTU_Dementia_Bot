'use client';

import React, { useMemo } from 'react';
import { motion } from 'motion/react';
import { CheckCircleIcon, CircleIcon } from '@phosphor-icons/react/dist/ssr';
import { useSessionProgress } from '@/hooks/useSessionState';
import { cn } from '@/lib/utils';

interface SessionStep {
  id: string;
  label: string;
  completed: boolean;
  current: boolean;
  description: string;
}

interface SessionProgressProps {
  userId?: string;
  roomName?: string;
}

export function SessionProgress({ userId = 'default_user', roomName = 'default_room' }: SessionProgressProps) {
  const { sessionProgress, loading, error } = useSessionProgress(userId, roomName);

  // Map backend modes to frontend steps
  const steps = useMemo<SessionStep[]>(() => {
    if (!sessionProgress) {
      // Default fallback steps
      return [
        { id: 'language_selection', label: 'Language', completed: false, current: true, description: 'Setting up your language preference' },
        { id: 'memory_check_in', label: 'Memory', completed: false, current: false, description: 'Testing your memory with word recall' },
        { id: 'cognitive_exercise', label: 'Thinking', completed: false, current: false, description: 'Exploring your thinking skills' },
        { id: 'emotional_support', label: 'Mood', completed: false, current: false, description: 'Checking how you feel today' },
      ];
    }

    const currentMode = sessionProgress.current_mode;
    const progressPercentage = sessionProgress.progress_percentage;

    return [
      {
        id: 'language_selection',
        label: 'Language',
        completed: progressPercentage > 15,
        current: currentMode === 'language_selection',
        description: 'Setting up your language preference'
      },
      {
        id: 'memory_check_in',
        label: 'Memory',
        completed: progressPercentage > 35,
        current: currentMode === 'memory_check_in',
        description: 'Testing your memory with word recall'
      },
      {
        id: 'cognitive_exercise',
        label: 'Thinking',
        completed: progressPercentage > 70,
        current: currentMode === 'cognitive_exercise',
        description: 'Exploring your thinking skills'
      },
      {
        id: 'emotional_support',
        label: 'Mood',
        completed: progressPercentage > 85,
        current: currentMode === 'emotional_support' || currentMode === 'daily_summary',
        description: 'Checking how you feel today'
      },
    ];
  }, [sessionProgress]);

  const currentStep = steps.find(s => s.current);
  const progressPercentage = sessionProgress?.progress_percentage || 0;

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, delay: 0.3 }}
      className="mx-auto w-full max-w-sm px-2 md:max-w-md"
    >
      <div className="mb-2 text-center md:mb-3">
        <h3 className="text-muted-foreground text-xs font-medium md:text-sm">Session Progress</h3>
      </div>
      
      <div className="flex items-center justify-between">
        {steps.map((step, index) => (
          <React.Fragment key={step.id}>
            {/* Step Circle */}
            <div className="flex flex-col items-center gap-1.5 md:gap-2">
              <motion.div
                className={cn(
                  'flex items-center justify-center rounded-full border-2 transition-all duration-300',
                  'h-8 w-8 md:h-10 md:w-10',
                  step.completed
                    ? 'border-chart-2 bg-chart-2 text-white'
                    : step.current
                      ? 'border-chart-4 bg-chart-4/10 text-chart-4'
                      : 'border-muted bg-background text-muted-foreground'
                )}
                animate={{
                  scale: step.current ? [1, 1.1, 1] : 1,
                }}
                transition={{
                  duration: 2,
                  repeat: step.current ? Infinity : 0,
                  ease: 'easeInOut',
                }}
              >
                {step.completed ? (
                  <CheckCircleIcon size={16} weight="bold" className="md:text-xl" />
                ) : (
                  <CircleIcon 
                    size={16} 
                    weight={step.current ? 'bold' : 'regular'} 
                    className="md:text-xl"
                  />
                )}
              </motion.div>
              
              <span className={cn(
                'text-xs font-medium text-center leading-tight',
                step.completed
                  ? 'text-chart-2'
                  : step.current
                    ? 'text-chart-4'
                    : 'text-muted-foreground'
              )}>
                {step.label}
              </span>
            </div>

            {/* Connector Line */}
            {index < steps.length - 1 && (
              <div className="flex-1 px-1 md:px-2">
                <motion.div
                  className={cn(
                    'h-0.5 rounded-full transition-all duration-500',
                    step.completed
                      ? 'bg-chart-2'
                      : 'bg-muted'
                  )}
                  initial={{ scaleX: 0 }}
                  animate={{ 
                    scaleX: step.completed ? 1 : 0,
                  }}
                  transition={{ duration: 0.5, delay: 0.2 }}
                  style={{ transformOrigin: 'left' }}
                />
              </div>
            )}
          </React.Fragment>
        ))}
      </div>

      {/* Progress Bar */}
      <div className="mt-3 md:mt-4">
        <div className="bg-muted h-1 w-full rounded-full overflow-hidden">
          <motion.div
            className="bg-chart-2 h-full rounded-full"
            initial={{ width: 0 }}
            animate={{ width: `${progressPercentage}%` }}
            transition={{ duration: 0.8, ease: 'easeOut' }}
          />
        </div>
        <div className="mt-1 flex justify-between text-xs text-muted-foreground">
          <span>{Math.round(progressPercentage)}% Complete</span>
          {sessionProgress && (
            <span>{sessionProgress.estimated_remaining_minutes}min remaining</span>
          )}
        </div>
      </div>

      {/* Current Step Description */}
      <motion.div
        key={currentStep?.id}
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3 }}
        className="mt-3 text-center md:mt-4"
      >
        <p className="text-muted-foreground text-xs md:text-sm px-2">
          {currentStep?.description || 'Preparing your session...'}
        </p>
        {loading && (
          <p className="text-muted-foreground text-xs mt-1">Updating progress...</p>
        )}
        {error === 'API unavailable' && (
          <p className="text-muted-foreground text-xs mt-1">Using demo progress</p>
        )}
        {error && error !== 'API unavailable' && (
          <p className="text-destructive text-xs mt-1">Unable to load progress</p>
        )}
      </motion.div>
    </motion.div>
  );
}