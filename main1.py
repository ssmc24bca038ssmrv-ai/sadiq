import streamlit as st
import wikipedia
import time
# --- Page Setup ---
st.set_page_config(page_title="Wikipedia Chatbot", page_icon="📖")

st.title("Hey I'm m3SP chat bot")

# --- Sidebar ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)  # Knowledge icon
st.sidebar.header("Options")

# Language Selector
language = st.sidebar.selectbox(
    "Choose Language",
    options=["English", "Kannada", "Tamil", "Telugu", "Urdu", "Malayalam", "Hindi", "Spanish", "French", "German", "Arabic", "Japanese"],
    index=0
)

# Set Wikipedia language
lang_codes = {
    "English": "en",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te",
    "Urdu": "ur",
    "Malayalam": "ml",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Arabic": "ar",
    "Japanese": "ja"
}
wikipedia.set_lang(lang_codes[language])
# theme 
theme = st.sidebar.radio("Theme", options=["Light", "Dark"], index=0)
if theme == "Dark":
    st.markdown("""
        <style>
        body, .stApp {
            background-color: #1e1e1e;
            color: white;
        }
        </style>
    """, unsafe_allow_html=True)


# Clear Chat Button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.session_state.text_input=""

# --- Initialize Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Wikipedia Summary Fetch Function ---
def get_wikipedia_summary(query):
    try:
        results = wikipedia.search(query)
        if not results:
            return "Sorry, I couldn't find anything on that topic."
        summary = wikipedia.summary(results[0], sentences=8, auto_suggest=False, redirect=True)
        return summary
    except wikipedia.DisambiguationError as e:
        return f"Your query is ambiguous, did you mean: {', '.join(e.options[:5])}?"
    except wikipedia.PageError:
        return "Sorry, I couldn't find a page matching your query."
    except Exception as e:
        return "Oops, something went wrong."

# --- User Input ---
user_input = st.text_input("Ask me anything:",key="text_input")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    bot_response = get_wikipedia_summary(user_input)
    st.session_state.messages.append({"role": "bot", "content": bot_response})

# --- Display Chat History ---
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        #typing effect
        placeholder = st.empty()
        typed_text = ""
        for char in bot_response:
            typed_text += char
            placeholder.markdown(f"**Bot:** {typed_text}")
            time.sleep(0.01)