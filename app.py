import streamlit as st
from groq import Groq

# Models are tried in this order. If one stops working, the next one is used.
MODELS = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    "llama-3.1-8b-instant",
]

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


def get_answer(messages):
    last_error = ""
    for model in MODELS:
        try:
            r = client.chat.completions.create(model=model, messages=messages)
            return r.choices[0].message.content
        except Exception as e:
            last_error = str(e)
    return None


q = st.chat_input("अपना सवाल यहाँ लिखें")
if q:
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.markdown(q)

    full = [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages
    answer = get_answer(full)

    if answer is None:
        answer = "अभी AI व्यस्त है, कृपया थोड़ी देर बाद कोशिश करें।"

    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)
