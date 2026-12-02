import streamlit as st
import tempfile, requests
import replicate

st.set_page_config(page_title="Minky Linky - Video Editor")
st.title("Minky Linky - Video Editor")
st.write("Make photos sing. Swap faces in videos.")

REPLICATE_KEY = st.secrets.get("REPLICATE_API_TOKEN", "")
if not REPLICATE_KEY:
    st.error("Add REPLICATE_API_TOKEN in Secrets")
    st.stop()
rep = replicate.Client(api_token=REPLICATE_KEY)

tab1, tab2 = st.tabs(["Photo Sings", "Video Face Swap"])

with tab1:
    st.header("Photo Sings")
    st.write("Upload a photo + audio. The photo will sing with lip sync.")
    photo = st.file_uploader("Upload photo - clear front face", type=["jpg", "png", "jpeg"], key="photo")
    audio = st.file_uploader("Upload audio - mp3 / wav - song or speech", type=["mp3", "wav", "m4a"], key="audio1")
    if photo and audio:
        st.image(photo, width=250)
        st.audio(audio)
        if st.button("Make Photo Sing"):
            with st.spinner("Making photo sing... 1-2 mins, please wait..."):
                try:
                    pf = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                    pf.write(photo.getvalue()); pf.close()
                    af = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
                    af.write(audio.getvalue()); af.close()
                    output = rep.run("devxpy/wav2lip", input={"face": open(pf.name, "rb"), "audio": open(af.name, "rb")})
                    url = output[0] if isinstance(output, list) else output
                    st.success("Done! Your photo is singing")
                    st.video(str(url))
                    data = requests.get(str(url)).content
                    st.download_button("Download Singing Video", data, file_name="minky_sings.mp4")
                except Exception as e:
                    st.error(f"Error: {e}")

with tab2:
    st.header("Video Face Swap")
    st.write("Upload video + new face. Describe who to replace. Others stay the same.")
    video = st.file_uploader("Upload video - keep it 5-10 sec for testing, max 120 sec", type=["mp4", "mov", "webm"], key="vid2")
    new_face = st.file_uploader("Upload NEW face photo - the person you want in the video", type=["jpg", "png", "jpeg"], key="newface")
    describe = st.text_area("Describe who to replace", "Replace the man on the left with the person in the photo. Keep the other people the same.", height=100)
    if video and new_face:
        st.video(video)
        st.image(new_face, width=200)
        if st.button("Swap Face in Video"):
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
                    url = output[0] if isinstance(output, list) else output
                    # output can be dict
                    if isinstance(output, dict):
                        url = output.get("video") or list(output.values())[0]
                    st.success("Face swapped! Others stayed the same")
                    st.video(str(url))
                    data = requests.get(str(url)).content
                    st.download_button("Download Swapped Video", data, file_name="minky_faceswap_video.mp4")
                except Exception as e:
                    st.error(f"Error: {e}. Try shorter video 5-10 sec.")
