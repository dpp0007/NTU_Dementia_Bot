# Dementia Care App - UI Documentation

## Overview
The Dementia Care App is a Flutter-based mobile application designed to provide comprehensive cognitive care and assessment for elderly users, particularly those with dementia. The UI is built with accessibility, simplicity, and user-friendliness as core principles.

## Technology Stack
- **Framework**: Flutter (3.9.2+)
- **Language**: Dart
- **State Management**: Provider (v6.0.0)
- **UI Design System**: Material 3
- **Typography**: Google Fonts (Poppins)
- **Storage**: SharedPreferences, Flutter Secure Storage
- **Database**: MongoDB (via mongo_dart)
- **Charts**: FL Chart (v0.65.0)
- **Animations**: Flutter Animate (v4.2.0), Lottie (v2.7.0)

## App Architecture

### Root Structure
```
lib/
├── main.dart           # App entry point with MultiProvider setup
├── theme/
│   └── app_theme.dart  # Theme definitions and Material 3 styling
├── screens/            # UI screens
├── providers/          # State management (Provider pattern)
├── services/           # API & service layer
├── models/             # Data models
└── ...
```

## Theme System

### Color Palettes
The app includes **5 customizable theme options** that users can switch between:

1. **Calm Blue** - Cool, calming blues with green accents
   - Primary: `#4A90E2`, Secondary: `#7B68EE`, Accent: `#50C878`
   
2. **Sunset** - Warm orange and golden tones
   - Primary: `#FF6B6B`, Secondary: `#FFA500`, Accent: `#FFD93D`
   
3. **Forest** - Natural green palette
   - Primary: `#2D5016`, Secondary: `#6B8E23`, Accent: `#90EE90`
   
4. **Lavender** - Soft purple and violet tones
   - Primary: `#B19CD9`, Secondary: `#DDA0DD`, Accent: `#EE82EE`
   
5. **Ocean** - Deep blue maritime colors
   - Primary: `#0077BE`, Secondary: `#00A8E8`, Accent: `#00C9FF`

### Theme Features
- **Material 3 Design**: Full Material 3 support with dynamic color system
- **Theme Persistence**: Selected theme is saved via SharedPreferences
- **Runtime Switching**: Users can change themes on-the-fly via bottom sheet modal
- **Consistent Typography**: All themes use Google Fonts (Poppins family)
  - Display Large: 32px, Bold
  - Display Medium: 28px, Bold
  - Headline Small: 20px, Semi-bold
  - Body Medium: 16px, Regular
  - Body Small: 14px, Regular

## Navigation Structure

### Main Navigation Flow
```
LoginScreen / SignupScreen
    ↓
HomeScreen (Bottom Navigation Bar with 4 tabs)
├── Dashboard Tab (DashboardTab)
├── Tests Tab (TestsScreen)
├── Games Tab (GamesScreen)
└── Profile Tab (ProfileScreen)
```

### Screen Components

#### 1. **Authentication Screens**

##### LoginScreen (`screens/auth/login_screen.dart`)
- **Purpose**: User authentication entry point
- **Features**:
  - Email input field with validation
  - Password input field with show/hide toggle
  - "Remember me" functionality (optional)
  - Login button with error handling
  - Link to signup screen
  - SafeArea wrapper for notch/status bar safety
  - SingleChildScrollView for responsive layout on small screens
- **State Management**: AuthProvider for login logic
- **Error Handling**: SnackBar notifications for failed login attempts

##### SignupScreen (`screens/auth/signup_screen.dart`)
- **Purpose**: New user registration
- **Features**:
  - Full name input
  - Email input
  - Password input with confirmation
  - Age/DOB input
  - Caregiver contact information (optional)
  - Form validation
  - Error feedback via SnackBars

#### 2. **Home Screen** (`screens/home/home_screen.dart`)

**Main Container Widget**:
- **AppBar**:
  - Title: "Dementia Care"
  - Theme selector button (Palette icon)
  - Logout button
  - Centered title styling
  
