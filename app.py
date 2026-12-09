import base64
import contextlib
import re
import sys
import textwrap
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="ResearchFlow AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent
ASSET_DIR = BASE_DIR / "assets"

STEPS = [
    ("01", "Search Agent", "Gathers recent web information", "search_agent.png"),
    ("02", "Reader Agent", "Scrapes and extracts deep content", "reader_agent.png"),
    ("03", "Writer Chain", "Drafts the complete research report", "writer_chain.png"),
    ("04", "Critic Chain", "Reviews and scores the report", "critic_chain.png"),
]

for key, default in {
    "result": None,
    "agent_step": -1,
    "error": None,
    "topic_input": "",
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


def image_as_data_uri(filename: str) -> str:
    path = ASSET_DIR / filename
    if not path.exists():
        return ""
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"



# ==================================================
# CUSTOM CSS - LIGHT MODE
# ==================================================

st.markdown(
    textwrap.dedent("""
    <style>

    /* GLOBAL */

    .stApp {
        background: #F7F5F1;
        color: #302D29;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    footer, #MainMenu {
        visibility: hidden;
    }

    .block-container {
        max-width: 1320px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    /* TYPOGRAPHY */

    h1, h2, h3, h4 {
        color: #302D29 !important;
    }

    .stApp p,
    .stApp label,
    .stApp li {
        color: #77716A;
    }

    /* HERO */

    .hero {
        text-align: center;
        padding: 1.7rem 0 2.2rem;
    }

    .hero-tag {
        color: #D97836;
        font-size: .72rem;
        font-weight: 800;
        letter-spacing: 4px;
        margin-bottom: 1rem;
    }

    .hero h1 {
        font-size: clamp(2.8rem, 6vw, 4.5rem);
        font-weight: 850;
        letter-spacing: -2.5px;
        line-height: 1.08;
        margin: 0;
        color: #302D29;
    }

    .hero h1 span {
        color: #E9873E;
    }

    .hero-description {
        max-width: 650px;
        margin: 1.1rem auto 0;
        font-size: 1rem;
        line-height: 1.8;
        color: #817970;
    }

    /* DIVIDER */

    .custom-divider {
        height: 1px;
        background: linear-gradient(
            90deg,
            transparent,
            #DED8CF,
            #E9873E,
            #DED8CF,
            transparent
        );
        margin: .4rem 0 2.1rem;
    }

    /* HEADINGS */

    .section-heading,
    .pipeline-title {
        color: #302D29;
        font-size: 1.3rem;
        font-weight: 800;
        margin-bottom: 1.2rem;
    }

    /* INPUT LABEL */

    [data-testid="stTextInput"] label {
        color: #B86632 !important;
        font-size: .76rem !important;
        font-weight: 800 !important;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    /* INPUT FIELD */

    [data-testid="stTextInput"] input {
        background: #FFFFFF !important;
        color: #302D29 !important;
        border: 1px solid #DED8CF !important;
        border-radius: 10px !important;
        min-height: 49px;
        font-size: .95rem;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: #E9873E !important;
        box-shadow: 0 0 0 1px #E9873E !important;
    }

    [data-testid="stTextInput"] input::placeholder {
        color: #AAA39A !important;
    }

    /* FORM */

    [data-testid="stForm"] {
        background: transparent;
        border: none;
        padding: 0;
    }

    /* RUN BUTTON */

    [data-testid="stFormSubmitButton"] button {
        min-height: 51px;
        border: none !important;
        border-radius: 10px !important;
        background: linear-gradient(
            100deg,
            #F5A45E,
            #E87932
        ) !important;
        color: #302016 !important;
        font-weight: 800 !important;
        font-size: .98rem !important;
        transition: all .2s ease;
    }

    [data-testid="stFormSubmitButton"] button p {
        color: #302016 !important;
        font-weight: 800 !important;
    }

    [data-testid="stFormSubmitButton"] button:hover {
        transform: translateY(-2px);
        box-shadow: 0 7px 20px rgba(220, 120, 55, .2);
    }

    /* SUGGESTIONS */

    .suggestion-label {
        color: #948B81;
        font-size: .7rem;
        font-weight: 800;
        letter-spacing: 2px;
        margin: 1.5rem 0 .7rem;
    }

    div.stButton > button {
        background: #FFFFFF !important;
        color: #62594F !important;
        border: 1px solid #E2DCD3 !important;
        border-radius: 9px !important;
        transition: all .2s ease;
    }

    div.stButton > button:hover {
        border-color: #E9873E !important;
        color: #C66B2E !important;
        background: #FFF5EC !important;
    }

    /* AGENT CARDS */

    .agent-card {
        display: flex;
        align-items: center;
        gap: 14px;
        background: #FFFFFF;
        border: 1px solid #E9E3DA;
        border-radius: 14px;
        padding: 12px 15px;
        margin-bottom: 12px;
        min-height: 112px;
        box-shadow: 0 3px 12px rgba(65, 48, 30, .035);
        transition: all .2s ease;
    }

    .agent-card.active {
        border: 1px solid #E9873E;
        background: #FFF8F1;
        box-shadow: 0 0 18px rgba(233, 135, 62, .10);
    }

    .agent-card.done {
        border: 1px solid #9BC9A9;
        background: #F3FAF4;
    }

    .agent-number {
        color: #D97836;
        font-size: .78rem;
        font-weight: 900;
        min-width: 22px;
    }

    .agent-art {
        width: 94px;
        height: 88px;
        object-fit: contain;
        flex-shrink: 0;
    }

    .agent-info {
        flex: 1;
        min-width: 0;
    }

    .agent-name {
        color: #302D29;
        font-size: .98rem;
        font-weight: 750;
        margin-bottom: 5px;
    }

    .agent-description {
        color: #898178;
        font-size: .76rem;
        line-height: 1.4;
    }

    .agent-status {
        color: #A39A90;
        font-size: .62rem;
        font-weight: 800;
        letter-spacing: .7px;
        white-space: nowrap;
    }

    .agent-card.active .agent-status {
        color: #D97836;
    }

    .agent-card.done .agent-status {
        color: #398653;
    }

    /* STATUS */

    .status-message {
        color: #D97836;
        font-size: .88rem;
        font-weight: 650;
        margin-top: 1rem;
    }

    /* RESULTS */

    .results-heading {
        color: #302D29;
        font-size: 1.5rem;
        font-weight: 800;
        margin: 2.4rem 0 1rem;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 18px;
        border-bottom: 1px solid #E3DDD4;
    }

    .stTabs [data-baseweb="tab"] {
        background: transparent;
    }

    .stTabs [data-baseweb="tab"] p {
        color: #82796F;
        font-weight: 650;
    }

    .stTabs [aria-selected="true"] p {
        color: #D97836 !important;
    }

    .stTabs [data-baseweb="tab-highlight"] {
        background-color: #E9873E !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF;
        border: 1px solid #E8E1D8;
        border-radius: 12px;
    }

    /* ALERTS */

    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* RESPONSIVE */

    @media(max-width: 768px) {

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .hero {
            padding: 1rem 0 1.5rem;
        }

        .agent-art {
            width: 76px;
            height: 76px;
        }

        .agent-card {
            gap: 9px;
            padding: 10px;
        }

        .agent-status {
            font-size: .55rem;
        }
    }

    </style>
    """),
    unsafe_allow_html=True
)


st.markdown(
    textwrap.dedent("""
    <div class="hero">
      <div class="hero-tag">MULTI-AGENT AI RESEARCH SYSTEM</div>
      <h1>Research<span>Flow AI</span></h1>
      <div class="hero-description">
        Four specialized AI agents collaborate — searching, scraping,
        writing, and critiquing to deliver a polished research report on any topic.
      </div>
    </div>
    <div class="custom-divider"></div>
    """),
    unsafe_allow_html=True,
)


def draw_steps(placeholder, current):
    cards = []
    for index, (number, name, description, image_name) in enumerate(STEPS):
        if index < current:
            css, status = "done", "✓ COMPLETED"
        elif index == current:
            css, status = "active", "● WORKING"
        else:
            css, status = "", "WAITING"

        image_uri = image_as_data_uri(image_name)
        image_html = (
            f'<img class="agent-art" src="{image_uri}" alt="{name} illustration">'
            if image_uri else '<div class="agent-art"></div>'
        )
        cards.append(f"""
        <div class="agent-card {css}">
          <div class="agent-number">{number}</div>
          {image_html}
          <div class="agent-info">
            <div class="agent-name">{name}</div>
            <div class="agent-description">{description}</div>
          </div>
          <div class="agent-status">{status}</div>
        </div>
        """)
    placeholder.markdown(textwrap.dedent("\n".join(cards)), unsafe_allow_html=True)


class StepTracker:

    def __init__(self, placeholder):

        self.placeholder = placeholder
        self.terminal = sys.__stdout__
        self.buffer = ""

    def write(self, value):

        self.buffer += value

        while "\n" in self.buffer:

            line, self.buffer = self.buffer.split("\n", 1)

            match = re.search(
                r"STEP\s+(\d)\s+-",
                line,
                re.IGNORECASE
            )

            if match:

                step = int(match.group(1))

                if 1 <= step <= 4:

                    st.session_state.agent_step = step - 1

                    draw_steps(
                        self.placeholder,
                        step - 1
                    )

        if self.terminal and hasattr(self.terminal, "write"):
            return self.terminal.write(value)

        return len(value)

    def flush(self):

        if self.terminal and hasattr(self.terminal, "flush"):
            self.terminal.flush()



left_column, right_column = st.columns([1.2, 1], gap="large")

with left_column:
    st.markdown('<div class="section-heading">Start your research</div>', unsafe_allow_html=True)
    with st.form("research_form"):
        topic = st.text_input(
            "Research topic",
            key="topic_input",
            placeholder="e.g. Quantum computing breakthroughs in 2026",
        )
        submitted = st.form_submit_button("⚡  Run Research Pipeline", use_container_width=True)

    st.markdown('<div class="suggestion-label">TRY THESE TOPICS</div>', unsafe_allow_html=True)
    suggestions = ["LLM agents 2026", "CRISPR gene editing", "Fusion energy progress"]
    suggestion_cols = st.columns(3)
    for col, suggestion in zip(suggestion_cols, suggestions):
        with col:
            st.button(
                suggestion,
                key=f"suggestion_{suggestion}",
                use_container_width=True,
                on_click=lambda value=suggestion: st.session_state.update({"topic_input": value}),
            )

with right_column:
    st.markdown('<div class="pipeline-title">Pipeline</div>', unsafe_allow_html=True)
    steps_box = st.empty()
    draw_steps(steps_box, st.session_state.agent_step)
    status_box = st.empty()

if submitted:
    st.session_state.result = None
    st.session_state.error = None
    st.session_state.agent_step = 0

    if not topic.strip():
        status_box.warning("Please enter a research topic.")
    else:
        draw_steps(steps_box, 0)
        status_box.markdown(
            '<div class="status-message">◉ Search Agent is working...</div>',
            unsafe_allow_html=True,
        )
        try:
            from pipeline import run_research_pipeline

            with st.spinner("Your research agents are collaborating..."):
                with contextlib.redirect_stdout(StepTracker(steps_box)):
                    result = run_research_pipeline(topic.strip())

            st.session_state.result = result
            st.session_state.agent_step = 4
            draw_steps(steps_box, 4)
            status_box.success("Research pipeline completed successfully!")
        except Exception as error:
            st.session_state.error = str(error)
            status_box.empty()
            st.error(f"Research pipeline failed: {error}")

if st.session_state.result:
    draw_steps(steps_box, 4)
    result = st.session_state.result
    st.markdown('<div class="results-heading">Research Results</div>', unsafe_allow_html=True)

    report_tab, critic_tab, search_tab, scraped_tab = st.tabs(
        ["📄 Final Report", "🧐 Critic Feedback", "🔎 Search Results", "📖 Scraped Content"]
    )

    tab_data = [
        (report_tab, "report"),
        (critic_tab, "feedback"),
        (search_tab, "search_results"),
        (scraped_tab, "scraped_content"),
    ]
    for tab, key in tab_data:
        with tab:
            with st.container(border=True):
                content = result.get(key, "No content available.")
                if hasattr(content, "content"):
                    content = content.content
                st.markdown(str(content))
