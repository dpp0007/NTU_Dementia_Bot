# Dementia Cognitive Companion Agent - Complete Requirements Blueprint

## 1. Functional Requirements

### Core Cognitive Exercises
- **Memory Exercises**
  - Word list recall (immediate, delayed, recognition)
  - Story recall with structured prompts
  - Visual memory tasks (describe images after viewing)
  - Personal memory validation (family photos, life events)
  - Sequential memory (number sequences, daily routines)

- **Verbal Fluency Exercises**
  - Category fluency (animals, foods, objects in 60 seconds)
  - Letter fluency (words starting with specific letters)
  - Semantic fluency with difficulty scaling
  - Sentence completion tasks
  - Rhyming and word association games

- **Executive Function & Reasoning**
  - Clock drawing interpretation via voice description
  - Problem-solving scenarios (daily living situations)
  - Planning tasks (meal preparation, appointment scheduling)
  - Abstract reasoning (similarities, differences)
  - Multi-step instruction following

### Cognitive Tracking & Analytics
- **Session Scoring System**
  - Real-time performance scoring per exercise
  - Difficulty adjustment based on performance
  - Progress tracking over time (daily, weekly, monthly)
  - Cognitive domain-specific metrics
  - Baseline establishment and deviation detection

- **Pattern Recognition**
  - Decline detection algorithms
  - Good day vs. bad day identification
  - Time-of-day performance patterns
  - Exercise preference and engagement tracking
  - Fatigue and confusion indicators

### Conversational Support
- **Daily Check-ins**
  - Mood assessment through voice analysis
  - Sleep quality inquiry
  - Medication reminders
  - Social interaction encouragement
  - Routine reinforcement

- **Crisis Detection & Response**
  - Confusion state identification
  - Agitation detection through voice patterns
  - Emergency contact protocols
  - Calm-down techniques and redirection
  - Safety assessment questions

## 2. Technical Requirements

### Backend Infrastructure
- **Python 3.9+ with uv package manager**
- **LiveKit Agents SDK 1.2+**
- **FastAPI or Flask for REST API endpoints**
- **PostgreSQL 14+ for structured data**
- **Redis for session caching and real-time data**
- **Celery for background task processing**
- **Docker containers with health checks**
- **Nginx reverse proxy with SSL termination**

### Frontend Stack
- **Next.js 15+ with React 19**
- **TypeScript for type safety**
- **LiveKit Client SDK 2.15+**
- **Tailwind CSS for responsive design**
- **React Hook Form for data collection**
- **Chart.js or Recharts for progress visualization**
- **PWA capabilities for offline access**

### AI/ML Components
- **Deepgram Nova-3 STT with medical vocabulary**
- **Google Gemini 2.5 Flash with custom system prompts**
- **Murf Falcon TTS with elderly-friendly voice settings**
- **Voice emotion analysis (Azure Cognitive Services or similar)**
- **Speech pattern analysis for cognitive assessment**

## 3. Cognitive Science Requirements

### Assessment Protocols
- **Montreal Cognitive Assessment (MoCA) elements**
- **Mini-Mental State Examination (MMSE) components**
- **Clock Drawing Test scoring algorithms**
- **Verbal fluency normative data by age/education**
- **Memory assessment standardized protocols**

### Cognitive Domain Mapping
- **Memory**: Immediate, delayed, working, episodic, semantic
- **Language**: Comprehension, expression, naming, repetition
- **Executive Function**: Planning, inhibition, flexibility, working memory
- **Attention**: Sustained, selective, divided attention
- **Visuospatial**: Spatial orientation, construction, perception

### Difficulty Scaling Algorithms
- **Adaptive testing protocols**
- **Item Response Theory (IRT) implementation**
- **Performance-based difficulty adjustment**
- **Fatigue detection and session length optimization**
- **Personalized exercise selection based on cognitive profile**

## 4. Data Requirements

### User Profile Data
```sql
-- User demographics and medical history
user_id, age, education_level, primary_language, 
diagnosis_stage, medication_list, emergency_contacts,
baseline_cognitive_scores, preferred_exercise_types
```

