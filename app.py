import streamlit as st
import edge_tts
import asyncio
import os

# पेज सेटिंग
st.set_page_config(page_title="Edge AI Voice Studio Pro", page_icon="🎙️")

st.title("🎙️ Edge AI Voice Studio Pro")
st.markdown("---")

# साइडबार में एडवांस सेटिंग्स
with st.sidebar:
    st.header("🎚️ वॉइस सेटिंग्स")
    
    # भाषा और आवाज़ का चुनाव
    voice_options = {
        "Hindi - Swara (Female)": "hi-IN-SwaraNeural",
        "Hindi - Madhur (Male)": "hi-IN-MadhurNeural",
        "English - Aria (Female)": "en-US-AriaNeural",
        "English - Guy (Male)": "en-US-GuyNeural"
    }
    selected_voice_label = st.selectbox("आवाज़ चुनें:", list(voice_options.keys()))
    voice = voice_options[selected_voice_label]

    # स्पीड कंट्रोल (0% मतलब नॉर्मल)
    speed = st.slider("बोलने की गति (Speed):", min_value=-50, max_value=50, value=0, step=5)
    speed_str = f"{speed:+d}%"

    # पिच कंट्रोल (आवाज़ को पतला या भारी करना)
    pitch = st.slider("आवाज़ की पिच (Pitch):", min_value=-50, max_value=50, value=0, step=5)
    pitch_str = f"{pitch:+d}Hz"

# टेक्स्ट इनपुट एरिया
text_input = st.text_area("अपना टेक्स्ट यहाँ लिखें:", placeholder="नमस्ते, मैं आपकी नई और बेहतर AI आवाज़ हूँ।", height=200)

async def generate_audio(text, voice_name, speed, pitch):
    output_file = "data/edge_pro_output.mp3"
    # Edge-TTS में कम्युनिकेट करते समय रेट और पिच जोड़ना
    communicate = edge_tts.Communicate(text, voice_name, rate=speed, pitch=pitch)
    await communicate.save(output_file)
    return output_file

if st.button("Generate Pro Audio ✨"):
    if text_input.strip():
        with st.spinner("AI आपकी आवाज़ को कस्टमाइज़ कर रहा है..."):
            if not os.path.exists("data"):
                os.makedirs("data")
            
            try:
                # Async फंक्शन चलाना
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                audio_path = loop.run_until_complete(generate_audio(text_input, voice, speed_str, pitch_str))
                
                # ऑडियो प्लेयर
                audio_file = open(audio_path, "rb")
                st.audio(audio_file.read(), format="audio/mp3")
                
                # डाउनलोड बटन
                st.download_button(
                    label="📥 Download Custom MP3",
                    data=audio_file,
                    file_name="edge_pro_audio.mp3",
                    mime="audio/mp3"
                )
                st.success(f"तैयार है! (Speed: {speed_str}, Pitch: {pitch_str})")
            except Exception as e:
                st.error(f"कुछ गड़बड़ हुई: {e}")
    else:
        st.warning("कृपया पहले टेक्स्ट टाइप करें।")