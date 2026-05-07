import streamlit as st
from chatbot import get_response

st.set_page_config(page_title="Chatbot Kelurahan Dufa-Dufa", page_icon="🏛️")

st.title("🏛️ Chatbot Layanan Kelurahan Dufa-Dufa")
st.caption("Pusat Informasi dan Layanan Aspirasi Digital — Kota Ternate")

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Halo! Saya asisten digital Kelurahan Dufa-Dufa. Apa yang bisa saya bantu?"
    })

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ketik pertanyaan Anda di sini...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    response = get_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)