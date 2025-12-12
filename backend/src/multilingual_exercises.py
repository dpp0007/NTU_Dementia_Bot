"""
Multilingual Cognitive Exercise Implementations for Indian Languages
"""
from typing import Dict, List, Tuple
from enum import Enum


class IndianLanguage(Enum):
    HINDI = "hi-IN"
    TAMIL = "ta-IN"
    TELUGU = "te-IN"
    BENGALI = "bn-IN"
    MARATHI = "mr-IN"
    GUJARATI = "gu-IN"
    KANNADA = "kn-IN"
    MALAYALAM = "ml-IN"
    PUNJABI = "pa-IN"


class MultilingualExerciseManager:
    """Manages cognitive exercises in multiple Indian languages"""
    
    def __init__(self):
        # Memory words for different languages (3-word sets)
        self.memory_words = {
            IndianLanguage.HINDI: [
                ["बिल्ली", "किताब", "पेड़"],  # cat, book, tree
                ["सूरज", "गाड़ी", "कुत्ता"],  # sun, car, dog
                ["लाल", "बड़ा", "दौड़ना"],   # red, big, run
                ["घर", "खाना", "प्यार"],     # home, food, love
                ["पक्षी", "मछली", "चाँद"]    # bird, fish, moon
            ],
            IndianLanguage.TAMIL: [
                ["பூனை", "புத்தகம்", "மரம்"],     # cat, book, tree
                ["சூரியன்", "கார்", "நாய்"],      # sun, car, dog
                ["சிவப்பு", "பெரிய", "ஓடு"],     # red, big, run
                ["வீடு", "உணவு", "அன்பு"],       # home, food, love
                ["பறவை", "மீன்", "நிலா"]        # bird, fish, moon
            ],
            IndianLanguage.TELUGU: [
                ["పిల్లి", "పుస్తకం", "చెట్టు"],    # cat, book, tree
                ["సూర్యుడు", "కారు", "కుక్క"],     # sun, car, dog
                ["ఎరుపు", "పెద్ద", "పరుగు"],      # red, big, run
                ["ఇల్లు", "ఆహారం", "ప్రేమ"],     # home, food, love
                ["పక్షి", "చేప", "చంద్రుడు"]      # bird, fish, moon
            ],
            IndianLanguage.BENGALI: [
                ["বিড়াল", "বই", "গাছ"],         # cat, book, tree
                ["সূর্য", "গাড়ি", "কুকুর"],      # sun, car, dog
                ["লাল", "বড়", "দৌড়"],          # red, big, run
                ["ঘর", "খাবার", "ভালোবাসা"],    # home, food, love
                ["পাখি", "মাছ", "চাঁদ"]          # bird, fish, moon
            ],
            IndianLanguage.MARATHI: [
                ["मांजर", "पुस्तक", "झाड"],      # cat, book, tree
                ["सूर्य", "गाडी", "कुत्रा"],      # sun, car, dog
                ["लाल", "मोठा", "धावणे"],        # red, big, run
                ["घर", "अन्न", "प्रेम"],         # home, food, love
                ["पक्षी", "मासा", "चंद्र"]        # bird, fish, moon
            ]
        }
        
        # Category naming exercises
        self.categories = {
            IndianLanguage.HINDI: {
                "animals": ["गाय", "बकरी", "हाथी", "शेर", "बंदर"],      # cow, goat, elephant, lion, monkey
                "fruits": ["आम", "केला", "सेब", "संतरा", "अंगूर"],       # mango, banana, apple, orange, grapes
                "colors": ["लाल", "नीला", "हरा", "पीला", "काला"]         # red, blue, green, yellow, black
            },
            IndianLanguage.TAMIL: {
                "animals": ["பசு", "ஆடு", "யானை", "சிங்கம்", "குரங்கு"],   # cow, goat, elephant, lion, monkey
                "fruits": ["மாம்பழம்", "வாழைப்பழம்", "ஆப்பிள்", "ஆரஞ்சு", "திராட்சை"], # mango, banana, apple, orange, grapes
                "colors": ["சிவப்பு", "நீலம்", "பச்சை", "மஞ்சள்", "கருப்பு"]  # red, blue, green, yellow, black
            },
            IndianLanguage.TELUGU: {
                "animals": ["ఆవు", "మేక", "ఏనుగు", "సింహం", "కోతి"],      # cow, goat, elephant, lion, monkey
                "fruits": ["మామిడి", "అరటి", "ఆపిల్", "నారింజ", "ద్రాక్ష"], # mango, banana, apple, orange, grapes
                "colors": ["ఎరుపు", "నీలం", "ఆకుపచ్చ", "పసుపు", "నలుపు"]   # red, blue, green, yellow, black
            },
            IndianLanguage.BENGALI: {
                "animals": ["গরু", "ছাগল", "হাতি", "সিংহ", "বানর"],       # cow, goat, elephant, lion, monkey
                "fruits": ["আম", "কলা", "আপেল", "কমলা", "আঙুর"],         # mango, banana, apple, orange, grapes
                "colors": ["লাল", "নীল", "সবুজ", "হলুদ", "কালো"]         # red, blue, green, yellow, black
            },
            IndianLanguage.MARATHI: {
                "animals": ["गाय", "शेळी", "हत्ती", "सिंह", "माकड"],      # cow, goat, elephant, lion, monkey
                "fruits": ["आंबा", "केळी", "सफरचंद", "संत्रा", "द्राक्षे"], # mango, banana, apple, orange, grapes
                "colors": ["लाल", "निळा", "हिरवा", "पिवळा", "काळा"]       # red, blue, green, yellow, black
            }
        }
        
        # Simple reasoning questions
        self.reasoning_questions = {
            IndianLanguage.HINDI: [
                ("कार और साइकिल में से कौन बड़ा है?", "कार"),           # Which is bigger, car or bicycle?
                ("सूप पीने के लिए क्या इस्तेमाल करते हैं?", "चम्मच"),    # What do you use to drink soup?
                ("आप कहाँ सोते हैं?", "बिस्तर"),                      # Where do you sleep?
                ("घास का रंग क्या है?", "हरा"),                       # What color is grass?
                ("कुत्ते के कितने पैर होते हैं?", "चार")               # How many legs does a dog have?
            ],
            IndianLanguage.TAMIL: [
                ("கார் மற்றும் சைக்கிளில் எது பெரியது?", "கார்"),        # Which is bigger, car or bicycle?
                ("சூப் குடிக்க என்ன பயன்படுத்துவோம்?", "கரண்டி"),      # What do you use to drink soup?
                ("நீங்கள் எங்கே தூங்குவீர்கள்?", "படுக்கை"),           # Where do you sleep?
                ("புல் என்ன நிறம்?", "பச்சை"),                      # What color is grass?
                ("நாய்க்கு எத்தனை கால்கள்?", "நான்கு")               # How many legs does a dog have?
            ],
            IndianLanguage.TELUGU: [
                ("కారు మరియు సైకిల్‌లో ఏది పెద్దది?", "కారు"),          # Which is bigger, car or bicycle?
                ("సూప్ తాగడానికి ఏమి వాడతాము?", "చెంచా"),             # What do you use to drink soup?
                ("మీరు ఎక్కడ నిద్రపోతారు?", "మంచం"),                  # Where do you sleep?
                ("గడ్డి రంగు ఏమిటి?", "ఆకుపచ్చ"),                    # What color is grass?
                ("కుక్కకు ఎన్ని కాళ్లు ఉంటాయి?", "నాలుగు")            # How many legs does a dog have?
            ],
            IndianLanguage.BENGALI: [
                ("গাড়ি আর সাইকেলের মধ্যে কোনটা বড়?", "গাড়ি"),        # Which is bigger, car or bicycle?
                ("স্যুপ খেতে কী ব্যবহার করি?", "চামচ"),              # What do you use to drink soup?
                ("আপনি কোথায় ঘুমান?", "বিছানা"),                    # Where do you sleep?
                ("ঘাসের রং কী?", "সবুজ"),                          # What color is grass?
                ("কুকুরের কয়টা পা আছে?", "চারটা")                   # How many legs does a dog have?
            ],
            IndianLanguage.MARATHI: [
                ("गाडी आणि सायकलमध्ये कोणती मोठी आहे?", "गाडी"),       # Which is bigger, car or bicycle?
                ("सूप प्यायला काय वापरतात?", "चमचा"),               # What do you use to drink soup?
                ("तुम्ही कुठे झोपता?", "पलंग"),                      # Where do you sleep?
                ("गवताचा रंग काय आहे?", "हिरवा"),                   # What color is grass?
                ("कुत्र्याचे किती पाय असतात?", "चार")               # How many legs does a dog have?
            ]
        }
        
        # Encouragement phrases in different languages
        self.encouragement = {
            IndianLanguage.HINDI: [
                "बहुत अच्छा! आप बहुत अच्छा कर रहे हैं!",              # Very good! You are doing very well!
                "शाबाश! यह बिल्कुल सही है!",                        # Well done! This is absolutely correct!
                "अच्छी कोशिश! आप सीख रहे हैं!",                     # Good effort! You are learning!
                "कोई बात नहीं। आराम से करें।"                       # No problem. Take it easy.
            ],
            IndianLanguage.TAMIL: [
                "மிகவும் நல்லது! நீங்கள் நன்றாக செய்கிறீர்கள்!",        # Very good! You are doing very well!
                "சபாஷ்! இது முற்றிலும் சரி!",                        # Well done! This is absolutely correct!
                "நல்ல முயற்சி! நீங்கள் கற்றுக்கொண்டிருக்கிறீர்கள்!",    # Good effort! You are learning!
                "பரவாயில்லை. நிதானமாக செய்யுங்கள்।"                 # No problem. Take it easy.
            ],
            IndianLanguage.TELUGU: [
                "చాలా బాగుంది! మీరు చాలా బాగా చేస్తున్నారు!",           # Very good! You are doing very well!
                "శాబాష్! ఇది పూర్తిగా సరైనది!",                      # Well done! This is absolutely correct!
                "మంచి ప్రయత్నం! మీరు నేర్చుకుంటున్నారు!",              # Good effort! You are learning!
                "పర్వాలేదు. మెల్లగా చేయండి।"                        # No problem. Take it easy.
            ],
            IndianLanguage.BENGALI: [
                "খুব ভালো! আপনি খুব ভালো করছেন!",                   # Very good! You are doing very well!
                "শাবাশ! এটা একদম ঠিক!",                            # Well done! This is absolutely correct!
                "ভালো চেষ্টা! আপনি শিখছেন!",                       # Good effort! You are learning!
                "কোনো সমস্যা নেই। আস্তে করুন।"                     # No problem. Take it easy.
            ],
            IndianLanguage.MARATHI: [
                "खूप छान! तुम्ही खूप चांगले करत आहात!",              # Very good! You are doing very well!
                "शाबास! हे अगदी बरोबर आहे!",                       # Well done! This is absolutely correct!
                "चांगला प्रयत्न! तुम्ही शिकत आहात!",                # Good effort! You are learning!
                "काही हरकत नाही. हळूहळू करा।"                       # No problem. Take it easy.
            ]
        }

    def get_memory_words(self, language: IndianLanguage) -> List[str]:
        """Get 3 words for memory exercise in specified language"""
        import random
        if language in self.memory_words:
            return random.choice(self.memory_words[language])
        return self.memory_words[IndianLanguage.HINDI][0]  # Default to Hindi

    def get_category_items(self, language: IndianLanguage, category: str) -> List[str]:
        """Get category items in specified language"""
        if language in self.categories and category in self.categories[language]:
            return self.categories[language][category]
        return self.categories[IndianLanguage.HINDI].get(category, [])  # Default to Hindi

    def get_reasoning_question(self, language: IndianLanguage) -> Tuple[str, str]:
        """Get reasoning question and answer in specified language"""
        import random
        if language in self.reasoning_questions:
            return random.choice(self.reasoning_questions[language])
        return self.reasoning_questions[IndianLanguage.HINDI][0]  # Default to Hindi

    def get_encouragement_message(self, language: IndianLanguage, performance: str = "good") -> str:
        """Get encouragement message in specified language"""
        import random
        if language in self.encouragement:
            messages = self.encouragement[language]
            if performance == "excellent":
                return messages[0] if len(messages) > 0 else messages[0]
            elif performance == "good":
                return messages[1] if len(messages) > 1 else messages[0]
            elif performance == "effort":
                return messages[2] if len(messages) > 2 else messages[0]
            else:  # "support"
                return messages[3] if len(messages) > 3 else messages[0]
        return self.encouragement[IndianLanguage.HINDI][0]  # Default to Hindi

    def get_language_selection_prompt(self) -> str:
        """Get the language selection prompt"""
        return "Please choose your preferred language: Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada, Malayalam, Punjabi."

    def get_language_confirmation(self, language_name: str) -> str:
        """Get language confirmation message"""
        return f"{language_name} selected. I will speak with you in this language."

    def parse_language_choice(self, user_input: str) -> IndianLanguage:
        """Parse user's language choice from input"""
        user_input = user_input.lower().strip()
        
        language_mapping = {
            "hindi": IndianLanguage.HINDI,
            "हिंदी": IndianLanguage.HINDI,
            "tamil": IndianLanguage.TAMIL,
            "தமிழ்": IndianLanguage.TAMIL,
            "telugu": IndianLanguage.TELUGU,
            "తెలుగు": IndianLanguage.TELUGU,
            "bengali": IndianLanguage.BENGALI,
            "বাংলা": IndianLanguage.BENGALI,
            "marathi": IndianLanguage.MARATHI,
            "मराठी": IndianLanguage.MARATHI,
            "gujarati": IndianLanguage.GUJARATI,
            "ગુજરાતી": IndianLanguage.GUJARATI,
            "kannada": IndianLanguage.KANNADA,
            "ಕನ್ನಡ": IndianLanguage.KANNADA,
            "malayalam": IndianLanguage.MALAYALAM,
            "മലയാളം": IndianLanguage.MALAYALAM,
            "punjabi": IndianLanguage.PUNJABI,
            "ਪੰਜਾਬੀ": IndianLanguage.PUNJABI
        }
        
        for key, language in language_mapping.items():
            if key in user_input:
                return language
                
        # Default to Hindi if no match found
        return IndianLanguage.HINDI