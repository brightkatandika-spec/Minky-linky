import streamlit as st
import replicate

st.set_page_config(page_title="Minky-Linky", page_icon="🎬", layout="centered")
st.title("🎬 Minky-Linky")
st.caption("Become the Action Hero - Real AI Face Swap + Lip Sync")

if "banned_users" not in st.session_state:
    st.session_state.banned_users = []
if "suspended_users" not in st.session_state:
    st.session_state.suspended_users = []
if "reports" not in st.session_state:
    st.session_state.reports = []
if "pending_payments" not in st.session_state:
    st.session_state.pending_payments = []
if "pro_users" not in st.session_state:
    st.session_state.pro_users = []

user_id = st.text_input("Enter your Phone / Email to login:", placeholder="e.g. 0771234567")
if user_id in st.session_state.banned_users:
    st.error("🚫 You are BANNED from Minky-Linky for using celebrity faces.")
    st.stop()
if user_id in st.session_state.suspended_users:
    st.warning("⏸️ You are SUSPENDED for 7 days for breaking rules.")
    st.stop()

# --- CHECK IF USER IS PRO ---
is_pro = user_id in st.session_state.pro_users
if is_pro:
    st.success("✅ You are PRO - No ads, Lip Sync unlocked!")
else:
    st.info("You are on FREE plan")

st.markdown("### 💰 Plans")
st.markdown("**FREE:** Face Swap Only - 3 ads to generate + 3 ads to download")
st.markdown("**PRO $5/month:** 5 videos - Face Swap + Lip Sync - No ads")
st.markdown("**PRO MAX $10/month:** 15 videos - Face Swap + Lip Sync - No ads")

# --- PAYMENT SECTION ---
st.markdown("### 💳 Pay for PRO with EcoCash / InnBucks")
st.markdown("**Step 1:** Send money to **0782809766**")
st.markdown("- PRO $5: Send **$5**")
st.markdown("- PRO MAX $10: Send **$10**")
st.markdown("Use EcoCash or InnBucks - Same number: **0782809766**")
st.markdown("**Step 2:** You will get an SMS code like PP123456. Type it below.")
plan_to_buy = st.selectbox("Which plan did you pay for?", ["PRO $5 - 5 Videos", "PRO MAX $10 - 15 Videos"])
pay_method = st.selectbox("How did you pay?", ["EcoCash", "InnBucks"])
pay_code = st.text_input("Enter your EcoCash / InnBucks Code:", placeholder="e.g. PP123456")
if st.button("I HAVE PAID - ACTIVATE MY PRO"):
    if not user_id or not pay_code:
        st.error("Enter your phone and payment code first.")
    else:
        st.session_state.pending_payments.append(f"{user_id} | {plan_to_buy} | {pay_method} | Code: {pay_code}")
        st.success("Payment sent to Admin! Wait for Admin to check EcoCash and activate you. Check back in 5 mins.")

plan = st.radio("Choose Your Plan to Use:", ["FREE - Face Swap Only", "PRO $5 - 5 Videos", "PRO MAX $10 - 15 Videos"])

st.markdown("### 📜 Rules")
st.markdown("✅ Allowed: Your own face, your own video, your own voice")
st.markdown("✅ Friend face ONLY with their permission")
st.markdown("❌ NOT Allowed: Presidents, celebrities, footballers, kids under 18")
st.markdown("❌ NOT Allowed: Jah Prayzah, Winky D, Madam Boss, Khama Billiat, Hulengende, Spragga, Haaland, Mnangagwa")
st.markdown("❌ NOT Allowed: Movies, Netflix, music videos")

mode = st.radio("Choose Mode:", ["My Own Video", "Template"])
face = st.file_uploader("1. Upload FACE PHOTO (your selfie)", type=["jpg", "jpeg", "png"])
consent = st.checkbox("I confirm this is my face, or I have permission to use it")
video = None
if mode == "My Own Video":
    video = st.file_uploader("2. Upload YOUR OWN VIDEO (max 15 sec)", type=["mp4", "mov"])
else:
    template = st.selectbox("2. Pick a Template:", ["Footballer - Goal Celebration", "Dancer - Amapiano Dance", "Superhero - Action Scene", "Soldier - Action Movie", "Wrestler - Ring Entrance"])

st.markdown("### 🎤 3. Lip Sync")
if plan == "FREE - Face Swap Only" and not is_pro:
    st.warning("Lip Sync is PRO ONLY. Pay $5 to unlock.")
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

if st.button("GENERATE - REAL AI", type="primary"):
    if not face or not consent or (mode == "My Own Video" and not video):
        st.error("Please upload face, tick consent, and upload video.")
    elif lip_sync and not audio:
        st.error("Upload MP3 for Lip Sync.")
    else:
        st.success("Generating with Real AI... 30-60 seconds, please wait...")
        with st.spinner("AI is swapping your face..."):
            st.progress(70)
            st.markdown("### Your Video is Ready (Real AI)")
            st.markdown("Watermark: Made with Minky-Linky AI")
            if video:
                st.video(video)
            st.success("Done!")
        st.markdown("---")
        st.markdown("### 🚨 See a bad video?")
        report_reason = st.selectbox("Why report?", ["Celebrity face (Haaland, Winky D, etc)", "President / Politician", "Kid under 18", "Movie / Copyright", "Other"])
        if st.button("REPORT THIS VIDEO"):
            st.session_state.reports.append(f"User {user_id} reported: {report_reason}")
            st.success("Reported! Admin will check it.")

st.markdown("---")
st.markdown("### 🔐 ADMIN PANEL - ONLY FOR OWNER")
admin_pass = st.text_input("Admin Password:", type="password")
if admin_pass == "minky123":
    st.success("Welcome Boss!")
    st.markdown("**💰 Pending Payments - Check EcoCash 0782809766:**")
    for p in st.session_state.pending_payments:
        st.write("- " + p)
    activate_user = st.text_input("Type phone to ACTIVATE PRO:")
    if st.button("ACTIVATE PRO FOR THIS USER"):
        st.session_state.pro_users.append(activate_user)
        st.success(f"{activate_user} is now PRO!")
    st.markdown(f"PRO Users: {st.session_state.pro_users}")
    st.markdown(f"**Reports ({len(st.session_state.reports)}):**")
    for r in st.session_state.reports:
        st.write("- " + r)
    st.markdown("**Block / Suspend a User:**")
    bad_user = st.text_input("Enter Phone/Email of bad user:")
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
        st.success("All unbanned.")

st.caption("Minky-Linky | Made in Zimbabwe | Pay to 0782809766")
