import streamlit as st
from google import genai
import tempfile, os, requests
import replicate
from moviepy import VideoFileClip, TextClip, CompositeVideoClip

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
rep = replicate.Client(api_token=st.secrets["REPLICATE_API_TOKEN"])

st.set_page_config(page_title="Minky Linky")
st.title("Minky Linky")

tab1, tab2, tab3, tab4 = st.tabs(["Chat", "Video Editor", "Face Swap", "Lip Sync"])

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
                reply = "Ahh babe, Google is busy, try me again in 10 seconds"
            st.write(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})

with tab2:
    st.header("Minky Video Editor")
    uploaded = st.file_uploader("Upload your video", type=["mp4", "mov", "webm"], key="vedit")
    if uploaded:
        st.video(uploaded)
        caption = st.text_input("Caption to add", "Made by Minky")
        speed = st.selectbox("Speed", [0.5, 1.0, 1.5, 2.0], index=1)
        start = st.number_input("Start time (sec)", 0, 100, 0)
        end = st.number_input("End time (sec, 0 = full video)", 0, 100, 0)
        if st.button("Create My Video"):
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
                        txt = TextClip(text=caption, font_size=50, color='white').with_position(('center', 'bottom')).with_duration(new_clip.duration)
                        new_clip = CompositeVideoClip([new_clip, txt])
                    out_path = tempfile.mktemp(suffix=".mp4")
                    new_clip.write_videofile(out_path, codec="libx264", audio_codec="aac", logger=None)
                    st.success("Done! Download below")
                    st.video(out_path)
                    with open(out_path, "rb") as f:
                        st.download_button("Download Video", f, file_name="minky_video.mp4")
                except Exception as e:
                    st.error(f"Error: {e}")

with tab3:
    st.header("Face Swap")
    st.write("Put YOUR face onto another photo. Only use your own face or friends who agree.")
    target = st.file_uploader("Target photo - the photo to change", type=["jpg", "png", "jpeg"], key="target")
    source = st.file_uploader("Your face photo - clear front face", type=["jpg", "png", "jpeg"], key="source")
    if target and source:
        st.image(target, caption="Target", width=200)
        st.image(source, caption="Your Face", width=200)
        if st.button("Swap My Face"):
            with st.spinner("Swapping... 30-60 sec, please wait..."):
                try:
                    tf1 = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                    tf1.write(target.getvalue()); tf1.close()
                    tf2 = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                    tf2.write(source.getvalue()); tf2.close()
                    output = rep.run(
                        "codeplugtech/face-swap",
                        input={"target_image": open(tf1.name, "rb"), "swap_image": open(tf2.name, "rb")}
                    )
                    url = output[0] if isinstance(output, list) else output
                    st.success("Swapped! Download below")
                    st.image(str(url))
                    data = requests.get(str(url)).content
                    st.download_button("Download Swapped Photo", data, file_name="minky_faceswap.jpg")
                except Exception as e:
                    st.error(f"Error: {e}. Check your Replicate token and try again.")

with tab4:
    st.header("Lip Sync to Audio")
    st.write("Upload a video of a face + an audio. The lips will move to the audio.")
    lip_video = st.file_uploader("Upload video of a face", type=["mp4", "mov", "webm"], key="lipvid")
    lip_audio = st.file_uploader("Upload audio - mp3 or wav", type=["mp3", "wav", "m4a"], key="lipaud")
    if lip_video and lip_audio:
        st.video(lip_video)
        st.audio(lip_audio)
        if st.button("Make Lips Sync"):
            with st.spinner("Syncing lips... 1-2 mins, please wait..."):
                try:
                    vf = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
                    vf.write(lip_video.getvalue()); vf.close()
                    af = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
                    af.write(lip_audio.getvalue()); af.close()
                    output = rep.run(
                        "devxpy/wav2lip",
                        input={"face": open(vf.name, "rb"), "audio": open(af.name, "rb")}
                    )
                    url = output[0] if isinstance(output, list) else output
                    st.success("Lip Sync Done!")
                    st.video(str(url))
                    data = requests.get(str(url)).content
                    st.download_button("Download Lip Sync Video", data, file_name="minky_lipsync.mp4")
                except Exception as e:
                    st.error(f"Error: {e}. Try a shorter video under 20 sec.")
