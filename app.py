import streamlit as st
from groq import Groq

MODEL = "llama-3.3-70b-versatile"
SYSTEM_PROMPT = (
    "Your name is Gyan AI. You are a helpful AI assistant for students and parents. "
    "Help with studies, writing, coding and school work. "
    "Always reply in simple Hindi unless the user asks for another language."
)

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

st.title("Gyan AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

q = st.chat_input("अपना सवाल यहाँ लिखें")
if q:
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.markdown(q)
    try:
        r = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}]
            + st.session_state.messages,
        )
        answer = r.choices[0].message.content
    except Exception:
        answer = "अभी AI व्यस्त है, कृपया थोड़ी देर बाद कोशिश करें।"
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)