### Session Data
```sql
-- Each interaction session
session_id, user_id, start_time, end_time, session_type,
exercises_completed, overall_mood, fatigue_level,
technical_issues, caregiver_present
```

### Exercise Performance Data
```sql
-- Individual exercise results
exercise_id, session_id, exercise_type, difficulty_level,
start_time, completion_time, score, errors_made,
hints_used, emotional_state, voice_quality_metrics
```

### Longitudinal Tracking Data
```sql
-- Trends and patterns over time
date, cognitive_domain, performance_score, 
trend_direction, statistical_significance,
intervention_recommendations, caregiver_alerts
```

## 5. UX and Accessibility Requirements

### Voice Interface Design
- **Clear, slow speech patterns from TTS**
- **Pause allowances for processing time**
- **Repeat and clarification mechanisms**
- **Simple, consistent command structure**
- **Error recovery and graceful degradation**

### Visual Interface (for caregivers)
- **High contrast, large text (minimum 16px)**
- **Simple navigation with breadcrumbs**
- **Progress dashboards with clear metrics**
- **Emergency contact integration**
- **Printable reports for healthcare providers**

### Accessibility Compliance
- **WCAG 2.1 AA compliance**
- **Screen reader compatibility**
- **Keyboard navigation support**
- **Voice command alternatives**
- **Cognitive load minimization**

## 6. Safety and Ethical Requirements

### Safety Protocols
- **Crisis detection algorithms**
- **Emergency contact automation**
- **Medication reminder safety checks**
- **Confusion state management**
- **Agitation de-escalation techniques**

### Ethical Guidelines
- **Informed consent processes**
- **Data minimization principles**
- **Right to withdraw participation**
- **Caregiver involvement protocols**
- **Healthcare provider integration**

### Privacy Protection
- **HIPAA compliance framework**
- **End-to-end encryption for voice data**
- **Local data processing where possible**
- **Anonymized analytics**
- **Secure data deletion procedures**

## 7. Backend System Components

### Core Agent Files
```python
# src/dementia_agent.py - Main agent class
# src/cognitive_exercises/ - Exercise implementations
# src/scoring/ - Performance evaluation logic
# src/analytics/ - Pattern recognition and trends
# src/safety/ - Crisis detection and response
# src/database/ - Data models and migrations
# src/api/ - REST endpoints for frontend
# src/utils/ - Helper functions and validators
```

### Database Models
```python
# models/user.py - User profile and settings
# models/session.py - Session tracking
# models/exercise.py - Exercise definitions and results
# models/cognitive_profile.py - Cognitive assessment data
# models/caregiver.py - Caregiver information and permissions
# models/alert.py - System alerts and notifications
```

### Background Services
```python
# services/trend_analysis.py - Daily/weekly analysis
# services/alert_processor.py - Alert generation and dispatch
# services/report_generator.py - Progress reports
# services/data_cleanup.py - Data retention and cleanup
```

## 8. Frontend System Components

### Core Pages
```typescript
// pages/dashboard.tsx - Main user interface
// pages/exercise-session.tsx - Active exercise interface
// pages/progress.tsx - Progress tracking and reports
// pages/settings.tsx - User preferences and configuration
// pages/caregiver-portal.tsx - Caregiver dashboard
// pages/emergency.tsx - Crisis management interface
```

### Components
```typescript
// components/VoiceInterface.tsx - Main voice interaction
// components/ExercisePlayer.tsx - Exercise execution
// components/ProgressChart.tsx - Visual progress tracking
// components/AlertSystem.tsx - Notification management
// components/EmergencyButton.tsx - Quick access to help
// components/SessionTimer.tsx - Session duration tracking
```

### Hooks and Utilities
```typescript
// hooks/useVoiceRecognition.ts - Speech recognition
// hooks/useCognitiveSession.ts - Session management
// hooks/useProgressTracking.ts - Progress data
// utils/scoreCalculation.ts - Performance scoring
// utils/voiceAnalysis.ts - Voice pattern analysis
```

## 9. LLM Prompt Engineering Needs

