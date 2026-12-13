"""Professional login and account creation screens."""

import streamlit as st

from auth_store import authenticate, create_account


def auth_styles():
    """Apply the shared blue and white visual style to authentication pages."""
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] { background: #f8fafc; }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stSidebar"] { display: none; }
        .block-container { max-width: 980px !important; padding-top: .75rem !important; padding-bottom: 1rem !important; }
        .auth-shell { display: grid; grid-template-columns: 1fr 1fr; min-height: 460px; background: white;
          border: 1px solid #e2e8f0; border-radius: 18px; overflow: hidden;
          box-shadow: 0 24px 60px rgba(15,23,42,.08); }
        .auth-panel { position: relative; display: flex; flex-direction: column; justify-content: space-between;
          min-height: 460px; padding: 32px; background: #eff6ff; border-right: 1px solid #dbeafe; }
        .auth-brand { display: flex; align-items: center; gap: 10px; color: #0f172a; font-weight: 800;
          font-size: 18px; }
        .auth-logo { width: 38px; height: 38px; display: grid; place-items: center; border-radius: 10px;
          background: #2563eb; color: white; font-size: 20px; }
        .auth-quote h2 { max-width: 420px; margin: 0 0 10px; color: #0f172a; font-size: 38px;
          line-height: 1.08; letter-spacing: -.04em; }
        .auth-quote p { max-width: 390px; margin: 0; color: #64748b; line-height: 1.7; }
        .auth-feature { display: flex; gap: 10px; margin-top: 10px; color: #475569; font-size: 13px; }
        .auth-feature span { color: #2563eb; font-weight: 900; }
        .st-key-auth-form { min-height: 460px; padding: 24px 38px !important; }
        .st-key-auth-form [data-testid="stVerticalBlock"] { gap: .35rem; }
        .st-key-auth-form h1 { margin: 0 0 6px; color: #0f172a; font-size: 32px; letter-spacing: -.03em; }
        .st-key-auth-form p { margin: 0 0 10px; color: #64748b; }
        .st-key-auth-form [data-testid="stForm"] { margin-top: 0; }
        .st-key-auth-form [data-testid="stTextInput"] { margin-bottom: 2px; }
        .stTextInput input { min-height: 48px; border-radius: 9px; border-color: #dbe3ee; }
        .stTextInput input:focus { border-color: #2563eb; box-shadow: 0 0 0 3px rgba(37,99,235,.12); }
        .stButton > button, .stFormSubmitButton > button { width: 100%; min-height: 48px; border-radius: 9px;
          border: 1px solid #2563eb; background: #2563eb; color: white; font-weight: 750; }
        .stButton > button:hover, .stFormSubmitButton > button:hover { background: #1d4ed8; border-color: #1d4ed8; color: white; }
        .st-key-auth-form .st-key-login-submit button,
        .st-key-auth-form .st-key-try-demo button { width: 100%; min-height: 44px; margin-top: 10px;
          border: 1px solid #bfdbfe; background: #eff6ff; color: #1d4ed8 !important; font-weight: 750; }
        .st-key-auth-form .st-key-login-submit button:hover,
        .st-key-auth-form .st-key-try-demo button:hover { border-color: #93c5fd; background: #dbeafe; color: #1e40af !important; }
        .auth-switch { margin-top: 18px; text-align: center; color: #64748b; font-size: 13px; }
        .auth-switch a { color: #2563eb; font-weight: 800; text-decoration: none; }
        .back-link { margin-bottom: 8px; color: #64748b; font-size: 13px; }
        .back-link a { color: #2563eb; text-decoration: none; font-weight: 750; }
        @media (max-width: 760px) {
          .block-container { padding: 1rem; }
          .auth-shell { grid-template-columns: 1fr; min-height: auto; }
          .auth-panel { min-height: 160px; padding: 20px; border-right: 0; border-bottom: 1px solid #dbeafe; }
          .auth-quote h2 { font-size: 30px; } .auth-feature { display: none; }
          .st-key-auth-form { min-height: auto; padding: 18px 20px 22px !important; }
          .st-key-auth-form h1 { font-size: 28px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def go_to_landing():
    """Move back to the default landing-page route."""
    st.query_params.clear()
    st.rerun()


def go_to_app(demo=False):
    """Open the existing interview app, optionally in demo mode."""
    st.query_params.clear()
    st.query_params["view"] = "interview"
    if demo:
        st.query_params["demo"] = "1"
    st.rerun()


def render_auth_page(mode):
    """Render login or sign-up with account storage and demo access."""
    st.set_page_config(page_title="AI Interviewer", page_icon=":speech_balloon:", layout="wide")
    auth_styles()

    signup = mode == "signup"
    left, right = st.columns([1, 1], gap="small")

    with left:
        st.markdown(
            """
            <div class="auth-panel">
              <div class="auth-brand"><div class="auth-logo">AI</div><span>AI Interviewer</span></div>
              <div class="auth-quote">
                <h2>Prepare with purpose.</h2>
                <p>Practice realistic interviews, receive clear feedback, and identify the skills and projects that move you forward.</p>
              </div>
              <div>
                <div class="auth-feature"><span>✓</span> Role-specific questions</div>
                <div class="auth-feature"><span>✓</span> Personalized scorecard</div>
                <div class="auth-feature"><span>✓</span> Video and text modes</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right:
        with st.container(key="auth-form"):
            st.markdown(
                '<div class="back-link"><a href="?">← Back to home</a></div>',
                unsafe_allow_html=True,
            )

            if signup:
                st.markdown("<h1>Create your account</h1><p>Start your interview preparation in less than a minute.</p>", unsafe_allow_html=True)
                with st.form("signup_form", clear_on_submit=False):
                    name = st.text_input("Full name", placeholder="Alex Morgan")
                    email = st.text_input("Email address", placeholder="you@example.com")
                    password = st.text_input("Password", type="password", placeholder="At least 8 characters")
                    confirm_password = st.text_input("Confirm password", type="password", placeholder="Re-enter password")
                    submitted = st.form_submit_button("Create account")

                if submitted:
                    if password != confirm_password:
                        st.error("Passwords do not match.")
                    else:
                        user, error = create_account(name, email, password)
                        if error:
                            st.error(error)
                        else:
                            st.session_state["authenticated_user"] = user
                            st.success("Account created successfully.")
                            go_to_app()

                st.markdown(
                    '<div class="auth-switch">Already have an account? <a href="?view=login" target="_top">Sign in</a></div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown("<h1>Welcome back</h1><p>Sign in to continue to your interview dashboard.</p>", unsafe_allow_html=True)
                with st.form("login_form", clear_on_submit=False):
                    email = st.text_input("Email address", placeholder="you@example.com")
                    password = st.text_input("Password", type="password", placeholder="Enter your password")
                    submitted = st.form_submit_button("Sign in", key="login-submit")

                if submitted:
                    user = authenticate(email, password)
                    if user:
                        st.session_state["authenticated_user"] = user
                        go_to_app()
                    else:
                        st.error("Email or password is incorrect.")

                st.markdown(
                    '<div class="auth-switch">New to AI Interviewer? <a href="?view=signup" target="_top">Create an account</a></div>',
                    unsafe_allow_html=True,
                )

            if st.button("Try Demo", key="try-demo"):
                go_to_app(demo=True)
