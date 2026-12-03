
import os
import streamlit as st
from ai_agent import ask_agent

st.set_page_config(
    page_title="AI Assistant | AgriScope",
    page_icon="🌱",
    layout="wide"
)

# AgriScope header
st.markdown("""
<div style="
    background: linear-gradient(120deg, #173F30, #347A4F);
    padding: 25px 30px;
    border-radius: 14px;
    margin-bottom: 25px;
">
    <p style="color: #BCE3A2; letter-spacing: 2px;">
        AGRISCOPE / AI ASSISTANT
    </p>
    <h1 style="color: white; margin: 0;">
        Ask AgriScope
    </h1>
    <p style="color: #D5E8D8;">
        Explore agricultural data using natural-language
        questions powered by Google Gemini.
    </p>
</div>
""", unsafe_allow_html=True)


# API configuration
st.sidebar.divider()
st.sidebar.header("AI Configuration")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except FileNotFoundError:
        api_key = None

if not api_key:
    api_key = st.sidebar.text_input(
        "Gemini API Key",
        type="password",
        help="Your API key is not saved to the database."
    )

if api_key:
    st.sidebar.success("API key configured")
else:
    st.sidebar.warning("A Gemini API key is required.")

st.sidebar.caption(
    "AI model: Google Gemini"
)

st.sidebar.divider()

st.sidebar.markdown("""
**Dataset Coverage**

- Brazil, China, India, USA
- Maize, Rice, Soya beans, Wheat
- Production, Yield, Area harvested
- 2018–2024
""")

st.sidebar.info(
    "The AI assistant uses read-only SQL queries. "
    "It cannot modify agricultural records."
)


# Initialize conversation
if "agriscope_messages" not in st.session_state:
    st.session_state.agriscope_messages = []


if st.sidebar.button(
    "Clear Conversation",
    use_container_width=True
):
    st.session_state.agriscope_messages = []
    st.rerun()


# Suggested questions from Phase 1
examples = [
    "Which country had the highest wheat yield in 2024?",
    "Compare maize production in the USA and Brazil from 2018-2024.",
    "Which country had the largest increase in rice yield from 2020 to 2024?",
    "Which crop had the highest production in India in 2024?",
    "Does the country with the highest production of soybeans also have the highest yield?"
]

selected_question = None

with st.expander(
    "Suggested Questions",
    expanded=not bool(st.session_state.agriscope_messages)
):

    st.write(
        "Try one of these agricultural questions "
        "or enter your own question below."
    )

    for i, question in enumerate(examples):

        if st.button(
            question,
            key=f"example_{i}",
            use_container_width=True,
            disabled=not api_key
        ):
            selected_question = question


# Display assistant results
def display_result(message):

    st.markdown(message["content"])

    if message.get("data") is not None:

        data = message["data"]

        if not data.empty:

            with st.expander(
                "View Database Results",
                expanded=True
            ):
                st.dataframe(
                    data,
                    hide_index=True,
                    use_container_width=True
                )

    if message.get("sql"):

        with st.expander("View Generated SQL"):
            st.code(
                message["sql"],
                language="sql"
            )

        st.caption(
            "Source: PostgreSQL agricultural database"
        )


# Display existing conversation
for message in st.session_state.agriscope_messages:

    with st.chat_message(message["role"]):

        display_result(message)


# Accept a natural-language question
typed_question = st.chat_input(
    "Ask a question about agricultural data...",
    key="agriscope_chat_input",
    disabled=not bool(api_key)
)
question = selected_question or typed_question


# Process user question
if question:

    user_message = {
        "role": "user",
        "content": question
    }

    st.session_state.agriscope_messages.append(
        user_message
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Analyzing your question and querying PostgreSQL..."
        ):

            try:

                result = ask_agent(
                    question,
                    api_key=api_key
                )

                assistant_message = {
                    "role": "assistant",
                    "content": result["answer"],
                    "sql": result["sql"],
                    "data": result["data"]
                }

            except Exception:

                assistant_message = {
                    "role": "assistant",
                    "content": (
                        "I couldn't complete this request. "
                        "Please verify your Gemini API key, "
                        "model availability, database connection, "
                        "and try again."
                    )
                }

        display_result(assistant_message)

        st.session_state.agriscope_messages.append(
            assistant_message
        )


st.divider()

st.caption(
    "AgriScope | Google Gemini | PostgreSQL | "
    "CSE 412 Database Management"
)
