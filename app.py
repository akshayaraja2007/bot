import streamlit as st
from llama_cpp import Llama

st.set_page_config(page_title="Jarvis", layout="centered")
st.title("Jarvis – Personal Tech AI")
st.caption("Offline • No API • Coding | Electronics | Embedded")

@st.cache_resource
def load_model():
    return Llama(
        model_path="models/tinyllama.gguf",
        n_ctx=1024,
        n_threads=4
    )

llm = load_model()

prompt = st.text_input("Ask Jarvis:")

if prompt:
    with st.spinner("Thinking..."):
        output = llm(
            f"### System:\nYou are Jarvis, a precise technical assistant focused on coding, electronics, and embedded systems.\n"
            f"### User:\n{prompt}\n### Assistant:",
            max_tokens=256,
            stop=["###"]
        )
        st.write(output["choices"][0]["text"].strip())
