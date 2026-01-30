# 📖 Advanced Dictionary App with 20+ Voices

An advanced dictionary application built with Streamlit that provides word definitions, pronunciations, and text-to-speech functionality with 20+ voice options from around the world.

## Features

### 📚 Dictionary Features:
- 🔍 Search for word definitions from Free Dictionary API
- 🔊 Audio pronunciation (from API or Text-to-Speech fallback)
- 📖 Multiple meanings, parts of speech, examples, synonyms & antonyms
- ⭐ Save favorite words for quick access
- 📜 Search history tracking (last 10 searches)

### 🎙️ Voice Features (20+ Options):
- **🇺🇸 English Voices:** US, UK, Australia, India, Canada, Ireland, South Africa (Male & Female)
- **🇵🇰 Pakistani/Urdu Voices:** Pakistani Girl, Pakistani Woman, Hindi voices
- **🇨🇳 Chinese Voices:** Mandarin (Girl & Woman), Taiwan, Hong Kong (Cantonese)
- **🌍 Other Languages:** Spanish, French, German, Japanese, Korean, Russian, Italian, Portuguese, Turkish, Arabic
- **System TTS (pyttsx3):** Male and Female voices with adjustable speech rate
- 🐢 Slow speed option for learning

### 🌐 Advanced Features:
- 🎤 **Speak Any Text:** Type anything in any language and hear it spoken
- 🌐 **Quick Translator:** Translate text to 10+ languages with voice output
- 📊 **Text Analysis:** Word count, character count, sentence count, word frequency
- 💾 **Favorites & History:** Save and quickly access your favorite words
- 🎨 Modern 4-tab interface with clean design

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

## How to Use

### 📚 Dictionary Tab:
1. Select your preferred voice engine and settings in the sidebar
2. Enter a **single word** (e.g., "hello") to get dictionary definition
3. Or enter a **sentence** (e.g., "hi I am boy") to hear it spoken
4. Click "🔍 Search" button
5. View definitions, examples, synonyms, and antonyms
6. Add words to favorites with ⭐ button
7. Access recent searches from sidebar

### 🎤 Speak Text Tab:
1. Choose your voice settings (accent or male/female voice)
2. Type any text (words, sentences, or paragraphs)
3. Click "🔊 Speak Text" to hear it spoken
4. Supports multiple languages - type in Urdu, Chinese, Arabic, etc.

### 🌐 Translator Tab:
1. Enter text you want to translate
2. Select target language (Urdu, Chinese, Arabic, Spanish, etc.)
3. Click "🌐 Translate" button
4. View translation and listen to pronunciation

### 📊 Text Analysis Tab:
1. Paste or type your text
2. Click "📊 Analyze Text" button
3. View statistics: word count, character count, sentences
4. See most common words in your text
5. Listen to your text being read aloud

## Dependencies

- `streamlit` - Web application framework
- `requests` - HTTP library for API calls
- `gtts` - Google Text-to-Speech for audio generation
- `pyttsx3` - Offline Text-to-Speech engine with male/female voices

## APIs Used

- [Free Dictionary API](https://dictionaryapi.dev/) - Word definitions and pronunciations
- Google Translate API - Text translation (free tier)
- Google Text-to-Speech (gTTS) - Voice generation

## New Features

✨ **Search History** - Automatically saves your last 10 searches
⭐ **Favorites** - Save and manage your favorite words
🌐 **Translator** - Translate to 10+ languages with voice
📊 **Text Analysis** - Detailed statistics and word frequency
🎯 **Smart Detection** - Automatically detects words vs sentences

## Author

**Made by Imtiaz Hussain** 👨💻

---

© 2024 Imtiaz Hussain | Advanced Dictionary App with 20+ Voices
