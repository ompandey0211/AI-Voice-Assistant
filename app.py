import streamlit as st
import streamlit.components.v1 as components

from auth_store import AuthStore
from chatbot import get_ai_response
from config import (
    APP_TAGLINE,
    APP_TITLE,
    COMPANY_NAME,
    IMAGE_GENERATION_ENABLED,
    list_supported_providers,
    normalize_provider,
    validate_environment,
)
from conversation_store import ConversationStore
from demo_avatar import DemoAvatarController
from document_chat import build_document_context_prompt, extract_text_from_bytes, get_document_summary
from image_generator import edit_image, generate_image
from voice_input import listen
from voice_output import speak

st.set_page_config(page_title=APP_TITLE, page_icon="✨", layout="wide")

auth_store = AuthStore()
store = ConversationStore()
demo_avatar = DemoAvatarController()


def initialise_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "voice_enabled" not in st.session_state:
        st.session_state.voice_enabled = True
    if "provider" not in st.session_state:
        st.session_state.provider = "groq"
    if "uploaded_documents" not in st.session_state:
        st.session_state.uploaded_documents = []
    if "uploaded_image" not in st.session_state:
        st.session_state.uploaded_image = None
    if "username" not in st.session_state:
        st.session_state.username = "guest"
    if "chat_initialized" not in st.session_state:
        st.session_state.chat_initialized = False
    if "is_logged_in" not in st.session_state:
        st.session_state.is_logged_in = False
    if "is_admin" not in st.session_state:
        st.session_state.is_admin = False


def load_user_history() -> None:
    username = st.session_state.username.strip() or "guest"
    st.session_state.messages = store.load_messages(username)
    st.session_state.chat_initialized = True


def persist_user_history() -> None:
    username = st.session_state.username.strip() or "guest"
    store.save_messages(username, st.session_state.messages)


def login_user(username: str, password: str) -> bool:
    result = auth_store.validate_user(username, password)
    if result is None:
        return False
    st.session_state.username = result["username"]
    st.session_state.is_logged_in = True
    st.session_state.is_admin = result.get("is_admin", False)
    return True


def register_user(username: str, password: str, is_admin: bool = False) -> bool:
    if auth_store.register_user(username, password, is_admin=is_admin):
        st.session_state.username = username
        st.session_state.is_logged_in = True
        st.session_state.is_admin = is_admin
        return True
    return False


def looks_like_image_request(prompt: str) -> bool:
    phrases = (
        "generate an image",
        "create an image",
        "make an image",
        "edit image",
        "edit this image",
        "modify image",
        "modify this image",
        "remove the background",
        "change the background",
        "enhance this image",
        "draw ",
        "illustrate ",
        "design a ",
        "generate a visual",
    )
    return any(phrase in prompt.lower() for phrase in phrases)


def add_message(role: str, content: str, message_type: str = "text") -> None:
    st.session_state.messages.append({"role": role, "content": content, "type": message_type})


def render_history() -> None:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            if message.get("type") == "image":
                st.image(message["content"], caption=f"Generated with {COMPANY_NAME}")
            else:
                st.markdown(message["content"])


