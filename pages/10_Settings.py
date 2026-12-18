"""
pages/8_Settings.py
----------------------
Lets the user configure the text LLM provider and its API key, while keeping
Gemini Vision configuration separate for Image Chat.
All keys are kept only in Streamlit session state (never written to disk).
"""

import streamlit as st

from config import (
    APP_NAME,
    AVAILABLE_MODELS,
    DEFAULT_MODEL,
    AVAILABLE_PROVIDERS,
    DEFAULT_PROVIDER,
    PROVIDER_MODELS,
    get_selected_provider,
    is_provider_configured,
    is_configured,
)
from utils.session_utils import init_session_state
from utils.ui_utils import load_css, render_page_header, sidebar_branding


st.set_page_config(
    page_title=f"Settings • {APP_NAME}",
    page_icon="⚙️",
    layout="wide"
)

init_session_state()
load_css()
sidebar_branding()


render_page_header(
    "Settings",
    "Configure your AI provider and Gemini Vision preferences.",
    "⚙️"
)


st.markdown(
    """
    ### 🤖 Text AI Provider

    Choose which AI provider should power Resume Chat, ATS Analysis, HR
    Interview, Technical Interview, and PDF Chat. API keys are stored only in
    this browser session — they are never saved to disk.
    """
)


with st.form("settings_form"):

    provider_choice = st.selectbox(
        "Text AI Provider",
        options=AVAILABLE_PROVIDERS,
        index=(
            AVAILABLE_PROVIDERS.index(get_selected_provider())
            if get_selected_provider() in AVAILABLE_PROVIDERS
            else AVAILABLE_PROVIDERS.index(DEFAULT_PROVIDER)
        ),
        help="The selected provider will be used by the existing text-based AI features.",
    )

    st.caption(f"Model used: **{PROVIDER_MODELS[provider_choice] if provider_choice != 'Groq' else st.session_state.get('groq_model', DEFAULT_MODEL)}**")

    api_key_input = st.text_input(
        "Groq API Key",
        value=st.session_state.get("groq_api_key", ""),
        type="password",
        placeholder="gsk_...",
    )

    cohere_api_key = st.text_input(
        "Cohere API Key",
        value=st.session_state.get("cohere_api_key", ""),
        type="password",
        placeholder="Enter Cohere API key",
    )

    openrouter_api_key = st.text_input(
        "OpenRouter API Key",
        value=st.session_state.get("openrouter_api_key", ""),
        type="password",
        placeholder="sk-or-v1-...",
    )

    huggingface_api_key = st.text_input(
        "Hugging Face Token",
        value=st.session_state.get("huggingface_api_key", ""),
        type="password",
        placeholder="hf_...",
    )

    gemini_api_key = st.text_input(
        "Gemini Vision API Key",
        value=st.session_state.get("gemini_api_key", ""),
        type="password",
        placeholder="AIza...",
    )

    model_choice = st.selectbox(
        "Groq Model",
        options=AVAILABLE_MODELS,
        index=(
            AVAILABLE_MODELS.index(
                st.session_state.get("groq_model", DEFAULT_MODEL)
            )
            if st.session_state.get("groq_model", DEFAULT_MODEL) in AVAILABLE_MODELS
            else 0
        ),
        help="Llama models provide fast responses for resume analysis and interviews when Groq is selected.",
    )

    submitted = st.form_submit_button(
        "💾 Save Settings",
        type="primary"
    )

    if submitted:
        st.session_state["llm_provider"] = provider_choice
        st.session_state["groq_api_key"] = api_key_input.strip()
        st.session_state["cohere_api_key"] = cohere_api_key.strip()
        st.session_state["openrouter_api_key"] = openrouter_api_key.strip()
        st.session_state["huggingface_api_key"] = huggingface_api_key.strip()
        st.session_state["gemini_api_key"] = gemini_api_key.strip()
        st.session_state["groq_model"] = model_choice

        st.cache_resource.clear()

        if is_provider_configured(provider_choice):
            st.success(f"✅ Settings saved! {provider_choice} is ready to use.")
        else:
            st.warning(
                f"⚠️ {provider_choice} API key is missing. Add it above before using the text AI features."
            )


st.divider()

st.subheader("Current Status")

col1, col2, col3 = st.columns(3)

with col1:
    selected = get_selected_provider()
    st.metric(
        "Active Text Provider",
        selected,
    )
    st.caption(
        "Configured ✅" if is_provider_configured(selected) else "API key missing ❌"
    )

with col2:
    st.metric(
        "Active Model",
        PROVIDER_MODELS[selected] if selected != "Groq" else st.session_state.get("groq_model", DEFAULT_MODEL)
    )

with col3:
    st.metric(
        "Gemini Vision",
        "Configured ✅"
        if st.session_state.get("gemini_api_key")
        else "Missing ❌"
    )


st.divider()

st.subheader("Provider Status")
status_cols = st.columns(4)
for col, provider in zip(status_cols, AVAILABLE_PROVIDERS):
    with col:
        st.metric(
            provider,
            "Ready ✅" if is_provider_configured(provider) else "Missing ❌"
        )


st.divider()

st.subheader("About")

st.markdown(
    f"""
    **{APP_NAME}** is an AI-powered career toolkit built with Streamlit.

    It helps you:

    - Extract and chat with your resume content
    - Get ATS score and improvement suggestions
    - Practice HR interview questions
    - Practice technical interviews
    - Chat with PDF documents

    Supported text AI providers: Groq, Cohere, OpenRouter, and Hugging Face.
    Gemini Vision remains available separately for Image Chat.

    All data (resume text, chat history, and runtime API keys) lives only in
    your current browser session and is cleared when you close or refresh the app.
    """
)
