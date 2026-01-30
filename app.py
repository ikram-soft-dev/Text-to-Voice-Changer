import streamlit as st
from datetime import datetime

# Import helpers moved to src.translator
from src.translator.tts import generate_speech_gtts, generate_speech_pyttsx3
from src.translator.utils import (
    VOICE_OPTIONS,
    fetch_word_definition,
    is_single_word,
    add_to_history,
    add_to_favorites,
    translate_text,
    count_words,
)

st.set_page_config(page_title="Text to Voice Changer", page_icon="🎤", layout="wide")

# Custom CSS for background
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 50%, #dee2e6 100%);
}
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255, 255, 255, 0.8);
    border-radius: 10px;
}
.stTabs [data-baseweb="tab"] {
    background: rgba(255, 255, 255, 0.6);
    border-radius: 8px;
    margin: 2px;
}
.stSidebar {
    background: rgba(255, 255, 255, 0.7);
}
footer {visibility: hidden;}
footer:after {content:''; visibility: visible; display: block;}
</style>
""", unsafe_allow_html=True)


# Initialize session state
if 'search_history' not in st.session_state:
    st.session_state.search_history = []
if 'favorites' not in st.session_state:
    st.session_state.favorites = []

# helper functions and VOICE_OPTIONS live in src.translator.utils

# Header
st.title("🎤 Text to Voice Changer")
st.caption("🌍 Convert any text to speech with 20+ amazing voices from around the world!")

# Sidebar
with st.sidebar:
    st.header("🎙️ Voice Settings")
    voice_engine = st.selectbox("Voice Engine", ["Google TTS (20+ Voices)", "System TTS (pyttsx3)"])
    
    if voice_engine == "Google TTS (20+ Voices)":
        voice_category = st.selectbox("Voice Category", list(VOICE_OPTIONS.keys()))
        voice_option = st.selectbox("Select Voice", VOICE_OPTIONS[voice_category], format_func=lambda x: x[0])
        selected_lang = voice_option[1]
        selected_accent = voice_option[2]
        speech_slow = st.checkbox("🐢 Slow Speed (Learning Mode)", value=False)
    else:
        voice_type = st.radio("Voice Type", ["Female", "Male"])
        speech_rate = st.slider("Speech Rate", 100, 200, 150)
    
    st.markdown("---")
    st.success("🎉 **20+ Voices Available!**")
    
    # Search History
    if st.session_state.search_history:
        st.markdown("### 📜 Recent Searches")
        for word in st.session_state.search_history[:5]:
            if st.button(f"🔍 {word}", key=f"hist_{word}", use_container_width=True):
                st.session_state.quick_search = word
    
    # Favorites
    if st.session_state.favorites:
        st.markdown("### ⭐ Favorites")
        for word in st.session_state.favorites[:5]:
            col1, col2 = st.columns([3, 1])
            with col1:
                if st.button(f"⭐ {word}", key=f"fav_{word}", use_container_width=True):
                    st.session_state.quick_search = word
            with col2:
                if st.button("❌", key=f"del_{word}"):
                    st.session_state.favorites.remove(word)
                    st.rerun()

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["📚 Dictionary", "🎤 Speak Text", "🌐 Translator", "📊 Text Analysis"])

# Tab 1: Dictionary Lookup
with tab1:
    st.subheader("🔍 Search Word Definition")
    
    # Quick search from history
    default_value = st.session_state.get('quick_search', '')
    if default_value:
        del st.session_state.quick_search
    
    col1, col2 = st.columns([4, 1])
    with col1:
        search_input = st.text_input("Enter a word or sentence:", value=default_value, placeholder="e.g., hello or hi I am boy", key="search")
    with col2:
        st.write("")
        search_btn = st.button("🔍 Search", use_container_width=True, type="primary")

    if search_btn and search_input.strip():
        add_to_history(search_input.strip())
        
        if is_single_word(search_input):
            data = fetch_word_definition(search_input.strip())
            
            if data:
                col_title, col_fav = st.columns([4, 1])
                with col_title:
                    st.success(f"✅ Word Found: **{data['word'].capitalize()}**")
                with col_fav:
                    if st.button("⭐ Add to Favorites"):
                        if add_to_favorites(data['word']):
                            st.success("Added!")
                        else:
                            st.info("Already in favorites!")
                
                # Phonetics
                phonetic = ""
                audio = ""
                if "phonetics" in data:
                    for p in data["phonetics"]:
                        if not phonetic and p.get("text"):
                            phonetic = p["text"]
                        if p.get("audio"):
                            audio = p["audio"]
                            break
                
                col_a, col_b = st.columns(2)
                with col_a:
                    if phonetic:
                        st.info(f"🔊 Pronunciation: **{phonetic}**")
                with col_b:
                    if audio:
                        st.audio(audio, format="audio/mp3")
                
                # Custom TTS
                st.markdown("---")
                st.markdown("**🎙️ Listen in Your Selected Voice:**")
                if voice_engine == "Google TTS (20+ Voices)":
                    tts_audio = generate_speech_gtts(search_input, selected_lang, selected_accent, speech_slow)
                    st.audio(tts_audio, format="audio/mp3")
                else:
                    tts_audio = generate_speech_pyttsx3(search_input, voice_type.lower(), speech_rate)
                    if tts_audio:
                        st.audio(tts_audio, format="audio/mp3")
                
                # Meanings
                st.markdown("---")
                st.subheader("📖 Meanings & Definitions")
                for idx, meaning in enumerate(data["meanings"], 1):
                    with st.expander(f"**{meaning['partOfSpeech'].upper()}** ({len(meaning['definitions'])} definitions)", expanded=idx==1):
                        for i, definition in enumerate(meaning["definitions"], 1):
                            st.markdown(f"**{i}.** {definition['definition']}")
                            if "example" in definition:
                                st.markdown(f"   💡 *Example: {definition['example']}*")
                            if "synonyms" in definition and definition["synonyms"]:
                                st.markdown(f"   🔄 *Synonyms: {', '.join(definition['synonyms'][:5])}*")
                            if "antonyms" in definition and definition["antonyms"]:
                                st.markdown(f"   ↔️ *Antonyms: {', '.join(definition['antonyms'][:5])}*")
            else:
                st.warning(f"⚠️ '{search_input}' not found in dictionary.")
                st.info("🎤 But I can still speak it for you!")
                if voice_engine == "Google TTS (20+ Voices)":
                    tts_audio = generate_speech_gtts(search_input, selected_lang, selected_accent, speech_slow)
                    st.audio(tts_audio, format="audio/mp3")
                else:
                    tts_audio = generate_speech_pyttsx3(search_input, voice_type.lower(), speech_rate)
                    if tts_audio:
                        st.audio(tts_audio, format="audio/mp3")
        else:
            st.info(f"💬 This is a sentence/phrase. I'll speak it for you!")
            st.markdown(f"**Text:** *{search_input}*")
            
            if voice_engine == "Google TTS (20+ Voices)":
                tts_audio = generate_speech_gtts(search_input, selected_lang, selected_accent, speech_slow)
                st.audio(tts_audio, format="audio/mp3")
                st.success(f"✅ Spoken in {voice_option[0]}!")
            else:
                tts_audio = generate_speech_pyttsx3(search_input, voice_type.lower(), speech_rate)
                if tts_audio:
                    st.audio(tts_audio, format="audio/mp3")
                    st.success("✅ Audio generated!")

# Tab 2: Speak Any Text
with tab2:
    st.subheader("🎤 Speak Any Text in Any Language")
    st.caption("Type words, sentences, or paragraphs - I'll speak them all!")
    
    custom_text = st.text_area(
        "Enter text:", 
        height=200, 
        placeholder="Type anything here...\n\nExamples:\n- Hello, how are you?\n- میں ٹھیک ہوں (Urdu)\n- 你好 (Chinese)\n- مرحبا (Arabic)",
        key="speak_text"
    )
    
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        speak_btn = st.button("🔊 Speak Text", use_container_width=True, type="primary")
    with col2:
        clear_btn = st.button("🗑️ Clear", use_container_width=True)
    
    if clear_btn:
        st.rerun()
    
    if speak_btn:
        if custom_text.strip():
            with st.spinner("Generating audio..."):
                if voice_engine == "Google TTS (20+ Voices)":
                    audio = generate_speech_gtts(custom_text, selected_lang, selected_accent, speech_slow)
                    st.audio(audio, format="audio/mp3")
                    st.success(f"✅ Audio generated in **{voice_option[0]}**!")
                else:
                    audio = generate_speech_pyttsx3(custom_text, voice_type.lower(), speech_rate)
                    if audio:
                        st.audio(audio, format="audio/mp3")
                        st.success("✅ Audio generated successfully!")
                    else:
                        st.error("❌ System TTS failed. Try Google TTS instead.")
        else:
            st.warning("⚠️ Please enter some text first!")

# Tab 3: Translator
with tab3:
    st.subheader("🌐 Quick Translator with Voice")
    st.caption("Translate text and hear it in different languages!")
    
    translate_text_input = st.text_area("Enter text to translate:", height=150, placeholder="Type text here...", key="translate")
    
    col1, col2 = st.columns(2)
    with col1:
        target_lang = st.selectbox("Translate to:", [
            ("Urdu", "ur"),
            ("Chinese (Simplified)", "zh-CN"),
            ("Arabic", "ar"),
            ("Spanish", "es"),
            ("French", "fr"),
            ("German", "de"),
            ("Japanese", "ja"),
            ("Korean", "ko"),
            ("Russian", "ru"),
            ("Hindi", "hi")
        ], format_func=lambda x: x[0])
    
    with col2:
        st.write("")
        translate_btn = st.button("🌐 Translate", use_container_width=True, type="primary")
    
    if translate_btn and translate_text_input.strip():
        with st.spinner("Translating..."):
            translated = translate_text(translate_text_input, target_lang[1])
            if translated:
                st.success("✅ Translation Complete!")
                st.markdown(f"**Original:** {translate_text_input}")
                st.markdown(f"**Translated ({target_lang[0]}):** {translated}")
                
                # Speak translated text
                st.markdown("**🔊 Listen to translation:**")
                audio = generate_speech_gtts(translated, target_lang[1], "com", speech_slow)
                st.audio(audio, format="audio/mp3")
            else:
                st.error("❌ Translation failed. Try again!")

# Tab 4: Text Analysis
with tab4:
    st.subheader("📊 Text Analysis & Statistics")
    st.caption("Analyze your text and get detailed statistics!")
    
    analysis_text = st.text_area("Enter text to analyze:", height=200, placeholder="Paste or type your text here...", key="analysis")
    
    if st.button("📊 Analyze Text", type="primary"):
        if analysis_text.strip():
            words, chars, sentences = count_words(analysis_text)
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("📝 Words", words)
            with col2:
                st.metric("🔤 Characters", chars)
            with col3:
                st.metric("📄 Sentences", sentences)
            with col4:
                avg_word_length = round(chars / words, 1) if words > 0 else 0
                st.metric("📏 Avg Word Length", avg_word_length)
            
            st.markdown("---")
            st.markdown("**🎤 Listen to your text:**")
            if voice_engine == "Google TTS (20+ Voices)":
                audio = generate_speech_gtts(analysis_text, selected_lang, selected_accent, speech_slow)
                st.audio(audio, format="audio/mp3")
            else:
                audio = generate_speech_pyttsx3(analysis_text, voice_type.lower(), speech_rate)
                if audio:
                    st.audio(audio, format="audio/mp3")
            
            # Word frequency
            st.markdown("---")
            st.markdown("**📈 Most Common Words:**")
            words_list = analysis_text.lower().split()
            word_freq = {}
            for word in words_list:
                word = word.strip('.,!?;:"()[]{}')
                if len(word) > 3:
                    word_freq[word] = word_freq.get(word, 0) + 1
            
            sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
            for word, count in sorted_words:
                st.write(f"• **{word}**: {count} times")
        else:
            st.warning("⚠️ Please enter some text to analyze!")


