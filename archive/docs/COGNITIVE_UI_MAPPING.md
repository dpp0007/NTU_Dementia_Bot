# Cognitive Companion UI - Design System Mapping

## Overview
This document maps the Cognitive Companion Agent UI to the design principles from UI.md, ensuring consistency with the calm, clinical, supportive tone for elderly/dementia users.

## Color Palette Mapping (UI.md → Tailwind CSS)

### Primary Colors (Calm Blue Theme)
- **Primary**: `#4A90E2` → `text-chart-2` / `bg-chart-2`
- **Secondary**: `#7B68EE` → `text-chart-4` / `bg-chart-4` 
- **Accent**: `#50C878` → `text-chart-1` / `bg-chart-1`

### Semantic Colors
- **Background**: `oklch(1 0 0)` → `bg-background`
- **Foreground**: `oklch(0.145 0 0)` → `text-foreground`
- **Muted**: `oklch(0.97 0 0)` → `bg-muted` / `text-muted-foreground`
- **Destructive**: `oklch(0.577 0.245 27.325)` → `bg-destructive`

## Typography Mapping (UI.md → Tailwind)

### Font Family
- **Primary**: Google Fonts (Poppins) → `font-sans` (Public Sans)
- **Monospace**: Commit Mono → `font-mono`

### Font Sizes & Weights
- **Display Large**: 32px Bold → `text-2xl font-bold md:text-3xl`
- **Display Medium**: 28px Bold → `text-xl font-bold md:text-2xl`
- **Headline Small**: 20px Semi-bold → `text-lg font-semibold md:text-xl`
- **Body Medium**: 16px Regular → `text-base`
- **Body Small**: 14px Regular → `text-sm`

## Spacing System (8pt Grid)

### Padding & Margins
- **4px**: `p-1` / `m-1`
- **8px**: `p-2` / `m-2`
- **12px**: `p-3` / `m-3`
- **16px**: `p-4` / `m-4`
- **24px**: `p-6` / `m-6`
- **32px**: `p-8` / `m-8`
- **48px**: `p-12` / `m-12`

### Component Spacing
- **Card Padding**: `p-4` (16px)
- **Section Gaps**: `gap-6` (24px)
- **Element Spacing**: `gap-3` (12px)

## Border Radius & Elevation

### Corner Radius
- **Cards**: `rounded-2xl` (16px) → matches UI.md dialog radius
- **Buttons**: `rounded-full` → enhanced for elderly accessibility
- **Small Elements**: `rounded-lg` (12px)

### Elevation & Shadows
- **Cards**: `drop-shadow-md/3` → subtle depth
- **Floating Elements**: `shadow-lg` → 4-8dp equivalent
- **Active States**: `shadow-lg shadow-chart-2/25` → colored shadows

## Component Design Principles

### 1. Voice Status Indicator
**UI.md Principle**: Clear visual feedback, minimal cognitive load
- **Size**: Large (128px/160px) for visibility
- **Colors**: Semantic state colors from chart palette
- **Animation**: Gentle pulse, no jarring movements
- **Accessibility**: High contrast, clear labels

### 2. Microphone Button
**UI.md Principle**: Large touch targets (min 48x48dp)
- **Size**: 80px/96px → exceeds minimum requirement
- **Visual Feedback**: Color change + pulse animation
- **States**: Clear enabled/disabled distinction
- **Accessibility**: Screen reader announcements

### 3. Message Display
**UI.md Principle**: Readable text, generous spacing
- **Font Size**: 14px minimum (text-sm)
- **Line Height**: 1.5x (leading-relaxed)
- **Contrast**: High contrast text on background
- **Spacing**: Generous padding (16px)

### 4. Session Header
**UI.md Principle**: Clear information hierarchy
- **Layout**: Logical left-to-right flow
- **Typography**: Size hierarchy (xl → sm)
- **Status Indicators**: Color-coded, clear labels
- **Timer**: Monospace font for readability

## Accessibility Features

### Visual Accessibility
- **Minimum Font Size**: 14px (text-sm)
- **Touch Targets**: 80px+ for primary actions
- **Color Contrast**: WCAG AA compliant
- **Focus Indicators**: Clear ring outlines

### Cognitive Accessibility
- **Simple Layout**: Single-column, clear hierarchy
- **Consistent Patterns**: Repeated interaction patterns
- **Clear States**: Obvious visual feedback
- **Minimal Distractions**: Calm animations only

### Screen Reader Support
- **Semantic HTML**: Proper heading structure
- **ARIA Labels**: Descriptive button labels
- **Live Regions**: Status announcements
- **Skip Links**: Navigation shortcuts

## Animation Guidelines

### Permitted Animations
- **Gentle Pulse**: 2s duration, ease-in-out
- **Fade Transitions**: 300ms duration
- **Scale Hover**: 1.05x maximum
- **Slide Transitions**: 400ms with easing

### Prohibited Animations
- **Rapid Flashing**: Could trigger seizures
- **Jarring Movements**: Sudden position changes
- **Complex Sequences**: Multiple simultaneous animations
- **Infinite Loops**: Except for status indicators

## Responsive Design

### Breakpoints
- **Mobile**: Default (320px+)
- **Tablet**: `md:` (768px+)
- **Desktop**: `lg:` (1024px+)

### Scaling Strategy
- **Touch Targets**: Larger on mobile
- **Typography**: Responsive scaling
- **Spacing**: Proportional adjustments
- **Layout**: Single-column priority

## State Management Mapping

### LiveKit States → UI States
- **Connecting**: Thinking state (spinner)
- **Connected**: Idle state (ready to listen)
- **Speaking (Local)**: Listening state (mic active)
- **Speaking (Remote)**: Speaking state (agent talking)
- **Disconnected**: Error state (connection lost)

### Visual State Indicators
- **Idle**: Muted colors, ear icon
- **Listening**: Blue colors, mic icon, pulse
- **Thinking**: Yellow colors, spinner icon
- **Speaking**: Green colors, speaker icon, waveform
- **Error**: Red colors, warning icon

## Performance Considerations

### Optimization Techniques
- **Lazy Loading**: Components load on demand
- **Animation Throttling**: Reduced motion preference
- **Image Optimization**: Proper sizing and formats
- **Bundle Splitting**: Code splitting by route

### Accessibility Performance
- **Reduced Motion**: Respects user preferences
- **High Contrast**: System preference detection
- **Font Scaling**: Supports system font size
- **Keyboard Navigation**: Full keyboard support

## Testing Guidelines

### Visual Testing
- **Color Blindness**: Test with color filters
- **Low Vision**: Test with zoom up to 200%
- **High Contrast**: Test in high contrast mode
- **Dark Mode**: Ensure proper contrast ratios

### Interaction Testing
- **Touch**: Test on actual devices
- **Keyboard**: Full keyboard navigation
- **Screen Reader**: Test with NVDA/JAWS/VoiceOver
- **Voice Control**: Test with Dragon/Voice Control

## Conclusion

This UI implementation strictly follows the UI.md design system principles while adapting them for web technologies. The focus remains on:

1. **Accessibility First**: Large targets, high contrast, clear feedback
2. **Cognitive Simplicity**: Minimal distractions, clear hierarchy
3. **Emotional Comfort**: Calm colors, gentle animations, supportive tone
4. **Technical Excellence**: Performance, responsiveness, standards compliance

The result is a voice-first interface that feels like a true Cognitive Companion rather than a generic chatbot, specifically designed for elderly users with potential cognitive challenges.