import streamlit as st
import backend as middleware

st.set_page_config(page_title="ABAP Assistant", layout="centered")

# ---------- styling ----------
st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0d0d0d;
    color: white;
}

/* title */
.title {
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    margin-top: 20px;
}

/* response box */
.response {
    max-width: 750px;
    margin: auto;
    margin-top: 30px;
    font-size: 16px;
    line-height: 1.6;
}

/* input area */
.input-wrapper {
    position: fixed;
    bottom: 20px;
    left: 0;
    width: 100%;
}

/* center input row */
.input-inner {
    max-width: 750px;
    margin: auto;
    display: flex;
    gap: 10px;
}

/* input box */
input {
    flex: 1 !important;
    background-color: #1e3a8a !important;
    color: white !important;
    border-radius: 8px !important;
    padding: 10px !important;
}

/* button */
button {
    background-color: #22c55e !important;
    color: white !important;
    border-radius: 8px !important;
    height: 38px;
}
</style>
""", unsafe_allow_html=True)

# ---------- title ----------
st.markdown('<div class="title">🤖 SAP ABAP QnA Assistant</div>', unsafe_allow_html=True)

# ---------- session ----------
if "response" not in st.session_state:
    st.session_state.response = ""

# ---------- response (TOP) ----------
if st.session_state.response:
    st.markdown(f'<div class="response">{st.session_state.response}</div>', unsafe_allow_html=True)

# ---------- spacer (push content above input) ----------
st.markdown("<br><br><br><br><br><br><br><br>", unsafe_allow_html=True)

# ---------- input bottom ----------
st.markdown('<div class="input-wrapper">', unsafe_allow_html=True)
st.markdown('<div class="input-inner">', unsafe_allow_html=True)

col1, col2 = st.columns([6,1])

with col1:
    question = st.text_input("Ask", label_visibility="collapsed")

with col2:
    send = st.button("Send")

st.markdown('</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ---------- logic ----------
if send and question:
    st.session_state.response = middleware.ABAP_QnA(question)
    st.rerun()