def render_avatar_demo() -> None:
    state = demo_avatar.load_state()
    mouth_class = "mouth-open" if state.get("mouth_open") else "mouth-closed"
    avatar_html = f"""
    <div class="ai-demo-shell">
        <div class="ai-planet"></div>
        <div class="ai-avatar {mouth_class}">
            <div class="ai-head">
                <div class="ai-face">
                    <span class="eye left"></span>
                    <span class="eye right"></span>
                    <span class="smile"></span>
                    <span class="mouth {mouth_class}"></span>
                </div>
            </div>
        </div>
        <div class="ai-orbit orbit-one"></div>
        <div class="ai-orbit orbit-two"></div>
    </div>
    <style>
        .ai-demo-shell {{
            position: relative;
            width: 100%;
            min-height: 330px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: radial-gradient(circle at 50% 25%, rgba(56,189,248,0.22), rgba(15,23,42,0.4) 35%, rgba(2,6,23,0.94) 72%);
            border-radius: 26px;
            border: 1px solid rgba(148,163,184,0.22);
            box-shadow: 0 30px 60px rgba(14,165,233,0.12);
            overflow: hidden;
            margin-top: 6px;
            margin-bottom: 16px;
        }}
        .ai-planet {{
            position: absolute;
            width: 230px;
            height: 230px;
            border-radius: 50%;
            background: radial-gradient(circle at 30% 30%, rgba(191,219,254,0.85), rgba(56,189,248,0.35) 28%, rgba(15,23,42,0.1) 65%, rgba(2,6,23,0.9));
            box-shadow: inset -20px -20px 60px rgba(17,24,39,0.8), 0 12px 40px rgba(56,189,248,0.2);
            animation: floaty 4.5s ease-in-out infinite;
        }}
        .ai-avatar {{
            position: relative;
            z-index: 2;
            width: 170px;
            height: 170px;
            border-radius: 50%;
            background: linear-gradient(135deg, #dbeafe, #93c5fd 20%, #60a5fa 35%, #1d4ed8 72%, #0f172a 100%);
            transform: rotateX(12deg) rotateY(-12deg);
            box-shadow: inset -18px -12px 30px rgba(15,23,42,0.5), 0 16px 30px rgba(59,130,246,0.38);
            display: flex;
            align-items: center;
            justify-content: center;
            animation: hover 5s ease-in-out infinite;
        }}
        .ai-head {{
            position: relative;
            width: 120px;
            height: 120px;
            border-radius: 52% 48% 50% 50%;
            background: linear-gradient(160deg, rgba(255,255,255,0.48), rgba(255,255,255,0.08));
            border: 2px solid rgba(255,255,255,0.22);
            backdrop-filter: blur(4px);
            box-shadow: inset 0 10px 18px rgba(255,255,255,0.18);
        }}
        .ai-face {{
            position: absolute;
            inset: 0;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .eye {{
            position: absolute;
            top: 46px;
            width: 12px;
            height: 18px;
            border-radius: 8px;
            background: rgba(15, 23, 42, 0.9);
            box-shadow: 0 0 8px rgba(255,255,255,0.4);
        }}
        .eye.left {{ left: 30px; }}
        .eye.right {{ right: 30px; }}
        .smile {{
            position: absolute;
            bottom: 24px;
            width: 42px;
            height: 20px;
            border-bottom: 5px solid rgba(15,23,42,0.8);
            border-radius: 0 0 24px 24px;
        }}
        .mouth {{
            position: absolute;
            bottom: 18px;
            width: 28px;
            height: 12px;
            border-radius: 12px;
            background: rgba(15,23,42,0.75);
            transition: all 0.18s ease;
            transform: scaleY(1);
        }}
        .mouth-open {{
            transform: scaleY(1.5);
            height: 18px;
            animation: talk 0.25s ease-in-out infinite alternate;
        }}
        .mouth-closed {{
            height: 4px;
            border-radius: 999px;
        }}
        .ai-orbit {{
            position: absolute;
            border: 1px solid rgba(125,211,252,0.38);
            border-radius: 50%;
            animation: spin 18s linear infinite;
        }}
        .orbit-one {{
            width: 270px;
            height: 270px;
        }}
        .orbit-two {{
            width: 330px;
            height: 330px;
            border-style: dashed;
            animation-direction: reverse;
            animation-duration: 24s;
        }}
        @keyframes hover {{
            0%, 100% {{ transform: translateY(0px) rotateX(12deg) rotateY(-12deg); }}
            50% {{ transform: translateY(-10px) rotateX(8deg) rotateY(12deg); }}
        }}
        @keyframes floaty {{
            0%, 100% {{ transform: translateY(0px) scale(1); }}
            50% {{ transform: translateY(-12px) scale(1.03); }}
        }}
        @keyframes spin {{
            0% {{ transform: rotate(0deg); }}
            100% {{ transform: rotate(360deg); }}
        }}
        @keyframes talk {{
            0% {{ transform: scaleY(1); }}
            100% {{ transform: scaleY(1.7); }}
        }}
    </style>
    """
    components.html(avatar_html, height=360, scrolling=False)


def show_quick_action(prompt: str) -> None:
    process_prompt(prompt)


def is_quota_error(error: Exception) -> bool:
    message = str(error).lower()
    return "insufficient_quota" in message or "credit_balance_exhausted" in message or "429" in message


