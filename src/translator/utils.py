import requests
import streamlit as st

# Voice configurations moved from app.py
VOICE_OPTIONS = {
    "🇺🇸 English Voices": [
        ("🇺🇸 US - Female", "en", "com"),
        ("🇺🇸 US - Male", "en", "us"),
        ("🇬🇧 UK - Female", "en", "co.uk"),
        ("🇬🇧 UK - Male", "en", "co.uk"),
        ("🇦🇺 Australia - Female", "en", "com.au"),
        ("🇮🇳 India - Female", "en", "co.in"),
        ("🇨🇦 Canada - Female", "en", "ca"),
        ("🇮🇪 Ireland - Female", "en", "ie"),
        ("🇿🇦 South Africa - Female", "en", "co.za")
    ],
    "🇵🇰 Pakistani/Urdu Voices": [
        ("🇵🇰 Pakistani Girl (Urdu)", "ur", "com.pk"),
        ("🇵🇰 Pakistani Woman (Urdu)", "ur", "com"),
        ("🇵🇰 Pakistani English", "en", "co.in"),
        ("🇮🇳 Hindi - Female", "hi", "co.in"),
        ("🇮🇳 Hindi - Male", "hi", "com")
    ],
    "🇨🇳 Chinese Voices": [
        ("🇨🇳 Chinese Girl (Mandarin)", "zh-CN", "com"),
        ("🇨🇳 Chinese Woman (Mandarin)", "zh-CN", "com"),
        ("🇹🇼 Taiwan - Female", "zh-TW", "com"),
        ("🇭🇰 Hong Kong (Cantonese)", "zh-HK", "com")
    ],
    "🌍 Other Languages": [
        ("🇪🇸 Spanish (Spain)", "es", "es"),
        ("🇲🇽 Spanish (Mexico)", "es", "com.mx"),
        ("🇫🇷 French", "fr", "fr"),
        ("🇩🇪 German", "de", "de"),
        ("🇯🇵 Japanese", "ja", "co.jp"),
        ("🇰🇷 Korean", "ko", "co.kr"),
        ("🇷🇺 Russian", "ru", "ru"),
        ("🇮🇹 Italian", "it", "it"),
        ("🇵🇹 Portuguese (Brazil)", "pt", "com.br"),
        ("🇹🇷 Turkish", "tr", "com.tr"),
        ("🇸🇦 Arabic", "ar", "com.sa")
    ]
}


def fetch_word_definition(word: str):
    """Fetch word definition from dictionaryapi.dev"""
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    response = requests.get(url)
    return response.json()[0] if response.status_code == 200 else None


def is_single_word(text: str) -> bool:
    return len(text.strip().split()) == 1


def add_to_history(word: str) -> None:
    if 'search_history' not in st.session_state:
        st.session_state.search_history = []
    if word not in st.session_state.search_history:
        st.session_state.search_history.insert(0, word)
        if len(st.session_state.search_history) > 10:
            st.session_state.search_history.pop()


def add_to_favorites(word: str) -> bool:
    if 'favorites' not in st.session_state:
        st.session_state.favorites = []
    if word not in st.session_state.favorites:
        st.session_state.favorites.append(word)
        return True
    return False


def translate_text(text: str, target_lang: str) -> str | None:
    """Translate text using Google Translate free endpoint."""
    try:
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl={target_lang}&dt=t&q={text}"
        response = requests.get(url)
        if response.status_code == 200:
            result = response.json()
            return result[0][0][0]
    except Exception:
        pass
    return None


def count_words(text: str):
    words = len(text.split())
    chars = len(text)
    sentences = text.count('.') + text.count('!') + text.count('?')
    return words, chars, sentences
