import streamlit as st


def save_session(token: str, user: dict):
    st.session_state["token"] = token
    st.session_state["user"] = user
    st.session_state["is_authenticated"] = True


def clear_session():
    for key in ["token", "user", "is_authenticated"]:
        st.session_state.pop(key, None)


def is_authenticated() -> bool:
    return st.session_state.get("is_authenticated", False)


def get_user() -> dict:
    return st.session_state.get("user", {})