### System Prompts
```
# Primary Agent Persona
You are a compassionate cognitive companion for individuals with early-stage dementia. 
Speak slowly, clearly, and patiently. Always validate feelings and provide encouragement.
Use simple language and repeat important information when needed.

# Exercise Facilitation Prompts
For memory exercises: "I'm going to read you a list of words. Listen carefully and try to remember them..."
For fluency tasks: "Let's think of as many animals as we can. Take your time, there's no rush..."
For reasoning: "I'd like you to help me solve a problem. We'll work through it together step by step..."

# Crisis Management Prompts
If confusion detected: "It's okay to feel confused. Let's take a deep breath together. You're safe..."
If agitation detected: "I can hear you're feeling frustrated. That's completely normal. Let's try something calming..."
```

### Dynamic Prompt Templates
```python
# Difficulty adjustment prompts
EASY_PROMPT = "Let's start with something simple and familiar..."
MEDIUM_PROMPT = "You're doing great! Let's try something a bit more challenging..."
HARD_PROMPT = "I know you can handle this. Take your time and think it through..."

# Encouragement variations
POSITIVE_FEEDBACK = ["Excellent work!", "You're doing wonderfully!", "That's exactly right!"]
GENTLE_CORRECTION = ["Let's try that again together", "Almost there, let's think about it differently"]
```

## 10. Scoring Logic Requirements

### Exercise Scoring Algorithms
```python
# Memory scoring
def score_word_recall(words_presented, words_recalled, time_taken):
    accuracy = len(words_recalled) / len(words_presented)
    speed_bonus = max(0, (60 - time_taken) / 60 * 0.2)
    return min(100, (accuracy + speed_bonus) * 100)

# Fluency scoring
def score_category_fluency(words_generated, time_limit=60):
    unique_words = len(set(words_generated))
    rate_per_minute = unique_words / (time_limit / 60)
    age_adjusted_score = compare_to_normative_data(rate_per_minute, user_age)
    return age_adjusted_score

# Executive function scoring
def score_problem_solving(steps_completed, hints_used, time_taken):
    completion_score = steps_completed / total_steps * 70
    efficiency_score = max(0, 30 - (hints_used * 5))
    return completion_score + efficiency_score
```

### Trend Analysis
```python
# Cognitive decline detection
def detect_decline_pattern(scores, time_window_days=30):
    recent_scores = get_scores_in_window(scores, time_window_days)
    trend_slope = calculate_linear_regression_slope(recent_scores)
    significance = statistical_significance_test(trend_slope)
    return {
        'declining': trend_slope < -0.5 and significance < 0.05,
        'stable': abs(trend_slope) <= 0.5,
        'improving': trend_slope > 0.5 and significance < 0.05
    }
```

## 11. Database Schema Needs

### Core Tables
```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    created_at TIMESTAMP,
    age INTEGER,
    education_years INTEGER,
    diagnosis_stage VARCHAR(50),
    primary_language VARCHAR(10),
    timezone VARCHAR(50),
    emergency_contact_name VARCHAR(255),
    emergency_contact_phone VARCHAR(20),
    baseline_moca_score INTEGER,
    baseline_mmse_score INTEGER
);

-- Sessions table
CREATE TABLE sessions (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    session_type VARCHAR(50),
    mood_rating INTEGER CHECK (mood_rating >= 1 AND mood_rating <= 5),
    fatigue_level INTEGER CHECK (fatigue_level >= 1 AND fatigue_level <= 5),
    technical_issues TEXT,
    caregiver_present BOOLEAN
);

-- Exercises table
CREATE TABLE exercises (
    id UUID PRIMARY KEY,
    session_id UUID REFERENCES sessions(id),
    exercise_type VARCHAR(100),
    cognitive_domain VARCHAR(50),
    difficulty_level INTEGER CHECK (difficulty_level >= 1 AND difficulty_level <= 5),
    start_time TIMESTAMP,
    completion_time TIMESTAMP,
    score DECIMAL(5,2),
    max_possible_score DECIMAL(5,2),
    errors_made INTEGER,
    hints_used INTEGER,
    completed BOOLEAN,
    raw_response_data JSONB
);

-- Cognitive profiles table
CREATE TABLE cognitive_profiles (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    assessment_date DATE,
    memory_score DECIMAL(5,2),
    language_score DECIMAL(5,2),
    executive_score DECIMAL(5,2),
    attention_score DECIMAL(5,2),
    visuospatial_score DECIMAL(5,2),
    overall_score DECIMAL(5,2),
    assessment_notes TEXT
);

-- Alerts table
CREATE TABLE alerts (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    alert_type VARCHAR(50),
    severity VARCHAR(20),
    message TEXT,
    created_at TIMESTAMP,
    resolved_at TIMESTAMP,
    caregiver_notified BOOLEAN,
    healthcare_provider_notified BOOLEAN
);
```

