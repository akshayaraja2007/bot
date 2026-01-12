import streamlit as st
from llama_cpp import Llama
from memory.store import save_memory, get_memory
from news.tech_news import get_headlines

# ---------------- UI CONFIG ----------------
st.set_page_config(page_title="Jarvis", layout="centered")
st.title("Jarvis – Personal Tech AI")
st.caption("Offline • No API • Coding | Electronics | Embedded Systems")

# ---------------- MODEL LOAD ----------------
@st.cache_resource
def load_model():
    return Llama(
        model_path="models/tinyllama.gguf",
        n_ctx=1024,
        n_threads=4,
        verbose=False
    )

llm = load_model()

# ---------------- CHAT ----------------
prompt = st.text_input("Ask Jarvis:")

if prompt:
    past_context = "\n".join(get_memory())

    final_prompt = (
        "You are Jarvis, a precise technical assistant.\n"
        "User profile: engineering student focused on coding, electronics, and embedded systems.\n\n"
        "Relevant past context:\n"
        f"{past_context}\n\n"
        f"User question:\n{prompt}\n\n"
        "Provide a clear, accurate, and concise answer."
    )

    with st.spinner("Thinking..."):
        output = llm(
            final_prompt,
            max_tokens=256,
            stop=["User:", "###"]
        )

        answer = output["choices"][0]["text"].strip()
        st.write(answer)

        save_memory(f"Q: {prompt}\nA: {answer}")

# ---------------- TECH NEWS ----------------
st.divider()
st.subheader("Daily Tech Brief")

if st.button("What happened in tech today?"):
    headlines = get_headlines()

    news_prompt = (
        "Summarize the following headlines for an electronics and embedded systems student. "
        "Focus on what matters technically.\n\n"
        + "\n".join(f"- {h}" for h in headlines)
    )

    with st.spinner("Analyzing updates..."):
        output = llm(
            news_prompt,
            max_tokens=300
        )
        st.write(output["choices"][0]["text"].strip())
