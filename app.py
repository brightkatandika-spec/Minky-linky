import streamlit as st
import tempfile, requests
import replicate

st.set_page_config(page_title="Minky Linky - Video Editor", layout="wide")
st.title("Minky Linky - Video Editor")
st.write("Make photos sing. Swap faces in videos. Other people stay the same.")

# --- API KEY ---
REPLICATE_KEY = st.secrets.get("REPLICATE_API_TOKEN", "")
if not REPLICATE_KEY:
    st.error("REPLICATE_API_TOKEN missing. Add it in Manage app > Settings > Secrets")
    st.stop()

rep = replicate.Client(api_token=REPLICATE_KEY)

tab1, tab2 = st.tabs(["1. Photo Sings", "2. Video Face Swap"])

# ================= TAB 1 : PHOTO SINGS =================
with tab1:
    st.header("Photo Sings")
    st.write("Upload a photo + audio. The photo will sing with lip sync + head movement.")
    st.info("TIP: Use short audio 10-15 sec for testing. Long songs take long + cost more.")

    photo = st.file_uploader("Upload photo - clear front face", type=["jpg", "png", "jpeg"], key="photo1")
    audio = st.file_uploader("Upload audio - mp3 / wav / m4a - song or speech", type=["mp3", "wav", "m4a"], key="audio1")

    if photo and audio:
        col1, col2 = st.columns(2)
        with col1:
            st.image(photo, width=250, caption="Your Photo")
        with col2:
            st.audio(audio)

        if st.button("Make Photo Sing", key="sing_btn"):
            with st.spinner("Making photo sing... 1-3 mins, please wait, do not close..."):
                try:
                    pf = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                    pf.write(photo.getvalue()); pf.close()
                    af = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
                    af.write(audio.getvalue()); af.close()

                    output = rep.run(
                        "cjwbw/sadtalker:a519cc0cfebaaeade068b23899165a11ec76aaa1d2b313d40d214f204ec957a3",
                        input={
                            "source_image": open(pf.name, "rb"),
                            "driven_audio": open(af.name, "rb"),
                            "use_enhancer": True
                        }
                    )

                    # Get URL from output
                    if hasattr(output, "url"):
                        url = str(output.url())
                    elif isinstance(output, list):
                        url = str(output[0])
                    elif isinstance(output, dict):
                        url = str(list(output.values())[0])
                    else:
                        url = str(output)

                    st.success("Done! Your photo is singing")
                    st.video(url)
                    data = requests.get(url).content
                    st.download_button("Download Singing Video", data, file_name="minky_sings.mp4", mime="video/mp4")

                except Exception as e:
                    st.error(f"Error: {e}")

# ================= TAB 2 : VIDEO FACE SWAP =================
with tab2:
    st.header("Video Face Swap")
    st.write("Upload video + new face photo. Describe who to replace. Others stay the same.")
    st.info("TIP: Keep video 5-10 sec for first test. Video swap is expensive per second.")

    video = st.file_uploader("Upload video - mp4 / mov / webm", type=["mp4", "mov", "webm"], key="vid2")
    new_face = st.file_uploader("Upload NEW face photo - the person you want IN the video", type=["jpg", "png", "jpeg"], key="newface2")
    describe = st.text_area(
        "Describe who to replace",
        "Replace the man on the left with the person in the photo. Keep the other people the same.",
        height=100
    )

    if video and new_face:
        st.video(video)
        st.image(new_face, width=200, caption="New Face")

        if st.button("Swap Face in Video", key="swap_btn"):
            with st.spinner("Swapping face in video... 2-4 mins, please wait, do not close..."):
                try:
                    vf = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
                    vf.write(video.getvalue()); vf.close()
                    nf = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                    nf.write(new_face.getvalue()); nf.close()

                    output = rep.run(
                        "prunaai/p-video-2-pro-replace",
                        input={
                            "video": open(vf.name, "rb"),
                            "images": [open(nf.name, "rb")],
                            "instruction_prompt": describe,
                            "resolution": "768p",
                            "save_audio": True
                        }
                    )

                    # Get URL from output
                    if hasattr(output, "url"):
                        url = str(output.url())
                    elif isinstance(output, list):
                        url = str(output[0])
                    elif isinstance(output, dict):
                        url = str(output.get("video") or list(output.values())[0])
                    else:
                        url = str(output)

                    st.success("Face swapped! Others stayed the same")
                    st.video(url)
                    data = requests.get(url).content
                    st.download_button("Download Swapped Video", data, file_name="minky_faceswap_video.mp4", mime="video/mp4")

                except Exception as e:
                    st.error(f"Error: {e}. Try shorter video 5-10 sec.")