def process_prompt(raw_prompt: str) -> None:
    prompt = raw_prompt.strip()
    if not prompt:
        return

    doc_context = ""
    if st.session_state.uploaded_documents:
        for doc in st.session_state.uploaded_documents:
            doc_context += f"\n\n---\n{build_document_context_prompt(doc['name'], doc['text'])}"

    greeting = prompt.lower().strip(" !?.")
    is_greeting = greeting in {"hello", "hi", "hey", "hey there", "good morning", "good afternoon", "good evening"}

    add_message("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            if is_greeting:
                reply = "Hello! I'm PINKAI, how can I help you today?"
                st.markdown(reply)
                add_message("assistant", reply)
            else:
                provider = normalize_provider(st.session_state.get("provider", "groq"))
                if looks_like_image_request(prompt):
                    if not IMAGE_GENERATION_ENABLED:
                        raise RuntimeError("Image generation is disabled. Add OPENAI_API_KEY and enable image generation in the environment.")
                    with st.spinner("Creating your visual…"):
                        if st.session_state.uploaded_image:
                            image = edit_image(
                                st.session_state.uploaded_image["bytes"],
                                prompt,
                                st.session_state.uploaded_image["name"],
                            )
                        else:
                            image = generate_image(prompt)
                    st.image(image, caption=f"Generated with {COMPANY_NAME}")
                    add_message("assistant", image, "image")
                    reply = "Your image is ready."
                else:
                    context_messages = list(st.session_state.messages)
                    if doc_context:
                        context_messages.insert(-1, {
                            "role": "user",
                            "content": f"Document context:\n{doc_context}\n\nUser question: {prompt}",
                        })
                    with st.spinner("Thinking…"):
                        try:
                            reply = get_ai_response(context_messages, provider=provider)
                        except Exception as error:
                            fallback_provider = next(
                                (
                                    candidate
                                    for candidate in ("groq", "gemini")
                                    if candidate != provider and status.get(f"{candidate}_configured")
                                ),
                                None,
                            )
                            if provider == "openai" and is_quota_error(error) and fallback_provider:
                                st.warning(
                                    f"OpenAI has no remaining credits. Retrying this request with {fallback_provider.title()}."
                                )
                                reply = get_ai_response(context_messages, provider=fallback_provider)
                            else:
                                raise
                    st.markdown(reply)
                    add_message("assistant", reply)
        except Exception as error:
            if is_quota_error(error):
                reply = (
                    "This AI provider has no remaining credits. Add credits to the provider account, "
                    "or select Groq/Gemini in the sidebar and configure its API key."
                )
            else:
                reply = f"I couldn't complete that request: {error}"
            st.error(reply)
            add_message("assistant", reply)
    persist_user_history()
    if st.session_state.voice_enabled or is_greeting:
        speak(reply)


initialise_state()
status = validate_environment()

st.markdown(
    """
    <style>
        .stApp { background: linear-gradient(135deg, #0d1b2a 0%, #111827 38%, #0b1120 100%); }
        .block-container { max-width: 1200px; padding-top: 1.75rem; }
        h1 { letter-spacing: -0.05em; }
        [data-testid="stSidebar"] { background: rgba(15, 23, 42, 0.96); }
        div[data-testid="stChatMessage"] { border-radius: 16px; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("✨ PINKAI")
    st.caption(APP_TAGLINE)
    st.caption(f"Workspace: {status['company_name']}")
    st.divider()

    if not st.session_state.is_logged_in:
        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login_col, register_col = st.columns(2)
            with login_col:
                submitted_login = st.form_submit_button("Login")
            with register_col:
                submitted_register = st.form_submit_button("Register")

        if submitted_login:
            if login_user(username, password):
                st.success("Logged in successfully.")
                st.rerun()
            else:
                st.error("Invalid username or password.")

        if submitted_register:
            if register_user(username, password, is_admin=False):
                st.success("Registration successful. You are now logged in.")
                st.rerun()
            else:
                st.error("User already exists or username/password is invalid.")

    if st.session_state.is_logged_in:
        st.caption(f"Signed in as: {st.session_state.username}")
        if st.session_state.is_admin:
            st.caption("Admin access")
        if st.button("Logout", use_container_width=True):
            st.session_state.is_logged_in = False
            st.session_state.is_admin = False
            st.session_state.username = "guest"
            st.session_state.messages = []
            st.rerun()

        st.divider()

        st.session_state.username = st.text_input("Employee / user", value=st.session_state.username, help="This keeps conversations tied to a specific user profile.")
        if st.button("Load saved history", use_container_width=True):
            load_user_history()
            st.rerun()
        if st.button("Clear this user history", use_container_width=True):
            store.clear_messages(st.session_state.username)
            st.session_state.messages = []
            st.rerun()

        st.divider()

    st.session_state.provider = st.selectbox(
        "AI provider",
        options=list_supported_providers(),
        index=list_supported_providers().index(status["preferred_provider"]),
        help="Switch between Groq, OpenAI, and Gemini-powered responses.",
    )

    st.session_state.voice_enabled = st.toggle("Read answers aloud", value=st.session_state.voice_enabled)

    if not status["groq_configured"] and st.session_state.provider == "groq":
        st.warning("Groq key missing. Add GROQ_API_KEY to your .env file.")
    if not status["openai_configured"] and st.session_state.provider == "openai":
        st.warning("OpenAI key missing. Add OPENAI_API_KEY to use OpenAI mode.")
    if not status["gemini_configured"] and st.session_state.provider == "gemini":
        st.warning("Gemini key missing. Add GEMINI_API_KEY to use Gemini mode.")
    if not status["openai_configured"] and IMAGE_GENERATION_ENABLED:
        st.warning("Image generation will stay disabled until OPENAI_API_KEY is configured.")

    uploaded_files = st.file_uploader(
        "Upload a document for Q&A",
        type=["txt", "md", "csv", "json", "yaml", "yml", "pdf", "docx"],
        accept_multiple_files=True,
    )
    if uploaded_files:
        st.session_state.uploaded_documents = []
        for uploaded in uploaded_files:
            file_bytes = uploaded.read()
            extracted = extract_text_from_bytes(file_bytes, uploaded.name.rsplit('.', 1)[-1])
            st.session_state.uploaded_documents.append({
                "name": uploaded.name,
                "text": extracted,
                "summary": get_document_summary(uploaded.name, extracted),
            })

        for doc in st.session_state.uploaded_documents:
            st.caption(doc["summary"])

    uploaded_image = st.file_uploader(
        "Upload an image to edit",
        type=["png", "jpg", "jpeg", "webp"],
        help="After uploading, ask PINKAI to edit the image, for example: 'remove the background and add a blue studio backdrop'.",
    )
    if uploaded_image:
        st.session_state.uploaded_image = {
            "name": uploaded_image.name,
            "bytes": uploaded_image.getvalue(),
        }
        st.image(st.session_state.uploaded_image["bytes"], caption="Image ready for editing", use_container_width=True)

    st.subheader("Quick actions")
    action_prompts = [
        "Draft a professional internal update for the team.",
        "Summarize this project status and recommend next steps.",
        "Write a customer support response for a delayed order.",
        "Create a plan for our Q4 business goals and KPIs.",
        "Explain this technical issue to a non-technical manager.",
        "Create a code review summary and improvement checklist.",
        "Using the uploaded documents, summarize the key points and action items.",
    ]
    for action in action_prompts:
        st.button(action, key=f"quick_{action[:20]}", use_container_width=True, on_click=show_quick_action, args=(action,))

    st.divider()

    if st.button("🎙️ Speak a prompt", use_container_width=True):
        with st.spinner("Listening…"):
            try:
                spoken_prompt = listen()
            except Exception as error:
                spoken_prompt = ""
                st.error(f"Microphone unavailable: {error}")
        if spoken_prompt:
            process_prompt(spoken_prompt)
        else:
            st.info("I didn't catch that. Try again or type your prompt.")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.title("PINKAI for business.")
st.caption("Ask about operations, support, marketing, planning, strategy, coding, or internal knowledge — by keyboard or voice.")

render_avatar_demo()

with st.container():
    demo_state = demo_avatar.load_state()
    current_demo_text = demo_avatar.current_message()
    st.markdown(
        f"""
        <div style='padding: 0.8rem 1rem; border-radius: 16px; background: rgba(30,41,59,0.7); border: 1px solid rgba(148,163,184,0.18); margin-bottom: 0.8rem;'>
            <strong>AI Demo:</strong> {current_demo_text}
        </div>
        """,
        unsafe_allow_html=True,
    )
    demo_col1, demo_col2 = st.columns(2)
    with demo_col1:
        if st.button("Next demo step", use_container_width=True):
            demo_avatar.next_step()
            st.rerun()
    with demo_col2:
        if st.button("Animate voice", use_container_width=True):
            demo_avatar.set_speaking(True)
            if st.session_state.get("voice_enabled"):
                speak(current_demo_text)
            st.rerun()

    if demo_state.get("speaking"):
        st.caption("Assistant demo mode is active: talking animation enabled.")

if not st.session_state.is_logged_in:
    st.warning("Please log in or register to use the company assistant.")
else:
    if not st.session_state.messages:
        st.info("Try asking for a meeting summary, customer response, internal update, project roadmap, code review, or technical explanation.")

    if not st.session_state.chat_initialized:
        load_user_history()

    render_history()

    if prompt := st.chat_input("Message PINKAI…"):
        process_prompt(prompt)
