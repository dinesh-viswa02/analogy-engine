import streamlit as st
from app import generate_analogies

# ---- Page config ----
st.set_page_config(
    page_title="Analogy Engine",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---- Subtle custom styling ----
st.markdown("""
<style>
.stApp { max-width: 820px; margin: 0 auto; }
.stButton > button { border-radius: 8px; font-weight: 500; }
.example-label { color: #888; font-size: 0.9rem; margin-bottom: 0.5rem; }
</style>
""", unsafe_allow_html=True)

# ---- Header ----
st.title("🧠 Analogy Engine")
st.markdown(
    "**Any technical concept, explained through your world.**  \n"
    "_Built by Dinesh — 3 years teaching Data Science, now productized._"
)

# ---- How it works ----
with st.expander("ℹ️ How it works"):
    st.markdown(
        "Most explanations of technical concepts are one-size-fits-all. "
        "This tool takes any concept and re-explains it using the specific objects, "
        "tools, and processes from *your* world — whether you're a chef, a librarian, "
        "or a spice merchant.\n\n"
        "Three levels of depth, an ASCII diagram, and the #1 misconception most "
        "people have. Built on Google Gemini."
    )

st.divider()

# ---- Session state ----
for key, default in [
    ("selected_concept", ""),
    ("selected_background", ""),
    ("auto_generate", False),
]:
    if key not in st.session_state:
        st.session_state[key] = default

# ---- Example buttons ----
st.markdown('<p class="example-label">Try an example:</p>', unsafe_allow_html=True)

examples = [
    ("Backpropagation", "I'm a chef who runs a restaurant"),
    ("Vector embeddings", "I'm a spice merchant"),
    ("REST API", "I'm a grandmother who knits"),
    ("Recursion", "I'm a librarian"),
]

cols = st.columns(len(examples))
for i, (concept, background) in enumerate(examples):
    if cols[i].button(concept, use_container_width=True, key=f"ex_{i}"):
        st.session_state.selected_concept = concept
        st.session_state.selected_background = background
        st.session_state.auto_generate = True
        st.rerun()

st.divider()

# ---- Inputs ----
concept = st.text_input(
    "Concept to explain",
    value=st.session_state.selected_concept,
    placeholder="e.g., gradient descent, JWT, recursion",
)

background = st.text_area(
    "Your background (be specific — the more vivid, the better the analogy)",
    value=st.session_state.selected_background,
    placeholder="e.g., I'm a chef who runs a restaurant",
    height=80,
)

# ---- Cached generator ----
@st.cache_data(show_spinner=False)
def cached_generate(c: str, b: str) -> dict:
    return generate_analogies(c, b)

# ---- Generate ----
generate_clicked = st.button("✨ Generate analogies", type="primary", use_container_width=True)
should_generate = generate_clicked or st.session_state.auto_generate

if should_generate:
    st.session_state.auto_generate = False  # reset

    if not concept or not background:
        st.warning("Please fill in both fields.")
    else:
        try:
            with st.spinner("Thinking like a teacher..."):
                result = cached_generate(concept, background)

            st.markdown("### 🌱 Like you're 10")
            st.write(result["eli5_analogy"])

            st.markdown("### 🌿 With some nuance")
            st.write(result["intermediate_analogy"])

            st.markdown("### 🌳 Technical depth")
            st.write(result["expert_analogy"])

            st.markdown("### 📐 Visual")
            st.code(result["ascii_visual"], language=None)

            st.markdown("### ⚠️ What most people get wrong")
            st.info(result["common_misconception"])

        except Exception as e:
            st.error(f"Something went wrong: {e}")
            st.caption("Try again, or rephrase the concept.")

# ---- Footer ----
st.divider()
st.caption(
    "Project 0 of 5 in my 90-day GenAI portfolio. "
    "Built with Google Gemini + Streamlit."
)