- **Bottom Navigation Bar**:
  - 4 navigation items with fixed positioning
  - Icons: Home, Assessment, Games, Person
  - Labels: Dashboard, Tests, Games, Profile
  - Smooth tab switching with state management

**Key Features**:
- Theme selector modal bottom sheet showing all 5 theme options
- Visual feedback for selected theme (bold border)
- Logout functionality with navigation back to login
- Persistent navigation state

#### 3. **Dashboard Tab** (`DashboardTab`)
- Welcome message personalized to user
- Quick stats cards:
  - Cognitive health score
  - Games played this week
  - Tests completed
  - Streak counter
- Quick action buttons
- Recent activity section
- Health insights visualization (using FL Chart)

#### 4. **Tests Screen** (`screens/tests/tests_screen.dart`)
- List of available cognitive assessments
- Test cards displaying:
  - Test name
  - Description
  - Difficulty level
  - Last completed date
  - Start button
  - Performance history graph

**Test Types Supported**:
- Boston Naming Test
- Category Fluency
- Delayed Recall
- Digit Span
- MMSE (Mini-Mental State Examination)
- Montreal Cognitive Assessment (MoCA)

#### 5. **Games Screen** (`screens/games/games_screen.dart`)

**Game Cards Layout**:
- Grid/List display of available games
- Each card includes:
  - Emoji icon
  - Game title
  - Description
  - Difficulty badge (Easy/Medium/Hard)
  - Tap-to-play action

**Available Games**:

1. **Boston Naming Game** (`boston_naming_game.dart`)
   - Difficulty: Medium
   - Shows images, user names objects
   - Scoring based on accuracy
   - Time-based performance tracking

2. **Category Fluency Game** (`category_fluency_game.dart`)
   - Difficulty: Medium
   - Timed game (60 seconds)
   - User names items in given category
   - Score based on unique valid items

3. **Delayed Recall Game** (`delayed_recall_game.dart`)
   - Difficulty: Hard
   - Multi-stage: learning → delay → recall
   - Tests memory retention
   - Adaptive difficulty based on performance

4. **Digit Span Game** (`digit_span_game.dart`)
   - Difficulty: Hard
   - Display and recall number sequences
   - Sequences increase in length
   - Tests working memory and concentration

#### 6. **Profile Screen** (`screens/profile/profile_screen.dart`)

**User Profile Section**:
- Circular avatar with initials/icon
- User full name
- Email address
- Join date

**Personal Information Card**:
- Age/Date of Birth
- Gender
- Contact information
- Emergency contact (for caregiver)

**Health Information**:
- Cognitive assessment history
- Performance trends
- Personalized care plan
- Medication reminders (if applicable)

**Settings Section**:
- Notification preferences
- Privacy settings
- Data export
- Change password
- Logout button

**Statistics Dashboard**:
- Games played count
- Tests completed count
- Average scores
- Consistency streak
- Performance graphs

#### 7. **Personalized Care Screen** (`screens/care/personalized_care_screen.dart`)
- Customized care recommendations
- Progress tracking
- Care plan modifications
- Integration with backend assessment data
- Activity suggestions based on cognitive profile

## UI Components

### Reusable Widgets

#### Card Components
```dart
Card(
  child: Padding(
    padding: const EdgeInsets.all(16.0),
    child: // content
  ),
)
```
- Used for grouping related information
- Consistent padding and elevation
- Shadow effects for depth

#### Button Styles
- **Primary Buttons**: Full-width elevated buttons for main actions
- **Secondary Buttons**: Outlined buttons for alternative actions
- **Icon Buttons**: For toolbar actions (logout, theme selector)
- **Floating Action Buttons**: For quick actions (if used)

#### Input Fields
- TextFields with InputDecoration
- Label text, hint text, and prefix icons
- Email validation
- Password visibility toggle
- Error message display

#### Modal Bottom Sheet
- Theme selector modal
- Settings menu
- Information dialogs
- Custom height and rounded corners

