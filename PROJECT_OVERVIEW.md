# Project Overview: LiveKit Voice AI Agent with Murf Falcon TTS

This project is a complete voice AI application built with LiveKit Agents, featuring a Python backend and React frontend. It's specifically configured for the **AI Voice Agents Challenge by murf.ai** and uses **Murf Falcon TTS** for ultra-fast voice synthesis.

## 🏗️ Project Architecture

The project follows a client-server architecture with two main components:

```
├── backend/     # Python LiveKit Agent (Voice AI Backend)
└── frontend/    # Next.js React App (Web Interface)
```

---

## 🐍 Backend Folder (`/backend`)

### **Purpose**
A Python-based LiveKit Agent that handles voice AI interactions, speech processing, and real-time communication.

### **Key Technologies**
- **LiveKit Agents SDK** - Voice AI framework
- **Murf Falcon TTS** - Ultra-fast text-to-speech
- **Google Gemini 2.5 Flash** - Large Language Model
- **Deepgram Nova-3** - Speech-to-text
- **Python 3.9+** with `uv` package manager

### **Core Files Structure**

#### **Main Application**
- `src/agent.py` - Main agent implementation with voice pipeline
- `src/__init__.py` - Package initialization

#### **Configuration & Dependencies**
- `pyproject.toml` - Python project configuration and dependencies
- `uv.lock` - Dependency lock file
- `.env.example` - Environment variables template
- `taskfile.yaml` - Task automation (install, dev, deploy)

#### **Testing**
- `tests/test_agent.py` - Comprehensive agent behavior tests
  - Tests friendly greetings
  - Tests knowledge grounding (refusing unknown info)
  - Tests harmful request refusal

#### **Documentation**
- `README.md` - Detailed setup and usage instructions
- `AGENTS.md` - Development guide for coding agents
- `CLAUDE.md`, `GEMINI.md` - AI assistant specific guides
- `LICENSE` - MIT license

#### **Deployment**
- `Dockerfile` - Production deployment container
- `.dockerignore` - Docker build exclusions

### **Key Features**
- **Voice Pipeline**: STT → LLM → TTS processing
- **Murf Falcon Integration**: Ultra-fast voice synthesis
- **Multilingual Support**: Turn detection and VAD
- **Noise Cancellation**: Background voice filtering
- **Metrics & Logging**: Performance monitoring
- **Production Ready**: Docker deployment support

### **Agent Capabilities**
```python
# Current pipeline configuration:
- STT: Deepgram Nova-3 (speech recognition)
- LLM: Google Gemini 2.5 Flash (conversation AI)
- TTS: Murf Falcon with "matthew" voice (speech synthesis)
- VAD: Silero Voice Activity Detection
- Turn Detection: Multilingual model
```

---

## ⚛️ Frontend Folder (`/frontend`)

### **Purpose**
A modern React/Next.js web application providing a user interface for voice interactions with the LiveKit agent.

### **Key Technologies**
- **Next.js 15.5.2** - React framework
- **React 19** - UI library
- **LiveKit Client SDK** - Real-time communication
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **pnpm** - Package manager

### **Core Files Structure**

#### **Application Core**
- `app/layout.tsx` - Root layout component
- `app/favicon.ico` - Site icon
- `app/(app)/` - Main app routes (closed folder)
- `app/api/` - API routes (closed folder)
- `app/ui/` - UI components (closed folder)

#### **Components**
- `components/app/` - Application-specific components
- `components/livekit/` - LiveKit integration components
- `components/ui/` - Reusable UI components

#### **Configuration**
- `app-config.ts` - App customization settings
- `next.config.ts` - Next.js configuration
- `tsconfig.json` - TypeScript configuration
- `components.json` - Component library config
- `tailwind.config.js` - Tailwind CSS config (implied)

#### **Styling & Assets**
- `styles/` - CSS stylesheets (closed folder)
- `fonts/` - Custom fonts (closed folder)
- `public/` - Static assets (closed folder)

#### **Development Tools**
- `package.json` - Dependencies and scripts
- `pnpm-lock.yaml` - Dependency lock file
- `eslint.config.mjs` - ESLint configuration
- `.prettierrc` - Code formatting rules
- `taskfile.yaml` - Task automation

#### **Utilities**
- `hooks/` - Custom React hooks (closed folder)
- `lib/` - Utility functions (closed folder)

### **Key Features**
- **Real-time Voice Chat**: Direct communication with agent
- **Video Support**: Camera streaming capabilities
- **Screen Sharing**: Share screen with agent
- **Audio Visualization**: Voice level monitoring
- **Theme Support**: Light/dark mode switching
- **Responsive Design**: Mobile and desktop optimized
- **Customizable Branding**: Logo, colors, text configuration

### **App Configuration Options**
```typescript
// Configurable features in app-config.ts:
- Chat input support
- Video input support
- Screen sharing
- Pre-connect buffering
- Custom branding (logo, colors, text)
- LiveKit Cloud Sandbox integration
```

---

## 🔗 Integration & Communication

### **How They Work Together**
1. **Frontend** provides web interface for users
2. **Backend** processes voice through AI pipeline
3. **LiveKit** handles real-time communication between them
4. **Murf Falcon** delivers ultra-fast speech synthesis

### **Data Flow**
```
User Speech → Frontend → LiveKit → Backend Agent
                                      ↓
                                 Voice Pipeline:
                                 STT → LLM → TTS
                                      ↓
User Hears ← Frontend ← LiveKit ← Murf Falcon Audio
```

---

## 🚀 Development Workflow

### **Backend Development**
```bash
cd backend
uv sync                           # Install dependencies
uv run python src/agent.py dev   # Run development server
uv run pytest                    # Run tests
```

### **Frontend Development**
```bash
cd frontend
pnpm install    # Install dependencies
pnpm dev        # Run development server
pnpm build      # Build for production
```

---

## 🎯 Challenge Context

This project is specifically built for the **AI Voice Agents Challenge by murf.ai**, featuring:

- **Murf Falcon TTS**: Consistently fastest TTS API
- **Optimized Pipeline**: Minimal latency voice interactions
- **Production Ready**: Docker deployment and testing suite
- **Extensible**: Easy to add tools and customize behavior

The combination of Murf Falcon's speed with LiveKit's real-time infrastructure creates an ultra-responsive voice AI experience.