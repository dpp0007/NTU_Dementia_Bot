'use client';

import React from 'react';
import { motion } from 'motion/react';
import { RobotIcon, UserIcon } from '@phosphor-icons/react/dist/ssr';
import { cn } from '@/lib/utils';

interface CognitiveMessageProps {
  message: string;
  isFromAgent: boolean;
  timestamp: number;
  hasBeenEdited?: boolean;
}

export function CognitiveMessage({
  message,
  isFromAgent,
  timestamp,
  hasBeenEdited = false,
}: CognitiveMessageProps) {
  const time = new Date(timestamp);
  const locale = navigator?.language ?? 'en-US';

  return (
    <motion.div
      initial={{ opacity: 0, x: isFromAgent ? -20 : 20 }}
      animate={{ opacity: 1, x: 0 }}
      transition={{ duration: 0.3 }}
      className={cn(
        'flex gap-3',
        isFromAgent ? 'flex-row' : 'flex-row-reverse'
      )}
    >
      {/* Avatar */}
      <div className={cn(
        'flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full',
        isFromAgent
          ? 'bg-chart-2/10 text-chart-2'
          : 'bg-chart-1/10 text-chart-1'
      )}>
        {isFromAgent ? (
          <RobotIcon size={16} weight="bold" />
        ) : (
          <UserIcon size={16} weight="bold" />
        )}
      </div>

      {/* Message Content */}
      <div className={cn(
        'flex max-w-[80%] flex-col gap-1',
        isFromAgent ? 'items-start' : 'items-end'
      )}>
        {/* Message Bubble */}
        <div className={cn(
          'rounded-2xl px-4 py-3 text-sm leading-relaxed',
          isFromAgent
            ? 'bg-muted/50 text-foreground rounded-bl-md'
            : 'bg-chart-1/10 text-foreground rounded-br-md border border-chart-1/20'
        )}>
          <p className="whitespace-pre-wrap break-words">
            {message}
          </p>
        </div>

        {/* Timestamp */}
        <div className={cn(
          'flex items-center gap-1 text-xs text-muted-foreground',
          isFromAgent ? 'flex-row' : 'flex-row-reverse'
        )}>
          <span className="font-medium">
            {isFromAgent ? 'Companion' : 'You'}
          </span>
          <span>•</span>
          <time title={time.toLocaleTimeString(locale, { timeStyle: 'full' })}>
            {time.toLocaleTimeString(locale, { timeStyle: 'short' })}
          </time>
          {hasBeenEdited && (
            <>
              <span>•</span>
              <span className="italic">edited</span>
            </>
          )}
        </div>
      </div>
    </motion.div>
  );
}