### Animation & Micro-interactions
- **Flutter Animate**: Smooth transitions and animations
- **Lottie**: Animated illustrations for:
  - Loading states
  - Success messages
  - Empty states
- **Page Transitions**: Material page routes with smooth animations

## Responsive Design

### Layout Strategy
- **SafeArea**: Protects content from notches and status bars
- **SingleChildScrollView**: Prevents overflow on smaller screens
- **Flexible/Expanded**: Dynamic sizing for different screen sizes
- **MediaQuery**: Optional breakpoints for tablet layouts

### Padding & Spacing
- Consistent edge padding: 16-24px
- Inter-element spacing: 8-24px
- Card padding: 16px
- Based on Material Design 3 spacing system

## State Management

### Provider Architecture

#### ThemeProvider (`providers/theme_provider.dart`)
- Manages current theme selection
- Persists theme preference to SharedPreferences
- Notifies listeners when theme changes
- Provides list of available themes

#### AuthProvider (`providers/auth_provider.dart`)
- Manages authentication state
- Stores current user information
- Handles login/logout logic
- Tracks login status
- Error state management
- Uses AuthService for API calls

### State Flow
```
UI Events
    ↓
Provider Methods
    ↓
Service Layer (AuthService, etc.)
    ↓
Backend API
    ↓
Provider notifies listeners
    ↓
UI updates via Consumer/Builder
```

## Input & Validation

### Form Validation Rules
- **Email**: Must be valid email format
- **Password**: Minimum 8 characters (varies by requirement)
- **Full Name**: Non-empty string
- **Age**: Numeric, between 18-120
- **Phone**: Valid phone format (if required)

### User Feedback
- Inline error messages below fields
- SnackBar notifications for form-level errors
- Visual feedback on button press
- Loading states during async operations

## Accessibility Features

### Considerations
- Readable font sizes (min 14px for body text)
- High contrast colors for readability
- Large touch targets (min 48x48dp)
- Clear button labels
- Icon + text combinations (not icon-only)
- Proper semantic structure
- Text scaling support

## Performance Optimizations

### Techniques Used
- **Provider Pattern**: Efficient widget rebuilding
- **Consumer Widgets**: Only affected widgets rebuild
- **Lazy Loading**: Screens load on-demand via navigation
- **Image Optimization**: If images are used, should be optimized
- **BuildContext Efficiency**: Proper context usage to avoid unnecessary rebuilds

## API Integration

### Services Layer
- **AuthService**: Handles authentication API calls
  - Login endpoint
  - Signup endpoint
  - Token management
- **Assessment Service**: Fetch test results and history
- **Game Service**: Save game scores and performance data

### HTTP Client
- Uses `Dio` (v5.3.0) for HTTP requests
- Alternative: `http` package (v1.1.0)
- Request/response interceptors for token management
- Error handling and retry logic

## Data Models

### User Model (`models/user_model.dart`)
```dart
User {
  String id
  String email
  String fullName
  int age
  DateTime dateOfBirth
  String gender
  String? caregiverContact
  DateTime createdAt
  DateTime lastLogin
}
```

### Assessment Model (`models/assessment_model.dart`)
```dart
Assessment {
  String id
  String userId
  String testType
  double score
  int duration
  DateTime completedAt
  Map<String, dynamic> answers
  String difficulty
}
```

### Game Model (`models/game_model.dart`)
```dart
GameScore {
  String id
  String userId
  String gameName
  int score
  int duration
  DateTime playedAt
  List<GameRound> rounds
}
```

## Storage & Persistence

### Local Storage
- **SharedPreferences**: Theme selection, user preferences
- **Flutter Secure Storage**: Sensitive data (auth tokens, credentials)
- **SQLite (optional)**: For offline-first game data

### Remote Storage
- **MongoDB**: User profiles, assessment results, game scores
- **Authentication**: Token-based (JWT) with secure storage

## Styling Guidelines

