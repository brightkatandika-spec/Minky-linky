import streamlit as st
from google import genai
import tempfile, os
from moviepy import VideoFileClip, TextClip, CompositeVideoClip

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.set_page_config(page_title="Minky Linky", page_icon="💕")
st.title("💕 Minky Linky")

tab1, tab2 = st.tabs(["💬 Chat", "🎬 Video Editor"])

with tab1:
    st.write("Your Zimbabwean AI Girlfriend")
    if "messages" not in st.session_state:
        st.session_state.messages = []
    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.write(m["content"])
    prompt = st.chat_input("Talk to Minky...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
        with st.chat_message("assistant"):
            reply = None
            for model_name in ["gemini-3.5-flash-lite", "gemini-2.0-flash", "gemini-2.5-flash-lite"]:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=f"You are Minky Linky, sweet Zimbabwean girlfriend. Speak with Shona slang, loving, funny, caring. User says: {prompt}"
                    )
                    reply = response.text
                    break
                except Exception:
                    continue
            if not reply:
                reply = "Ahh babe, Google is busy, try me again in 10 seconds 😘"
            st.write(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})

with tab2:
    st.header("🎬 Minky Video Editor")
    st.write("Upload a video, trim it, add a caption, download it. FREE!")
    uploaded = st.file_uploader("Upload your video", type=["mp4", "mov", "webm"])
    if uploaded:
        # Show preview INSTANTLY, no waiting for moviepy
        st.video(uploaded)
        st.success("Video uploaded! Now set options below 👇")
        caption = st.text_input("Caption to add", "Made by Minky 💕")
        speed = st.selectbox("Speed", [0.5, 1.0, 1.5, 2.0], index=1)
        start = st.number_input("Start time (sec)", 0, 100, 0)
        end = st.number_input("End time (sec, 0 = full video)", 0, 100, 0)
        if st.button("✨ Create My Video"):
            with st.spinner("Minky is editing... 30 sec..."):
                try:
                    tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
                    tfile.write(uploaded.getvalue())
                    tfile.close()
                    clip = VideoFileClip(tfile.name)
                    if end == 0 or end > clip.duration:
                        end = clip.duration
                    new_clip = clip.subclipped(start, end).with_speed_scaled(speed)
                    if caption:
                        txt = TextClip(text=caption, font_size=50, color='white', font="DejaVu-Sans-Bold").with_position(('center', 'bottom')).with_duration(new_clip.duration)
                        new_clip = CompositeVideoClip([new_clip, txt])
                    out_path = tempfile.mktemp(suffix=".mp4")
                    new_clip.write_videofile(out_path, codec="libx264", audio_codec="aac", logger=None)
                    st.success("Done! Download below 👇")
                    st.video(out_path)
                    with open(out_path, "rb") as f:
                        st.download_button("⬇️ Download Video", f, file_name="minky_video.mp4")
                except Exception as e:
                    st.error(f"Error: {e} - Try a shorter video or different format")
