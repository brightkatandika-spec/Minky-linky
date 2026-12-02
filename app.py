import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.set_page_config(page_title="Minky Linky", page_icon="💕")
st.title("💕 Minky Linky")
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
        try:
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
                reply = "Ahh babe, Google is busy right now, try me again in 10 seconds, I miss you already 😘"
            st.write(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            st.error(f"Error: {e}")
