# The Streamlit screens for the AI Interviewer app.

from html import escape
import os
import time

import streamlit as st
import streamlit.components.v1 as components

from utils import clean_one_line, read_resume
from ai_helpers import make_questions, score_interview
from avatar import get_minutes_left, create_interviewer, get_conversation_text
from landing_page import render_landing_page
from auth_page import render_auth_page


st.set_page_config(page_title="AI Interviewer", layout="centered")

# Landing, authentication and demo routes share this Streamlit entry point.
view = st.query_params.get("view")
if view == "login":
    render_auth_page("login")
    st.stop()
if view == "signup":
    render_auth_page("signup")
    st.stop()
if view != "interview":
    st.set_page_config(page_title="AI Interviewer", layout="wide")
    st.markdown(
        """
        <style>
        [data-testid="stHeader"], [data-testid="stToolbarActions"], #stDeployButton {
          display: none !important;
        }
        .block-container { padding-top: .75rem !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    render_landing_page()
    st.stop()

demo_mode = st.query_params.get("demo") == "1"
if not demo_mode and "authenticated_user" not in st.session_state:
    st.query_params.clear()
    st.query_params["view"] = "login"
    st.rerun()

st.markdown(
    """
    <style>
    :root { color-scheme: light; }
    html, body, [class*="css"] { font-family: Inter, "Segoe UI", Arial, sans-serif; }
    [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #eff6ff; color: #111827; }
    [data-testid="stHeader"] { display: none !important; }
    [data-testid="stToolbarActions"] { display: none !important; }
    [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] { display: none !important; }
    .block-container { max-width: 700px !important; padding-top: .55rem !important; padding-bottom: 2rem !important; }
    h1, h2, h3 { color: #0f172a; letter-spacing: -.025em; }
    h1 { margin-top: 0 !important; }
    p, label, [data-testid="stCaptionContainer"] { color: #475569; }
    [data-testid="stForm"] { border: 0; padding: 0; background: transparent; }
    [data-testid="stForm"] [data-testid="stTextInput"] { margin-bottom: .25rem; }
    .st-key-chat-panel { padding: 0 1.15rem 1.2rem !important; border: 1px solid #dbe5f2 !important;
      border-radius: 18px !important; background: #fff !important; box-shadow: 0 16px 42px rgba(15,23,42,.07); }
    .st-key-chat-panel [data-testid="stVerticalBlock"] { gap: .55rem; }
    .chat-brand { display:flex; align-items:center; gap:10px; color:#0f172a; font-size:15px; font-weight:800; }
    .chat-brand-mark { width:32px; height:32px; display:grid; place-items:center; border-radius:9px;
      background:#2563eb; color:#fff; box-shadow:0 5px 13px rgba(37,99,235,.2); }
    .chat-brand-mark svg { width:19px; height:19px; }
    .chat-online { display:flex; align-items:center; gap:6px; margin:4px 0 0 42px; color:#64748b;
      font-size:9px; font-weight:800; letter-spacing:.075em; }
    .chat-online-dot { width:6px; height:6px; border-radius:50%; background:#22c55e; }
    [data-testid="stPopover"] button { min-height:34px !important; padding:0 10px !important; border:1px solid #dbe3ee !important;
      border-radius:999px !important; background:#fff !important; color:#334155 !important; font-size:11px !important; }
    .chat-intro { margin:0; color:#475569; font-size:13px; line-height:1.55; }
    .minutes-pill { width:fit-content; display:flex; align-items:center; gap:7px; padding:5px 9px;
      border:1px solid #e2e8f0; border-radius:999px; background:#f8fafc; color:#475569;
      font-size:10px; font-weight:700; }
    .minutes-pill strong { color:#0f172a; }
    [data-testid="stImage"] img { width:28px; height:28px; border:1px solid #dbeafe; border-radius:50%; object-fit:cover; }
    .candidate-avatar { position:relative; width:24px; height:24px; border:1px solid #dbe5f2;
      border-radius:50%; background:#f8fafc; }
    .candidate-avatar:before { content:""; position:absolute; left:8px; top:4px; width:6px; height:6px;
      border-radius:50%; background:#2563eb; }
    .candidate-avatar:after { content:""; position:absolute; left:5px; bottom:3px; width:12px; height:7px;
      border:1.5px solid #2563eb; border-bottom:0; border-radius:8px 8px 0 0; }
    .candidate-content { display:flex; justify-content:flex-end; }
    .conversation-label { margin:0 0 4px 9px; color:#1d4ed8; font-size:8px; font-weight:850; letter-spacing:.075em; }
    .conversation-bubble { padding:9px 11px; border-radius:12px; font-size:12px; line-height:1.5; }
    .assistant-bubble { border:1px solid #e5eaf2; border-top-left-radius:5px; background:#f1f5f9; color:#172033; }
    .candidate-bubble { border:1px solid #2563eb; border-bottom-right-radius:5px; background:#2563eb; color:#fff; }
    .typing-copy { display:inline-flex; align-items:center; gap:5px; color:#64748b; font-size:11px; }
    .typing-dots { display:inline-flex; gap:3px; }
    .typing-dots i { width:4px; height:4px; border-radius:50%; background:#2563eb; animation:typing-pulse 1s infinite ease-in-out; }
    .typing-dots i:nth-child(2) { animation-delay:.15s; } .typing-dots i:nth-child(3) { animation-delay:.3s; }
    @keyframes typing-pulse { 0%,60%,100% { opacity:.35; transform:translateY(0); } 30% { opacity:1; transform:translateY(-2px); } }
    @media (prefers-reduced-motion: reduce) { .typing-dots i { animation:none; opacity:1; } }
    [data-testid="stButton"] button, [data-testid="stFormSubmitButton"] button,
    [data-testid="stLinkButton"] a { min-height: 42px; border-radius: 9px; font-weight: 700;
      font-family: Inter, "Segoe UI", Arial, sans-serif; }
    [data-testid="stButton"] button[kind="primary"], [data-testid="stFormSubmitButton"] button[kind="primary"] {
      border-color: #2563eb; background: #2563eb; color: #fff; }
    [data-testid="stButton"] button[kind="secondary"], [data-testid="stFormSubmitButton"] button[kind="secondary"] {
      border-color: #dbe3ee; background: #fff; color: #334155; }
    hr { border-color:#e2e8f0; }
    @media (max-width: 760px) {
      .block-container { padding: .65rem .75rem 1rem !important; }
      .st-key-chat-panel { padding: 0 .85rem 1rem !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

BHARGAV_AVATAR = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "bhargav-avatar.svg",
)


def initialize_session():
    """Set the starting session values and check avatar minutes once."""
    if "step" not in st.session_state:
        st.session_state["step"] = "name"
        st.session_state["chat"] = []
        st.session_state["minutes_left"] = get_minutes_left()
        st.session_state["answers"] = ["", "", ""]


def show_minutes_line():
    """Display the avatar allowance or its unknown state."""
    minutes_left = st.session_state.get("minutes_left")
    if isinstance(minutes_left, int):
        minutes = f"<strong>{minutes_left}</strong>"
        if minutes_left < 2:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")
    else:
        minutes = "<strong>unknown</strong>"
    st.markdown(
        '<div class="minutes-pill"><span aria-hidden="true">◷</span>'
        f'Free avatar minutes left this month: {minutes}</div>',
        unsafe_allow_html=True,
    )


def show_chat():
    """Show all saved chat bubbles."""
    for index, message in enumerate(st.session_state["chat"]):
        if message["who"] == "assistant":
            show_assistant_message(
                message["text"],
                message.get("key", f"history-{index}"),
            )
        else:
            show_candidate_message(message["text"])


def show_assistant_message(text, message_key):
    """Show a styled Bhargav message with a one-time typing indicator."""
    completed = st.session_state.setdefault("assistant_messages_shown", [])
    with st.container():
        avatar_column, message_column = st.columns([0.6, 9.4])
        with avatar_column:
            st.image(BHARGAV_AVATAR, width=28, caption=None)
        with message_column:
            st.markdown('<div class="conversation-label">BHARGAV · AI INTERVIEWER</div>', unsafe_allow_html=True)
            message = st.empty()
            if message_key not in completed:
                message.markdown(
                    '<div class="conversation-bubble assistant-bubble">'
                    '<span class="typing-copy">Bhargav is typing'
                    '<span class="typing-dots"><i></i><i></i><i></i></span></span></div>',
                    unsafe_allow_html=True,
                )
                time.sleep(1.2)
                completed.append(message_key)
            safe_text = escape(text).replace("\n", "<br>")
            message.markdown(
                f'<div class="conversation-bubble assistant-bubble">{safe_text}</div>',
                unsafe_allow_html=True,
            )


def show_candidate_message(text):
    """Show a right-aligned candidate message with a profile icon."""
    safe_text = escape(text).replace("\n", "<br>")
    with st.container():
        message_column, avatar_column = st.columns([9.4, 0.6])
        with message_column:
            st.markdown(
                f'<div class="candidate-content"><div class="conversation-bubble candidate-bubble">'
                f'{safe_text}</div></div>',
                unsafe_allow_html=True,
            )
        with avatar_column:
            st.markdown('<div class="candidate-avatar" aria-label="Candidate"></div>', unsafe_allow_html=True)


def show_dashboard_topbar():
    """Show brand, interviewer status, and account options in the chat card."""
    brand, account = st.columns([4, 1.5])
    with brand:
        st.markdown(
            '<div class="chat-brand"><span class="chat-brand-mark">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<rect x="4" y="7" width="16" height="13" rx="4"/>'
            '<path d="M12 3v4M8 12h.01M16 12h.01M9 16h6"/>'
            '</svg></span>'
            '<span>AI Interviewer</span></div>'
            '<div class="chat-online"><span class="chat-online-dot"></span>'
            'BHARGAV IS ONLINE</div>',
            unsafe_allow_html=True,
        )
    with account:
        if demo_mode:
            account_label = "Guest demo"
        else:
            user = st.session_state.get("authenticated_user", {})
            account_label = user.get("name", "Your account")
        with st.popover("You", icon=":material/account_circle:"):
            st.caption("Account options")
            st.write(account_label)
            if st.session_state.get("step") != "name":
                if st.button("Start new interview", key="dashboard-start-over"):
                    user = st.session_state.get("authenticated_user")
                    st.session_state.clear()
                    if user:
                        st.session_state["authenticated_user"] = user
                    st.rerun()
            if st.button("Sign out", key="dashboard-sign-out"):
                st.session_state.clear()
                st.query_params.clear()
                st.rerun()


def show_name_screen():
    """Display the welcome and collect the user's name."""
    st.markdown(
        '<p class="chat-intro">Practise a real interview with an AI video interviewer. '
        'It takes about 5 minutes.</p>',
        unsafe_allow_html=True,
    )
    show_minutes_line()
    show_assistant_message("Hi! What's your name?", "name-greeting")

    with st.form("name_form", clear_on_submit=False):
        input_column, send_column = st.columns([5, 1])
        with input_column:
            name = st.text_input(
                "Your name",
                placeholder="Type your name and press Enter",
                label_visibility="collapsed",
            )
        with send_column:
            submitted = st.form_submit_button("Send", type="primary", use_container_width=True)
    if submitted:
        if not name.strip():
            st.error("Please type your name so I know what to call you.")
        else:
            st.session_state["name"] = clean_one_line(name, 40)
            st.session_state["chat"] = [
                {"who": "assistant", "text": "Hi! What's your name?", "key": "name-greeting"},
                {"who": "user", "text": st.session_state["name"]},
            ]
            st.session_state["step"] = "role"
            st.rerun()


def show_role_screen():
    """Collect the role and keep earlier chat visible."""
    st.markdown(
        '<p class="chat-intro">Practise a real interview with an AI video interviewer. '
        'It takes about 5 minutes.</p>',
        unsafe_allow_html=True,
    )
    show_minutes_line()
    show_chat()
    role_prompt = f"Nice to meet you, {st.session_state['name']}! Which role are you applying for?"
    show_assistant_message(role_prompt, "role-prompt")
    st.caption("For example: AI Engineer, Software Developer")

    with st.form("role_form", clear_on_submit=False):
        input_column, send_column = st.columns([5, 1])
        with input_column:
            role = st.text_input(
                "Your target role",
                placeholder="Type the role, for example AI Engineer",
                label_visibility="collapsed",
            )
        with send_column:
            submitted = st.form_submit_button("Send", type="primary", use_container_width=True)
    if submitted:
        if not role.strip():
            st.error("Please type the role you are applying for.")
        else:
            st.session_state["role"] = clean_one_line(role, 60)
            st.session_state["chat"].append({
                "who": "assistant",
                "text": role_prompt,
                "key": "role-prompt",
            })
            st.session_state["chat"].append({"who": "user", "text": st.session_state["role"]})
            st.session_state["step"] = "resume"
            st.rerun()


def show_resume_screen():
    """Upload a PDF and create the three questions."""
    st.markdown(
        '<p class="chat-intro">Practise a real interview with an AI video interviewer. '
        'It takes about 5 minutes.</p>',
        unsafe_allow_html=True,
    )
    show_minutes_line()
    show_chat()
    show_assistant_message("Great. Please upload your resume as a PDF.", "resume-prompt")

    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
    )
    continue_button = st.button("Continue", disabled=uploaded is None)
    if continue_button:
        try:
            with st.spinner("Reading your resume..."):
                resume_text = read_resume(uploaded)
            st.session_state["resume_text"] = resume_text
        except Exception as error:
            st.error(str(error))
            return

        try:
            with st.spinner("Writing your interview questions..."):
                questions = make_questions(
                    st.session_state["role"],
                    st.session_state["resume_text"],
                )
            st.session_state["questions"] = questions
            st.session_state["chat"].append({
                "who": "assistant",
                "text": "Great. Please upload your resume as a PDF.",
                "key": "resume-prompt",
            })
            st.session_state["chat"].append({
                "who": "assistant",
                "text": f"Your 3 questions are ready, {st.session_state['name']}.",
                "key": "questions-ready",
            })
            st.session_state["step"] = "choose"
            st.rerun()
        except Exception:
            st.error("The AI could not write your questions right now. Please wait a moment and click Try again.")
            if st.button("Try again"):
                retry_questions()
        return

    st.write("Your resume text is sent to an AI service to write your questions. This app does not store it anywhere.")


def retry_questions():
    """Retry only question writing after a Groq failure."""
    try:
        with st.spinner("Writing your interview questions..."):
            questions = make_questions(
                st.session_state["role"],
                st.session_state["resume_text"],
            )
        st.session_state["questions"] = questions
        st.session_state["chat"].append({
            "who": "assistant",
            "text": "Great. Please upload your resume as a PDF.",
            "key": "resume-prompt",
        })
        st.session_state["chat"].append({
            "who": "assistant",
            "text": f"Your 3 questions are ready, {st.session_state['name']}.",
            "key": "questions-ready",
        })
        st.session_state["step"] = "choose"
        st.rerun()
    except Exception as error:
        st.error(str(error))


def show_choose_screen():
    """Offer video or text interview modes."""
    st.markdown(
        '<p class="chat-intro">Practise a real interview with an AI video interviewer. '
        'It takes about 5 minutes.</p>',
        unsafe_allow_html=True,
    )
    show_minutes_line()
    show_chat()
    show_assistant_message("How would you like to take the interview?", "mode-prompt")
    video_column, text_column = st.columns(2)

    minutes_left = st.session_state.get("minutes_left")
    video_disabled = isinstance(minutes_left, int) and minutes_left < 2

    with video_column:
        if st.button("Start video interview", disabled=video_disabled):
            start_video_interview()
        st.caption("Uses up to 2 free avatar minutes. Allow your microphone when the browser asks.")
        if video_disabled:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")

    with text_column:
        if st.button("Use text mode"):
            st.session_state["mode"] = "text"
            st.session_state["step"] = "text"
            st.rerun()
        st.caption("Same 3 questions, but you type your answers.")


def start_video_interview():
    """Create a new avatar interviewer."""
    try:
        with st.spinner("Getting your video interviewer ready..."):
            agent_id = create_interviewer(
                st.session_state["name"],
                st.session_state["role"],
                st.session_state["questions"],
            )
        st.session_state["agent_id"] = agent_id
        st.session_state["mode"] = "video"
        st.session_state["step"] = "video"
        st.rerun()
    except Exception as error:
        st.error(str(error))


def show_video_screen():
    """Embed the Beyond Presence interviewer."""
    st.header(f"Your interview, {st.session_state['name']}")
    st.write(
        "Allow your microphone when your browser asks. The interviewer will greet you "
        "and ask 3 short questions, one at a time. Speak your answer, then wait for the "
        "next question. The interview lasts about 90 seconds and ends by itself after "
        "at most 2 minutes."
    )
    agent_id = st.session_state["agent_id"]
    frame = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    components.html(frame, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview"):
        st.session_state["step"] = "scoring"
        st.rerun()


def show_text_screen():
    """Collect typed answers to the three questions."""
    st.header(f"Text interview for {st.session_state['role']}")
    st.write("Answer each question in a few sentences.")
    answers = st.session_state.get("answers", ["", "", ""])

    for index, question in enumerate(st.session_state["questions"]):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answers[index] = st.text_area(
            f"Answer {index + 1}",
            value=answers[index],
            height=150,
            label_visibility="hidden",
            placeholder="Type your answer here",
            key=f"answer_{index}",
        )

    if st.button("Submit my answers"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state["answers"] = [answer.strip() for answer in answers]
        st.session_state["step"] = "scoring"
        st.rerun()


def show_scoring_screen():
    """Collect a transcript when needed and score the interview."""
    try:
        if st.session_state["mode"] == "video":
            with st.spinner("Collecting what was said in your interview..."):
                conversation_text = get_conversation_text(st.session_state["agent_id"])
            st.session_state["conversation_text"] = conversation_text
        else:
            conversation_parts = []
            for index, (question, answer) in enumerate(
                zip(st.session_state["questions"], st.session_state["answers"]),
                1,
            ):
                conversation_parts.append(f"Question {index}: {question}")
                conversation_parts.append(f"Answer {index}: {answer}")
            conversation_text = "\n".join(conversation_parts)
    except Exception as error:
        st.error(str(error))
        first, second = st.columns(2)
        with first:
            if st.button("Try again"):
                st.rerun()
        with second:
            if str(error).startswith("I didn't hear"):
                if st.button("Try the video interview again"):
                    st.session_state["step"] = "choose"
                    st.rerun()
            else:
                if st.button("Use text mode"):
                    st.session_state["mode"] = "text"
                    st.session_state["step"] = "text"
                    st.rerun()
        return

    try:
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state["role"],
                st.session_state["resume_text"],
                st.session_state["questions"],
                conversation_text,
            )
        st.session_state["result"] = result
        st.session_state["step"] = "scorecard"
        st.rerun()
    except Exception as error:
        st.error(str(error))
        if st.button("Try again"):
            st.rerun()


def show_scorecard_screen():
    """Display the final interview scorecard."""
    st.header("Your interview scorecard")
    st.write(f"{st.session_state['name']} · {st.session_state['role']}")

    result = st.session_state["result"]
    left, right = st.columns(2)
    with left:
        st.metric("Interview score", f"{result['interview_score']} / 100")
    with right:
        st.metric("Resume fit for this role", f"{result['resume_fit_percent']}%")

    st.subheader("How you did, question by question")
    for index, (question, answer) in enumerate(
        zip(st.session_state["questions"], result["answers"]),
        1,
    ):
        with st.expander(f"Q{index}: {question}  ·  {answer['score']}/10"):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for point in answer["missing"]:
                    st.write(f"- {point}")
            else:
                st.write("Nothing important was missing.")

    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write(f"- {skill}")

    st.subheader("One project to add to your resume")
    st.info(result["project_idea"])

    if st.button("Start a new interview"):
        st.session_state.clear()
        st.rerun()


def render_current_screen(step):
    """Render the existing interview screen for the current session step."""
    if step == "name":
        show_name_screen()
    elif step == "role":
        show_role_screen()
    elif step == "resume":
        show_resume_screen()
    elif step == "choose":
        show_choose_screen()
    elif step == "video":
        show_video_screen()
    elif step == "text":
        show_text_screen()
    elif step == "scoring":
        show_scoring_screen()
    elif step == "scorecard":
        show_scorecard_screen()


# Initialise only once per browser session.
initialize_session()
step = st.session_state["step"]
if step in {"name", "role", "resume", "choose", "text"}:
    with st.container(border=True, key="chat-panel"):
        show_dashboard_topbar()
        st.markdown("---")
        render_current_screen(step)
else:
    show_dashboard_topbar()
    st.markdown("---")
    render_current_screen(step)