### Indexes and Performance
```sql
-- Performance indexes
CREATE INDEX idx_sessions_user_date ON sessions(user_id, start_time);
CREATE INDEX idx_exercises_session_type ON exercises(session_id, exercise_type);
CREATE INDEX idx_cognitive_profiles_user_date ON cognitive_profiles(user_id, assessment_date);
CREATE INDEX idx_alerts_user_unresolved ON alerts(user_id, resolved_at) WHERE resolved_at IS NULL;
```

## 12. Integration Requirements (App ↔ Web Agent)

### API Endpoints
```python
# REST API endpoints
POST /api/sessions/start - Initialize new session
PUT /api/sessions/{id}/end - Complete session
POST /api/exercises/submit - Submit exercise results
GET /api/progress/{user_id} - Get progress data
POST /api/alerts/create - Create system alert
GET /api/cognitive-profile/{user_id} - Get cognitive assessment

# WebSocket endpoints
/ws/voice-session - Real-time voice communication
/ws/exercise-updates - Live exercise progress
/ws/alerts - Real-time alert notifications
```

### Data Synchronization
```python
# Real-time data sync
class SessionSyncManager:
    def sync_exercise_progress(self, session_id, exercise_data):
        # Update database
        # Notify frontend via WebSocket
        # Trigger analytics if needed
    
    def sync_voice_metrics(self, session_id, voice_analysis):
        # Store voice quality metrics
        # Update mood/confusion indicators
        # Trigger alerts if necessary
```

### Authentication & Authorization
```python
# JWT token management
# Role-based access (user, caregiver, healthcare provider)
# Session management with automatic timeout
# API rate limiting for security
```

## 13. Testing & Evaluation Requirements

### Unit Tests
```python
# test_cognitive_exercises.py - Exercise logic testing
# test_scoring_algorithms.py - Scoring accuracy tests
# test_voice_processing.py - STT/TTS integration tests
# test_database_operations.py - Data persistence tests
# test_alert_system.py - Alert generation and dispatch tests
```

### Integration Tests
```python
# test_agent_session_flow.py - Complete session workflow
# test_api_endpoints.py - REST API functionality
# test_websocket_communication.py - Real-time communication
# test_frontend_backend_integration.py - Full stack testing
```

### Clinical Validation Tests
```python
# test_cognitive_assessment_validity.py - Clinical accuracy
# test_normative_data_comparison.py - Age/education adjustments
# test_decline_detection_sensitivity.py - Early warning accuracy
# test_safety_protocols.py - Crisis detection and response
```

### Performance Tests
```python
# test_voice_latency.py - Real-time communication delays
# test_concurrent_users.py - Multi-user system load
# test_database_performance.py - Query optimization
# test_memory_usage.py - Resource consumption monitoring
```

## 14. Deployment Requirements

### Docker Configuration
```dockerfile
# Dockerfile.backend
FROM python:3.11-slim
RUN apt-get update && apt-get install -y \
    postgresql-client \
    redis-tools \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY src/ /app/src/
WORKDIR /app
CMD ["python", "src/agent.py", "start"]

# Dockerfile.frontend
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build
CMD ["npm", "start"]
```

