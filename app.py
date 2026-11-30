import streamlit as st
import tempfile, os

st.set_page_config(page_title="Minky-Linky", page_icon="🎬", layout="centered")

st.title("🎬 Minky-Linky")
st.caption("Become the Action Hero - Face Swap Your Own Videos")

# FREE LIMIT
st.info("✨ FREE PLAN: 3 free swaps per day. No subscription needed. Watch an ad for more.")

# SAFETY RULES
with st.expander("📜 Rules - Read Before You Swap"):
st.write("""
✅ Allowed: Your own face, your own video, friend's face WITH their consent
❌ NOT Allowed: Presidents, celebrities, footballers, actors, kids under 18
❌ NOT Allowed: Movies, Netflix, music videos, TV shows
Only upload videos you own or have permission to use. Max 15 sec.
All videos get watermark: Made with Minky-Linky AI
""")

# MODE
mode = st.radio("Choose Mode:", ["🎬 My Own Video", "🦸 Template"])

face = st.file_uploader("1. Upload FACE PHOTO (your selfie)", type=["jpg","jpeg","png"])
consent = st.checkbox("I confirm this is my face, or I have permission from this person to use it")

if mode == "🎬 My Own Video":
video = st.file_uploader("2. Upload YOUR OWN VIDEO (max 15 sec)", type=["mp4","mov"])
st.caption("Only your own video. No movies or music videos.")
else:
template = st.selectbox("2. Pick a Template:", ["⚽ Footballer - Goal Celebration", "💃 Dancer - Amapiano Dance", "🦸 Superhero - Action Scene", "🪖 Soldier - Action Movie", "🤼 Wrestler - Ring Entrance"])
video = None
st.success(f"Template selected: {template} - This is our own AI movie, no copyright.")

if face:
st.image(face, caption="Your Face", width=200)

if st.button("✨ GENERATE SWAP", type="primary"):
if not face:
st.error("Please upload your face photo first.")
elif not consent:
st.error("Please tick the consent box first.")
elif mode == "🎬 My Own Video" and not video:
st.error("Please upload your own video first.")
else:
st.success("✅ Check passed! Your video is being swapped...")
st.progress(80)
if video:
st.video(video)
st.markdown("### 🎉 Your Swap is Ready (Demo Preview)")
st.write("In the full version, your face will be swapped onto the video here with AI.")
st.write("Watermark: Made with Minky-Linky AI")
st.button("⬇️ Download Video - Watch Ad First (Free Users)")
st.caption("PRO users: No ads, no watermark, HD download.")

# ADS FOR FREE USERS
st.markdown("---")
st.markdown("📢 **AD - Small Banner Ad (Free Users)**")
st.caption("Your ad will show here. PRO users see no ads.")
st.markdown("---")
st.caption("Minky-Linky | Made in Zimbabwe | Free to use")