### Typography
- **Font Family**: Google Fonts (Poppins preferred)
- **Font Weights**: 400 (Regular), 600 (Semi-bold), 700 (Bold)
- **Line Height**: 1.5x font size (standard)
- **Letter Spacing**: Minimal, auto-managed by Flutter

### Spacing (8pt Grid System)
- 4px, 8px, 12px, 16px, 24px, 32px, 48px
- Consistent throughout the app

### Elevation & Shadows
- Cards: 2-4dp elevation
- App Bar: 0dp (flat design)
- Floating elements: 4-8dp elevation
- Dialog/Modal: 8dp elevation

### Borders & Corner Radius
- Card corner radius: 12px
- Button corner radius: 8-12px
- Dialog corner radius: 16px
- Minimal border usage (1px where needed)

## Dark Mode (Future Enhancement)
- Material 3 supports automatic dark mode
- Current implementation uses light theme
- Easy to add dark variant by extending AppTheme
- Same color palettes can have dark mode counterparts

## Testing
- Located in `test/` directory
- Flutter Widget tests for UI components
- Integration tests for navigation flows
- Mock providers for testing without backend

## Build & Deployment

### Platform Support
- **Android**: API 24+ (min SDK)
- **iOS**: iOS 11+
- **Web**: Chrome, Firefox, Safari support
- **Desktop**: Windows, macOS, Linux support (if configured)

### Build Configuration
- Uses standard Flutter build system
- Defined in `pubspec.yaml`
- Platform-specific code in respective directories:
  - `android/` - Android implementation
  - `ios/` - iOS implementation
  - `windows/`, `macos/`, `linux/` - Desktop implementations
  - `web/` - Web implementation

## Dependencies Overview

| Package | Version | Purpose |
|---------|---------|---------|
| provider | ^6.0.0 | State management |
| google_fonts | ^6.1.0 | Typography |
| flutter_secure_storage | ^9.0.0 | Secure storage |
| shared_preferences | ^2.2.0 | Local preferences |
| http | ^1.1.0 | HTTP requests |
| dio | ^5.3.0 | Advanced HTTP client |
| fl_chart | ^0.65.0 | Data visualization |
| flutter_animate | ^4.2.0 | Animations |
| lottie | ^2.7.0 | Animated graphics |
| image_picker | ^1.0.0 | Image selection |
| audio_waveforms | ^1.0.0 | Audio visualization |
| pdf | ^3.10.0 | PDF generation |
| printing | ^5.11.0 | Print functionality |
| mongo_dart | 0.10.5 | MongoDB driver |
| intl | ^0.19.0 | Internationalization |
| uuid | ^4.0.0 | UUID generation |
| connectivity_plus | ^5.0.0 | Network detection |

## Future Enhancements

1. **Dark Mode Support**: Add Material 3 dark theme variants
2. **Internationalization**: Multi-language support (i18n)
3. **Voice/Audio Features**: Integration with speech-to-text for games
4. **Offline Support**: PWA support and offline-first architecture
5. **Advanced Analytics**: Detailed performance tracking and predictions
6. **Social Features**: Caregiver collaboration and family sharing
7. **Wearable Integration**: Smartwatch companion app
8. **AR Features**: Augmented reality for memory games
9. **Accessibility Enhancements**: Screen reader support, high contrast mode
10. **Push Notifications**: Reminders and activity notifications

## Troubleshooting & Common Issues

### Navigation Issues
- Ensure proper route naming in `onGenerateRoute`
- Check context availability when navigating
- Use named routes for complex navigation patterns

### Theme Not Updating
- Verify ThemeProvider is at top of widget tree
- Use Consumer or context.watch for theme changes
- Check SharedPreferences is properly initialized

### Performance Issues
- Use Provider selectors to limit rebuilds
- Check for memory leaks in StreamBuilders
- Profile with Flutter DevTools

## Conclusion
The Dementia Care App UI is designed with user accessibility, simplicity, and clarity as primary goals. It leverages Flutter and Material Design 3 to provide a consistent, beautiful, and functional interface for elderly users and caregivers managing cognitive health and dementia care.
