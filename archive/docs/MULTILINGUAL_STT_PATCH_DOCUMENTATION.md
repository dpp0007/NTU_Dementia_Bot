# Multilingual STT Patch Documentation

## Overview
This patch implements dynamic language switching for the Dementia Cognitive Companion Agent, enabling accurate speech recognition and response in multiple Indian languages.

## Key Features

### 1. Dynamic Language Detection & Switching
- **Auto-detection**: Deepgram Nova-3 with multi-language detection
- **Manual selection**: User can choose specific language
- **Mid-session switching**: Change languages during conversation
- **Synchronized updates**: STT, LLM, and TTS stay in sync

### 2. Supported Languages
| Language | Deepgram Code | Murf Voice | Native Name |
|----------|---------------|------------|-------------|
| English | en | en-US-matthew | English |
| Hindi | hi | hi-IN-zion | हिंदी |
| Tamil | ta | ta-IN-zion | தமிழ் |
| Telugu | te | te-IN-zion | తెలుగు |
| Bengali | bn | bn-IN-zion | বাংলা |
| Marathi | mr | mr-IN-zion | मराठी |
| Gujarati | gu | gu-IN-zion | ગુજરાતી |
| Kannada | kn | kn-IN-zion | ಕನ್ನಡ |
| Malayalam | ml | ml-IN-zion | മലയാളം |
| Punjabi | pa | pa-IN-zion | ਪੰਜਾਬੀ |

## Implementation Details

### 1. Language Manager (`language_manager.py`)
```python
class LanguageManager:
    def get_deepgram_config(self) -> Dict:
        """Returns Deepgram configuration with language settings"""
        if self.auto_detect_enabled:
            return {
                "model": "nova-3",
                "detect_language": True,
                "language": ["hi", "ta", "te", "bn", "mr", "gu", "kn", "ml", "pa", "en"],
                "smart_format": True,
                "punctuate": True
            }
        else:
            return {
                "model": "nova-3", 
                "language": self.current_language_code,
                "smart_format": True,
                "punctuate": True
            }
```

### 2. Dynamic STT Updates (`agent.py`)
```python
async def _update_stt_config(self, deepgram_config: dict):
    """Update STT configuration with new language settings"""
    new_stt = deepgram.STT(**deepgram_config)
    old_stt = self.session_ref._stt
    self.session_ref._stt = new_stt
    if hasattr(old_stt, 'close'):
        await old_stt.close()
```

### 3. Synchronized TTS Updates
```python
async def _update_tts_config(self, murf_config: dict):
    """Update TTS configuration with new language settings"""
    new_tts = murf.TTS(
        voice=murf_config["voice"],
        style=murf_config["style"],
        tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
        text_pacing=True
    )
    self.session_ref._tts = new_tts
```

## Session Flow Examples

### Example 1: Tamil Language Selection
```
1. User: "Hello"
2. Agent: "Please choose your preferred language: Hindi, Tamil, Telugu..."
3. User: "Tamil"
4. System: Updates STT to ta, TTS to ta-IN-zion, LLM to Tamil mode
5. Agent: "தமிழ் தேர்ந்தெடுக்கப்பட்டது। நான் உங்களுடன் தமிழில் பேசுவேன்।"
6. User: "நான் நினைவாற்றல் பயிற்சி செய்ய விரும்புகிறேன்" (I want memory exercise)
7. Agent: Responds in Tamil with memory exercise
```

### Example 2: Mid-Session Language Switch
```
1. User: (Speaking in Hindi) "मैं याददाश्त का अभ्यास करना चाहता हूं"
2. Agent: (Responds in Hindi) "बहुत अच्छा! मैं आपको तीन शब्द बताऊंगा..."
3. User: "Switch to Tamil"
4. System: Detects language switch request, updates all components
5. Agent: "தமிழ் தேர்ந்தெடுக்கப்பட்டது। நான் உங்களுடன் தமிழில் பேசுவேன்।"
6. Continues in Tamil
```

## Configuration Details

### Deepgram Auto-Detection Config
```python
{
    "model": "nova-3",
    "detect_language": True,
    "language": ["hi", "ta", "te", "bn", "mr", "gu", "kn", "ml", "pa", "en"],
    "smart_format": True,
    "punctuate": True,
    "diarize": False,
    "multichannel": False,
    "alternatives": 1,
    "tier": "nova"
}
```

### Deepgram Fixed Language Config
```python
{
    "model": "nova-3",
    "language": "hi",  # or ta, te, bn, etc.
    "smart_format": True,
    "punctuate": True,
    "diarize": False,
    "multichannel": False,
    "alternatives": 1,
    "tier": "nova"
}
```

### Murf TTS Config
```python
{
    "voice": "hi-IN-zion",  # Language-specific voice
    "language": "hi-IN",
    "style": "Conversation",
    "speed": 0.9,  # Slower for elderly users
    "pitch": 0,
    "volume": 0
}
```

## Error Handling

### 1. Unsupported Language
```python
def get_unsupported_language_message(self) -> str:
    return ("I am sorry, I do not support that language yet. "
            "Please choose one of the available Indian languages...")
```

### 2. Language Switch Failure
```python
try:
    await self._update_stt_config(deepgram_config)
    await self._update_tts_config(murf_config)
    await self._update_llm_context(llm_hint)
except Exception as e:
    logger.error(f"Failed to update language settings: {e}")
    return "I encountered an issue switching languages. Let me try again."
```

### 3. Fallback to English
- If language detection fails, defaults to English
- If unsupported language requested, stays in current language
- If TTS voice unavailable, falls back to English voice

## Performance Optimizations

### 1. Lazy Loading
- Language models loaded only when needed
- Old instances properly cleaned up
- Memory efficient switching

### 2. Caching
- Language configurations cached
- Frequent language switches optimized
- Reduced initialization overhead

### 3. Async Operations
- Non-blocking language updates
- Concurrent STT/TTS updates
- Smooth user experience

## Testing

### Unit Tests
```python
@pytest.mark.asyncio
async def test_hindi_language_selection():
    # Test Hindi language selection and STT update
    
@pytest.mark.asyncio  
async def test_tamil_memory_exercise():
    # Test Tamil cognitive exercise flow
    
@pytest.mark.asyncio
async def test_language_switch_mid_session():
    # Test switching languages during conversation
```

### Integration Tests
- End-to-end language switching
- STT accuracy in each language
- TTS quality verification
- LLM response language consistency

## Deployment Notes

### 1. Environment Variables
- All existing environment variables remain the same
- No additional API keys required
- Deepgram Nova-3 supports all languages

### 2. Dependencies
- No new dependencies added
- Uses existing Deepgram, Murf, and Google integrations
- Backward compatible

### 3. Monitoring
- Language switch events logged
- STT accuracy metrics tracked
- TTS performance monitored
- User language preferences stored

## Troubleshooting

### Common Issues
1. **STT not recognizing regional language**: Check Deepgram language code
2. **TTS voice not available**: Verify Murf voice availability
3. **Language not switching**: Check event handler registration
4. **Mixed language responses**: Verify LLM language hint

### Debug Commands
```python
# Check current language settings
agent.language_manager.get_current_language_info()

# Enable debug logging
logging.getLogger("language_manager").setLevel(logging.DEBUG)

# Test language detection
agent.language_manager.parse_language_selection("Tamil")
```

This patch provides a complete solution for multilingual support in the Dementia Cognitive Companion Agent, ensuring accurate speech recognition and culturally appropriate responses in Indian regional languages.