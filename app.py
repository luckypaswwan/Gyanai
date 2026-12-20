import streamlit as st
from groq import Groq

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

q = st.chat_input("अपना सवाल यहाँ लिखें")

if q:
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.markdown(q)

    full = [{"role": "system", "content": SYSTEM_PROMPT}]
    full = full + st.session_state.messages

    answer = ""
    errors = ""

    for model in MODELS:
        try:
            r = client.chat.completions.create(model=model, messages=full)
            answer = r.choices[0].message.content
            break
        except Exception as e:
            errors = errors + model + " -> " + str(e) + "\n\n"

    if answer == "":
        answer = "AI जवाब नहीं दे पाया।\n\n" + errors

    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)

