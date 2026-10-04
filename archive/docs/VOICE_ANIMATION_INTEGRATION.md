# Voice Animation Integration

## Overview
The `VoiceAnimation` component replaces the static ear icon with a dynamic Lottie animation that responds to agent voice states.

## Implementation Details

### 1. Component Location
- **File**: `frontend/components/app/voice-animation.tsx`
- **Replaces**: `VoiceStatusIndicator` component
- **Integration**: Used in `CognitiveSessionView`

### 2. Animation Asset
- **File**: `frontend/public/Orb.lottie`
- **Format**: Lottie animation (JSON or .lottie binary)
- **Loading**: Async fetch with fallback support

### 3. Voice State Mapping

| State | Animation Behavior | Speed | Description |
|-------|-------------------|-------|-------------|
| `idle` | Very slow, calm | 0.2x | Ready to listen |
| `listening` | Gentle pulsing | 0.6x | User is speaking |
| `thinking` | Subtle breathing | 0.3x | Processing response |
| `speaking` | Active, engaging | 1.2x | Agent is speaking |

### 4. Accessibility Features
- **Reduced Motion**: Automatically detects `prefers-reduced-motion` and shows static fallback
- **Screen Reader**: Provides live updates via `aria-live` regions
- **Fallback**: Simple colored circle if animation fails to load

### 5. LiveKit Integration
- Uses `useRemoteParticipants` and `useLocalParticipant` hooks
- Monitors `isSpeaking` property and audio track states
- Responds immediately to voice activity changes

### 6. Visual Enhancements
- **Pulse Ring**: Animated background pulse during active states
- **Color Filtering**: Hue rotation based on voice state
- **Waveform**: Additional visual feedback during speaking
- **Smooth Transitions**: Motion animations between states

## Usage Example

```tsx
import { VoiceAnimation } from '@/components/app/voice-animation';

// Replace VoiceStatusIndicator with VoiceAnimation
<div className="flex flex-1 items-center justify-center py-4">
  <VoiceAnimation />
</div>
```

## Technical Requirements
- **Dependencies**: `lottie-react` (installed)
- **Animation File**: Must be placed in `public/Orb.lottie`
- **LiveKit Context**: Must be used within LiveKit room context
- **Motion Support**: Uses Framer Motion for additional animations

## Browser Compatibility
- Modern browsers with ES2020+ support
- Graceful degradation for older browsers
- Respects user motion preferences
- Works in both light and dark themes

## Performance Considerations
- Animation loads once and reuses data
- Pauses/resumes instead of restarting
- Minimal re-renders with proper dependency arrays
- Fallback prevents blocking if animation fails