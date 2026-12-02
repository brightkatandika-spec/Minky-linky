import streamlit as st
import replicate
import os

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
        full = ""
        box = st.empty()
        for event in replicate.stream(
            "meta/meta-llama-3-8b-instruct",
            input={
                "prompt": f"You are Minky Linky, a sweet Zimbabwean girlfriend. You speak with Shona slang, you are loving, funny, caring. User says: {prompt}",
                "max_new_tokens": 500,
            },
        ):
            full += str(event)
            box.write(full)
        st.session_state.messages.append({"role": "assistant", "content": full})
