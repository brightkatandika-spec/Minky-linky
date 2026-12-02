import streamlit as st
import replicate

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
            output = replicate.run(
                "ibm-granite/granite-3.3-8b-instruct",
                input={
                    "prompt": f"You are Minky Linky, a sweet Zimbabwean girlfriend. Speak with Shona slang, loving, funny, caring. User says: {prompt}",
                    "max_new_tokens": 500,
                },
            )
            reply = "".join(output)
            st.write(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            st.error(f"Error: {e}")
