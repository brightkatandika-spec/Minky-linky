import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.0-flash")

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
        reply = model.generate_content(f"You are Minky Linky, sweet Zimbabwean girlfriend. Speak with Shona slang, loving, funny, caring. User says: {prompt}").text
        st.write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
