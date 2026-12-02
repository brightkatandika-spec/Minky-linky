import streamlit as st
st.set_page_config(page_title="Minky-Linky", page_icon="🎬", layout="centered")
st.title("🎬 Minky-Linky")
st.caption("Become the Action Hero - Face Swap + Lip Sync")

# --- FAKE DATABASE FOR NOW (Later we use real database) ---
if "banned_users" not in st.session_state:
    st.session_state.banned_users = []
if "suspended_users" not in st.session_state:
    st.session_state.suspended_users = []
if "reports" not in st.session_state:
    st.session_state.reports = []

# --- CHECK IF USER IS BANNED ---
# In real app, this checks their email/phone
user_id = st.text_input("Enter your Phone / Email to login:", placeholder="e.g. 0771234567")
if user_id in st.session_state.banned_users:
    st.error("🚫 You are BANNED from Minky-Linky for using celebrity faces. Contact admin.")
    st.stop()
if user_id in st.session_state.suspended_users:
    st.warning("⏸️ You are SUSPENDED for 7 days for breaking rules. You cannot generate videos.")
    st.stop()

# --- PRICING ---
st.markdown("### 💰 Plans")
st.markdown("**FREE:** Face Swap Only - 3 ads to generate + 3 ads to download")
st.markdown("**PRO $5/month:** 5 videos - Face Swap + Lip Sync - No ads")
st.markdown("**PRO MAX $10/month:** 15 videos - Face Swap + Lip Sync - No ads")
plan = st.radio("Choose Your Plan:", ["FREE - Face Swap Only", "PRO $5 - 5 Videos", "PRO MAX $10 - 15 Videos"])

st.markdown("### 📜 Rules")
st.markdown("✅ Allowed: Your own face, your own video, your own voice")
st.markdown("✅ Friend face ONLY with their permission")
st.markdown("❌ NOT Allowed: Presidents, celebrities, footballers, kids under 18")
st.markdown("❌ NOT Allowed: Jah Prayzah, Winky D, Madam Boss, Khama Billiat, Hulengende, Spragga, Haaland, Mnangagwa")
st.markdown("❌ NOT Allowed: Movies, Netflix, music videos")
st.markdown("If they have followers, you CANNOT use them.")

mode = st.radio("Choose Mode:", ["My Own Video", "Template"])
face = st.file_uploader("1. Upload FACE PHOTO (your selfie)", type=["jpg", "jpeg", "png"])
consent = st.checkbox("I confirm this is my face, or I have permission to use it")
video = None
if mode == "My Own Video":
    video = st.file_uploader("2. Upload YOUR OWN VIDEO (max 15 sec)", type=["mp4", "mov"])
else:
    template = st.selectbox("2. Pick a Template:", ["Footballer - Goal Celebration", "Dancer - Amapiano Dance", "Superhero - Action Scene", "Soldier - Action Movie", "Wrestler - Ring Entrance"])

st.markdown("### 🎤 3. Lip Sync")
if plan == "FREE - Face Swap Only":
    st.warning("Lip Sync is PRO ONLY.")
    lip_sync = False
    audio = None
else:
    lip_sync = st.checkbox("Enable Lip Sync")
    audio = None
    if lip_sync:
        audio = st.file_uploader("Upload AUDIO for Lip Sync (MP3)", type=["mp3", "wav", "m4a"])
        if audio:
            st.audio(audio, format="audio/mp3")

if face:
    st.image(face, caption="Your Face", width=200)

if st.button("GENERATE", type="primary"):
    if not face or not consent or (mode == "My Own Video" and not video):
        st.error("Please upload face, tick consent, and upload video.")
    elif lip_sync and not audio:
        st.error("Upload MP3 for Lip Sync.")
    else:
        st.success("Generating...")
        st.progress(80)
        if video:
            st.video(video)
        st.markdown("### Your Video is Ready")
        st.markdown("Watermark: Made with Minky-Linky AI")
        # --- REPORT BUTTON ---
        st.markdown("---")
        st.markdown("### 🚨 See a bad video?")
        report_reason = st.selectbox("Why report?", ["Celebrity face (Haaland, Winky D, etc)", "President / Politician", "Kid under 18", "Movie / Copyright", "Other"])
        if st.button("REPORT THIS VIDEO"):
            st.session_state.reports.append(f"User {user_id} reported: {report_reason}")
            st.success("Reported! Admin will check it. Thank you.")

# --- ADMIN PANEL - ONLY FOR YOU ---
st.markdown("---")
st.markdown("### 🔐 ADMIN PANEL - ONLY FOR OWNER")
admin_pass = st.text_input("Admin Password:", type="password")
if admin_pass == "minky123":
    st.success("Welcome Boss!")
    st.markdown(f"**Reports ({len(st.session_state.reports)}):**")
    for r in st.session_state.reports:
        st.write("- " + r)
    st.markdown("**Block / Suspend a User:**")
    bad_user = st.text_input("Enter Phone/Email of bad user to punish:")
    action = st.radio("Action:", ["SUSPEND 7 Days", "BLOCK FOREVER"])
    if st.button("APPLY PUNISHMENT"):
        if action == "SUSPEND 7 Days":
            st.session_state.suspended_users.append(bad_user)
            st.warning(f"User {bad_user} SUSPENDED for 7 days.")
        else:
            st.session_state.banned_users.append(bad_user)
            st.error(f"User {bad_user} BLOCKED FOREVER.")
    st.markdown(f"Banned: {st.session_state.banned_users}")
    st.markdown(f"Suspended: {st.session_state.suspended_users}")
    if st.button("Unban All"):
        st.session_state.banned_users = []
        st.session_state.suspended_users = []
        st.success("All users unbanned.")

st.caption("Minky-Linky | Made in Zimbabwe")
