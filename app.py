import streamlit as st
from llama_cpp import Llama
from news.news_engine import get_today_news
import requests

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="NEWS PAPER",
    layout="wide"
)

# ================= THEME STATE =================
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

def set_theme(theme):
    st.session_state.theme = theme

# ================= THEMES =================
DARK_THEME = """
<style>
body { background-color: #0e1117; color: #ffffff; }
a { color: #4da3ff; }
.card {
    background-color: #161b22;
    padding: 18px;
    border-radius: 14px;
    margin-bottom: 20px;
}
button { border-radius: 10px !important; }
</style>
"""

LIGHT_THEME = """
<style>
body { background-color: #ffffff; color: #000000; }
a { color: #1a73e8; }
.card {
    background-color: #f3f4f6;
    padding: 18px;
    border-radius: 14px;
    margin-bottom: 20px;
}
</style>
"""

st.markdown(DARK_THEME if st.session_state.theme == "dark" else LIGHT_THEME,
            unsafe_allow_html=True)

# ================= HEADER =================
st.markdown("<h1 style='text-align:center'>🗞️ NEWS PAPER</h1>",
            unsafe_allow_html=True)
st.markdown("<p style='text-align:center'>Fast • True • Live • Clean</p>",
            unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.subheader("🎨 Theme")
st.sidebar.button("🌙 Dark Mode", on_click=set_theme, args=("dark",))
st.sidebar.button("☀️ Light Mode", on_click=set_theme, args=("light",))

st.sidebar.markdown("---")

category = st.sidebar.selectbox(
    "🗂 Category",
    ["Top News", "Technology", "Business", "Science", "Electronics"]
)

search = st.sidebar.text_input("🔍 Search Headlines")

st.sidebar.markdown("---")
st.sidebar.subheader("📖 Dictionary")
word = st.sidebar.text_input("Enter a word")

@st.cache_data
def get_meaning(word):
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    r = requests.get(url, timeout=5)
    if r.status_code != 200:
        return None
    return r.json()[0]["meanings"][0]["definitions"][0]["definition"]

if word:
    meaning = get_meaning(word)
    if meaning:
        st.sidebar.success(meaning)
    else:
        st.sidebar.warning("Meaning not found")

# ================= MODEL (LOAD ONCE) =================
@st.cache_resource
def load_model():
    return Llama(
        model_path="models/tinyllama.gguf",
        n_ctx=512,
        n_threads=4,
        verbose=False
    )

llm = load_model()

# ================= READ ALOUD =================
def speak(text):
    js = f"""
    <script>
    const msg = new SpeechSynthesisUtterance({text!r});
    msg.lang = 'en-US';
    msg.rate = 0.9;
    msg.pitch = 1.1;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(msg);
    </script>
    """
    st.components.v1.html(js)

# ================= LOAD NEWS =================
@st.cache_data(ttl=300)
def load_news(cat):
    return get_today_news(cat, limit=15)

news_items = load_news(category)

if search:
    news_items = [n for n in news_items if search.lower() in n["title"].lower()]

# ================= DISPLAY =================
if not news_items:
    st.warning("No news found.")
else:
    for i, item in enumerate(news_items, start=1):
        st.markdown(
            f"""
            <div class="card">
                <h3>{item['title']}</h3>
                <a href="{item['link']}" target="_blank">Read full article</a>
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("🔊 Read Aloud", key=f"read_{i}"):
                speak(item["title"])

        with col2:
            if st.button("🧠 Summarize", key=f"sum_{i}"):
                prompt = f"Summarize this headline clearly:\n{item['title']}"
                out = llm(prompt, max_tokens=80)
                st.info(out["choices"][0]["text"].strip())
