'use client';

import React, { useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { type ReceivedChatMessage } from '@livekit/components-react';
import { CaretUpIcon, CaretDownIcon } from '@phosphor-icons/react/dist/ssr';
import { CognitiveMessage } from '@/components/app/cognitive-message';
import { Button } from '@/components/livekit/button';
import { cn } from '@/lib/utils';

const MotionContainer = motion.create('div');

interface CognitiveTranscriptProps {
  messages?: ReceivedChatMessage[];
  className?: string;
}

export function CognitiveTranscript({ 
  messages = [], 
  className 
}: CognitiveTranscriptProps) {
  const [isExpanded, setIsExpanded] = useState(false);
  const [showAll, setShowAll] = useState(false);

  // Show only last 3 messages when collapsed
  const displayMessages = showAll ? messages : messages.slice(-3);
  const hasMoreMessages = messages.length > 3;

  if (messages.length === 0) {
    return (
      <div className={cn('text-center py-8', className)}>
        <p className="text-muted-foreground text-sm">
          Your conversation will appear here
        </p>
      </div>
    );
  }

  return (
    <div className={cn('space-y-4', className)}>
      {/* Expand/Collapse Header */}
      <div className="flex items-center justify-between">
        <h3 className="text-sm font-medium text-foreground">
          Conversation ({messages.length} messages)
        </h3>
        
        {hasMoreMessages && (
          <Button
            variant="ghost"
            size="sm"
            onClick={() => setShowAll(!showAll)}
            className="text-muted-foreground hover:text-foreground flex items-center gap-1 text-xs"
          >
            {showAll ? (
              <>
                <CaretUpIcon size={12} />
                Show Less
              </>
            ) : (
              <>
                <CaretDownIcon size={12} />
                Show All
              </>
            )}
          </Button>
        )}
      </div>

      {/* Messages Container */}
      <MotionContainer
        layout
        className="space-y-3"
      >
        <AnimatePresence mode="popLayout">
          {displayMessages.map((message, index) => (
            <motion.div
              key={message.id}
              layout
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ 
                duration: 0.3,
                delay: index * 0.05,
                layout: { duration: 0.2 }
              }}
            >
              <CognitiveMessage
                message={message.message}
                isFromAgent={!message.from?.isLocal}
                timestamp={message.timestamp}
                hasBeenEdited={!!message.editTimestamp}
              />
            </motion.div>
          ))}
        </AnimatePresence>
      </MotionContainer>

      {/* Fade indicator when collapsed */}
      {hasMoreMessages && !showAll && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="bg-gradient-to-t from-background to-transparent h-6 -mt-6 relative z-10 pointer-events-none"
        />
      )}
    </div>
  );
}