### Docker Compose
```yaml
# docker-compose.yml
version: '3.8'
services:
  postgres:
    image: postgres:14
    environment:
      POSTGRES_DB: dementia_agent
      POSTGRES_USER: agent_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    
  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
  
  backend:
    build: ./backend
    environment:
      DATABASE_URL: postgresql://agent_user:${DB_PASSWORD}@postgres:5432/dementia_agent
      REDIS_URL: redis://redis:6379
      LIVEKIT_URL: ${LIVEKIT_URL}
      LIVEKIT_API_KEY: ${LIVEKIT_API_KEY}
      LIVEKIT_API_SECRET: ${LIVEKIT_API_SECRET}
    depends_on:
      - postgres
      - redis
  
  frontend:
    build: ./frontend
    environment:
      NEXT_PUBLIC_API_URL: http://backend:8000
      LIVEKIT_URL: ${LIVEKIT_URL}
    depends_on:
      - backend
  
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
```

### Cloud Infrastructure (AWS/GCP/Azure)
```yaml
# Kubernetes deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: dementia-agent-backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: dementia-agent-backend
  template:
    spec:
      containers:
      - name: backend
        image: dementia-agent-backend:latest
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: db-secret
              key: url
```

## 15. Performance and Latency Requirements

### Voice Processing Latency
- **STT Processing**: < 200ms for real-time transcription
- **LLM Response Generation**: < 1000ms for cognitive exercises
- **TTS Synthesis**: < 300ms using Murf Falcon
- **End-to-end Voice Latency**: < 1500ms total

### System Performance Targets
```python
# Performance monitoring
class PerformanceMetrics:
    MAX_VOICE_LATENCY = 1500  # milliseconds
    MAX_DATABASE_QUERY_TIME = 100  # milliseconds
    MAX_CONCURRENT_SESSIONS = 100
    MIN_UPTIME_PERCENTAGE = 99.5
    MAX_MEMORY_USAGE_MB = 512
    MAX_CPU_USAGE_PERCENT = 70
```

### Scalability Requirements
- **Concurrent Users**: Support 100+ simultaneous sessions
- **Database Performance**: < 100ms query response time
- **Auto-scaling**: Horizontal scaling based on CPU/memory usage
- **Load Balancing**: Distribute traffic across multiple instances

## 16. Security and User Privacy Requirements

### Data Encryption
```python
# Encryption configuration
ENCRYPTION_SETTINGS = {
    'voice_data': 'AES-256-GCM',
    'database': 'TLS 1.3',
    'api_communication': 'HTTPS with TLS 1.3',
    'file_storage': 'AES-256 at rest',
    'backup_encryption': 'GPG with 4096-bit keys'
}
```

### Authentication & Authorization
```python
# Security implementation
class SecurityManager:
    def implement_mfa(self):
        # Multi-factor authentication for caregivers
        pass
    
    def setup_rbac(self):
        # Role-based access control
        # User: basic access to own data
        # Caregiver: access to assigned users
        # Healthcare Provider: clinical data access
        # Admin: system management
        pass
    
    def audit_logging(self):
        # Log all data access and modifications
        # HIPAA-compliant audit trails
        pass
```

### Privacy Protection
```python
# Privacy compliance
class PrivacyManager:
    def anonymize_analytics_data(self):
        # Remove PII from analytics
        pass
    
    def implement_data_retention(self):
        # Automatic data deletion after retention period
        pass
    
    def handle_data_subject_requests(self):
        # GDPR/CCPA compliance for data requests
        pass
```

### Compliance Requirements
- **HIPAA Compliance**: Healthcare data protection
- **GDPR Compliance**: EU privacy regulations
- **CCPA Compliance**: California privacy laws
- **SOC 2 Type II**: Security and availability controls
- **FDA Guidelines**: Medical device software considerations

---

## Implementation Priority Order

1. **Phase 1**: Core voice pipeline and basic exercises
2. **Phase 2**: Database schema and user management
3. **Phase 3**: Cognitive assessment and scoring
4. **Phase 4**: Frontend interface and progress tracking
5. **Phase 5**: Safety systems and alert mechanisms
6. **Phase 6**: Analytics and trend detection
7. **Phase 7**: Security hardening and compliance
8. **Phase 8**: Performance optimization and scaling
9. **Phase 9**: Clinical validation and testing
10. **Phase 10**: Production deployment and monitoring

This blueprint provides the complete technical foundation needed to build a production-ready dementia cognitive companion agent.