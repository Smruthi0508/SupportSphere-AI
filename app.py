import html
import uuid

import streamlit as st
from langgraph.types import Command

from src.workflow.graph import build_support_graph


# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="SupportSphere AI",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# RETRO MODERN DESIGN SYSTEM
# =========================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

    :root {
        --cream: #F6F0E5;
        --paper: #FFFDF8;
        --paper-deep: #F0E6D7;
        --brown: #39291F;
        --brown-soft: #5D493A;
        --muted: #88796A;
        --orange: #B95F38;
        --orange-dark: #914626;
        --orange-pale: #F4E2D5;
        --mustard: #D2A642;
        --green: #61734C;
        --green-pale: #E4EAD9;
        --red: #984D36;
        --red-pale: #F3DFD8;
        --border: #E7DCCB;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: var(--cream);
        color: var(--brown);
    }

    .block-container {
        max-width: 1480px;
        padding-top: 1.8rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4 {
        color: var(--brown) !important;
        font-family: 'DM Sans', sans-serif !important;
        letter-spacing: -0.5px;
    }

    
/* Main application text */
[data-testid="stAppViewContainer"] {
    color: #39291F !important;
}

[data-testid="stAppViewContainer"] .stMarkdown,
[data-testid="stAppViewContainer"] .stMarkdown p,
[data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"],
[data-testid="stAppViewContainer"] label,
[data-testid="stAppViewContainer"] [data-testid="stWidgetLabel"] p,
[data-testid="stAppViewContainer"] .stCaption {
    color: #39291F !important;
}

/* Input fields */
[data-testid="stAppViewContainer"] textarea,
[data-testid="stAppViewContainer"] input {
    color: #39291F !important;
    background-color: #FFFDF8 !important;
}

/* Placeholder text */
[data-testid="stAppViewContainer"] textarea::placeholder,
[data-testid="stAppViewContainer"] input::placeholder {
    color: #88796A !important;
    opacity: 1;
}

/* Preserve sidebar colors */
[data-testid="stSidebar"] * {
    color: #F6F0E5;
}


    [data-testid="stSidebar"] {
        background: var(--brown);
        border-right: 1px solid #5B4638;
    }

    [data-testid="stSidebar"] * {
        color: #F6F0E5;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #F6F0E5;
    }

    [data-testid="stSidebar"] hr {
        border-color: #665346;
        margin: 1.2rem 0;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        background: transparent;
        border-radius: 5px;
        padding: 8px 10px;
        margin: 2px 0;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: #4A392D;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label p {
        font-size: 13px;
        font-weight: 600;
    }

    .brand-symbol {
        color: var(--mustard);
        font-size: 34px;
        line-height: 1;
        margin-bottom: 8px;
    }

    .brand-name {
        color: #FFF5E8;
        font-family: 'Playfair Display', serif;
        font-size: 27px;
        font-weight: 800;
        line-height: 1.1;
    }

    .sidebar-caption {
        color: #C7B5A2;
        font-size: 9px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-top: 8px;
    }

    .sidebar-platform {
        background: #4A392D;
        border: 1px solid #665346;
        border-radius: 5px;
        padding: 14px;
        margin-top: 8px;
    }

    .sidebar-platform-line {
        color: #F6F0E5;
        font-size: 11px;
        margin: 7px 0;
    }

    .hero {
        background: linear-gradient(115deg, #E9DDCA 0%, #F0E6D7 62%, #E6D4BC 100%);
        border: 1px solid #DDCDB8;
        border-radius: 7px;
        padding: 30px 32px;
        margin-bottom: 22px;
        min-height: 230px;
    }

    .hero-eyebrow, .section-kicker {
        color: #A85C37;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 2.2px;
        text-transform: uppercase;
    }

    .hero-title {
        color: var(--brown);
        font-family: 'Playfair Display', serif;
        font-size: clamp(32px, 3.4vw, 47px);
        font-weight: 800;
        line-height: 1.12;
        margin: 12px 0;
    }

    .hero-description {
        color: #776655;
        font-size: 13px;
        line-height: 1.75;
        max-width: 620px;
    }

    .hero-art {
        background: rgba(255, 253, 248, 0.62);
        border: 1px solid rgba(185, 95, 56, 0.22);
        border-radius: 7px;
        min-height: 165px;
        padding: 18px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    .hero-art-title {
        color: var(--brown);
        font-family: 'Playfair Display', serif;
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 12px;
    }

    .hero-node {
        background: #FFFDF8;
        border: 1px solid var(--border);
        border-left: 3px solid var(--orange);
        border-radius: 4px;
        padding: 8px 10px;
        color: var(--brown);
        font-size: 11px;
        font-weight: 700;
        margin: 4px 0;
    }

    .hero-node span {
        color: var(--muted);
        font-size: 10px;
        font-weight: 500;
        margin-left: 5px;
    }

    .panel {
        background: var(--paper);
        border: 1px solid var(--border);
        border-radius: 6px;
        padding: 20px;
        margin-bottom: 14px;
    }

    .metric-card {
        background: var(--paper);
        border: 1px solid var(--border);
        border-top: 3px solid var(--mustard);
        border-radius: 4px;
        padding: 14px 15px;
        min-height: 92px;
    }

    .metric-label {
        color: var(--muted);
        font-size: 9px;
        font-weight: 800;
        letter-spacing: 1.1px;
        text-transform: uppercase;
    }

    .metric-value {
        color: var(--brown);
        font-family: 'Playfair Display', serif;
        font-size: 21px;
        font-weight: 700;
        margin-top: 8px;
        overflow-wrap: anywhere;
    }

    .workflow-card {
        background: var(--paper);
        border: 1px solid var(--border);
        border-radius: 5px;
        min-height: 112px;
        padding: 13px 8px;
        text-align: center;
        position: relative;
    }

    .workflow-card.complete {
        border-top: 3px solid var(--green);
    }

    .workflow-card.current {
        border-top: 3px solid var(--orange);
        background: #FFF9F2;
    }

    .workflow-card.waiting {
        border-top: 3px solid #D8CBB9;
    }

    .workflow-number {
        color: var(--muted);
        font-size: 9px;
        font-weight: 800;
        letter-spacing: 1px;
    }

    .workflow-icon {
        font-size: 21px;
        margin: 5px 0;
    }

    .workflow-name {
        color: var(--brown);
        font-size: 11px;
        font-weight: 800;
    }

    .workflow-state {
        color: var(--muted);
        font-size: 9px;
        margin-top: 4px;
    }

    .status {
        display: inline-block;
        border-radius: 3px;
        padding: 6px 10px;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1px;
    }

    .approved { background: var(--green-pale); color: #52653D; }
    .pending { background: #F5E9CA; color: #8A6725; }
    .rejected { background: var(--red-pale); color: var(--red); }
    .neutral { background: #EAE2D7; color: var(--brown-soft); }

    .stButton > button, .stFormSubmitButton > button {
        background: var(--orange);
        color: white;
        border: 1px solid var(--orange);
        border-radius: 4px;
        font-weight: 700;
        min-height: 42px;
        transition: 0.18s ease;
    }

    .stButton > button:hover, .stFormSubmitButton > button:hover {
        background: var(--orange-dark);
        border-color: var(--orange-dark);
        color: white;
    }

    .stTextArea textarea {
        background: var(--paper);
        color: var(--brown);
        border: 1px solid var(--border);
        border-radius: 4px;
    }

    [data-testid="stExpander"] {
        background: var(--paper);
        border: 1px solid var(--border);
        border-radius: 5px;
    }

    [data-baseweb="tab-list"] { gap: 10px; }
    [data-baseweb="tab"] { background: transparent; }
    [data-baseweb="tab-highlight"] { background: var(--orange); }

    [data-testid="stAlert"] { border-radius: 4px; }

    .footer {
        border-top: 1px solid var(--border);
        margin-top: 42px;
        padding-top: 18px;
        text-align: center;
        color: var(--muted);
        font-size: 10px;
    }

    .footer-brand {
        color: var(--brown);
        font-family: 'Playfair Display', serif;
        font-size: 19px;
    }

    @media (max-width: 900px) {
        .hero { padding: 24px 20px; }
        .hero-title { font-size: 32px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SESSION STATE / GRAPH
# =========================================================
if "graph" not in st.session_state:
    st.session_state.graph = build_support_graph()

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "pending" not in st.session_state:
    st.session_state.pending = False

if "result" not in st.session_state:
    st.session_state.result = None

if "customer_query" not in st.session_state:
    st.session_state.customer_query = ""

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# =========================================================
# HELPERS
# =========================================================
def current_status():
    result = st.session_state.result or {}
    return result.get("status", "READY")


def check_pending_interrupt(config):
    try:
        snapshot = st.session_state.graph.get_state(config)

        return any(
            bool(getattr(task, "interrupts", ()))
            for task in snapshot.tasks
        )

    except Exception as error:
        print(f"Could not inspect workflow state: {error}")
        return False


def workflow_steps():
    result = st.session_state.result or {}
    has_result = bool(result)
    has_context = bool(result.get("retrieved_context"))
    has_agent = bool(result.get("agent_result"))

    validation = result.get("validation") or {}
    validated = bool(validation.get("valid"))

    status = result.get("status", "")
    approved = status == "APPROVED"
    rejected = status == "REJECTED"
    awaiting = st.session_state.pending

    return [
        ("💬", "Customer", has_result, has_result),
        ("📚", "Knowledge", has_context, has_result and not has_context),
        ("✳", "AI agents", has_agent, has_context and not has_agent),
        ("✓", "Validation", validated, has_agent and not validated),
        ("♙", "Approval", approved or rejected, awaiting),
        ("✉", "Email", approved, approved),
    ]

def render_workflow_timeline():
    steps = workflow_steps()
    cols = st.columns(6, gap="small")
    for index, (col, step) in enumerate(zip(cols, steps), start=1):
        symbol, name, complete, current = step
        css_state = "complete" if complete else ("current" if current else "waiting")
        state_text = "Complete" if complete else ("In progress" if current else "Waiting")
        with col:
            st.markdown(
                f"""
                <div class="workflow-card {css_state}">
                    <div class="workflow-number">STAGE {index:02d}</div>
                    <div class="workflow-icon">{symbol}</div>
                    <div class="workflow-name">{name}</div>
                    <div class="workflow-state">{state_text}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_status_badge(status):
    if status == "APPROVED":
        return '<span class="status approved">✓ APPROVED</span>'
    if status == "REJECTED":
        return '<span class="status rejected">✕ REJECTED</span>'
    if st.session_state.pending or status in {"PENDING", "PENDING_HUMAN_REVIEW"}:
        return '<span class="status pending">◷ REVIEW REQUIRED</span>'
    if status == "READY":
        return '<span class="status neutral">● READY</span>'
    return f'<span class="status neutral">{html.escape(str(status))}</span>'



def run_supervisor_decision(decision):
    config = {
        "configurable": {
            "thread_id": st.session_state.thread_id
        }
    }

    with st.spinner("Recording supervisor decision..."):
        try:
            final_result = st.session_state.graph.invoke(
                Command(resume=decision),
                config=config,
            )

            st.session_state.result = final_result

            st.session_state.pending = (
                bool(final_result.get("__interrupt__"))
                or check_pending_interrupt(config)
            )

            st.rerun()

        except Exception as error:
            st.error(f"Approval workflow error: {error}")


def render_supervisor_review():
    result = st.session_state.result or {}

    st.markdown('<div class="section-kicker">HUMAN OVERSIGHT</div>', unsafe_allow_html=True)
    st.title("Supervisor review")
    st.caption("Review the AI-generated draft before a customer response is approved.")

    if not result:
        st.info("There is no customer request to review yet. Submit a request from the Dashboard first.")
        return

    status = result.get("status", "PENDING")
    st.markdown(render_status_badge(status), unsafe_allow_html=True)

    if st.session_state.pending:
        st.warning("A supervisor decision is required before this response can proceed.")
        with st.container(border=True):
            st.markdown("#### Draft customer response")
            st.write(result.get("agent_result") or "No draft response is available.")
            approve_col, reject_col = st.columns(2)
            with approve_col:
                if st.button("✓ Approve response", use_container_width=True, key="review_approve"):
                    run_supervisor_decision("approve")
            with reject_col:
                if st.button("✕ Reject response", use_container_width=True, key="review_reject"):
                    run_supervisor_decision("reject")
    elif status == "APPROVED":
        st.success("Supervisor approval has been recorded.")
        st.markdown("#### Approved customer response")
        st.write(result.get("approved_response") or "No approved response is available.")
        st.caption("The configured workflow triggers the n8n email notification after approval.")
    elif status == "REJECTED":
        st.error("This response was rejected by the supervisor.")
    else:
        st.info("The workflow has not reached the supervisor approval stage yet.")


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================
with st.sidebar:
    st.markdown(
        """
        <div style="padding:18px 5px 22px;">
            <div class="brand-symbol">✳</div>
            <div class="brand-name">SupportSphere</div>
            <div class="sidebar-caption">CUSTOMER SUPPORT INTELLIGENCE</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown(
        '<div style="font-size:10px;font-weight:800;letter-spacing:1.8px;color:#C7B5A2;margin:5px 0 8px;">WORKSPACE</div>',
        unsafe_allow_html=True,
    )
    page = st.radio(
        "Workspace navigation",
        ["Dashboard", "Workflow", "Policy Library", "Supervisor Review"],
        key="page",
        label_visibility="collapsed",
        format_func=lambda item: {
            "Dashboard": "✳   Dashboard",
            "Workflow": "◷   Workflow",
            "Policy Library": "▤   Policy Library",
            "Supervisor Review": "♙   Supervisor Review",
        }[item],
    )
    st.divider()
    st.markdown(
        '<div style="font-size:10px;font-weight:800;letter-spacing:1.8px;color:#C7B5A2;margin:5px 0 8px;">PLATFORM</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="sidebar-platform">
            <div class="sidebar-platform-line">● AI agents configured</div>
            <div class="sidebar-platform-line">● Policy validation enabled</div>
            <div class="sidebar-platform-line">● Human approval enabled</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("CREWAI · LANGGRAPH · RAG · A2A · n8n")


# =========================================================
# SHARED HERO
# =========================================================
if page == "Dashboard":
    hero_left, hero_right = st.columns([1.55, 0.85], gap="large")
    with hero_left:
        st.markdown(
            """
            <div class="hero">
                <div class="hero-eyebrow">INTELLIGENT CUSTOMER SUPPORT PLATFORM</div>
                <div class="hero-title">Good support starts<br>with understanding.</div>
                <div class="hero-description">
                    A multi-agent support workspace combining policy-grounded
                    knowledge, specialist analysis, automated validation and
                    human decision-making.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with hero_right:
        st.markdown(
            """
            <div class="hero">
                <div class="hero-art">
                    <div class="hero-art-title">One request. A coordinated response.</div>
                    <div class="hero-node">01 &nbsp; Knowledge retrieval <span>Policy context</span></div>
                    <div class="hero-node">02 &nbsp; Specialist agents <span>Focused analysis</span></div>
                    <div class="hero-node">03 &nbsp; Human approval <span>Accountable action</span></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-kicker">THE PROCESS</div>', unsafe_allow_html=True)
    st.markdown("### From customer query to resolution")
    render_workflow_timeline()

    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1.1, 0.9], gap="large")

    with left:
        st.markdown('<div class="section-kicker">01 / CUSTOMER MESSAGE</div>', unsafe_allow_html=True)
        st.markdown("### What can we help resolve?")
        st.markdown(
            '<div style="color:#88796A;font-size:12px;margin-bottom:10px;">Enter a customer issue to start the support workflow.</div>',
            unsafe_allow_html=True,
        )
        with st.form("customer_query_form", clear_on_submit=False):
            customer_query = st.text_area(
                "Customer message",
                value=st.session_state.customer_query,
                placeholder="Example: I purchased a laptop 45 days ago and it is defective. Can I get a refund?",
                height=145,
            )
            submitted = st.form_submit_button(
                "Analyze customer query  →",
                use_container_width=True,
            )

        if submitted:
            st.session_state.customer_query = customer_query
            if not customer_query.strip():
                st.warning("Please enter a customer query.")
            else:
                initial_state = {
                    "customer_query": customer_query,
                    "retrieved_context": "",
                    "warranty_findings": "",
                    "agent_result": "",
                    "review_report": "",
                    "validation": {},
                    "approval_required": True,
                    "approval_decision": "",
                    "status": "STARTED",
                    "approved_response": "",
                }

                st.session_state.thread_id = str(uuid.uuid4())
                config = {
                    "configurable": {
                        "thread_id": st.session_state.thread_id
                    }
                }

                with st.spinner("Analyzing customer request..."):
                    try:
                        result = st.session_state.graph.invoke(
                            initial_state,
                            config=config,
                        )
                        st.session_state.result = result
                        st.session_state.pending = (
    bool(result.get("__interrupt__"))
    or check_pending_interrupt(config)
)
                        st.rerun()
                    except Exception as error:
                        st.error(f"Workflow error: {error}")

    with right:
        st.markdown('<div class="section-kicker">02 / LIVE OVERVIEW</div>', unsafe_allow_html=True)
        st.markdown("### Workflow at a glance")
        result = st.session_state.result or {}
        status = current_status()
        st.markdown(render_status_badge(status), unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        metric_a, metric_b = st.columns(2)
        with metric_a:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">Workflow state</div>
                    <div class="metric-value">{html.escape(str(status))}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with metric_b:
            validation = result.get("validation") or {}
            validation_label = (
                "Passed" if validation.get("valid")
                else "Pending" if not result
                else "Review"
            )
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">Policy validation</div>
                    <div class="metric-value">{validation_label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("<br>", unsafe_allow_html=True)
        if result:
            st.markdown("**Current customer request**")
            st.write(st.session_state.customer_query or result.get("customer_query", "Request submitted"))
            if st.session_state.pending:
                st.warning("Supervisor review is waiting for a decision.")
                if st.button("Open supervisor review →", use_container_width=True):
                    st.session_state.page = "Supervisor Review"
                    st.rerun()
            elif status == "APPROVED":
                st.success("Approval recorded. The configured n8n notification step runs after approval.")
            elif status == "REJECTED":
                st.error("Supervisor rejected this response.")
        else:
            st.markdown(
                """
                <div class="panel" style="text-align:center;padding:25px 15px;">
                    <div style="font-size:30px;color:#D2A642;">✳</div>
                    <div style="font-family:'Playfair Display',serif;font-size:19px;font-weight:700;">Ready when you are.</div>
                    <div style="color:#88796A;font-size:12px;line-height:1.6;margin-top:8px;">
                        Submit a customer message to see policy retrieval,
                        agent analysis and approval status here.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Results remain available on the Dashboard after a request is submitted.
    result = st.session_state.result
    if result:
        st.markdown("<br>", unsafe_allow_html=True)
        st.divider()
        st.markdown('<div class="section-kicker">03 / INTELLIGENCE REPORT</div>', unsafe_allow_html=True)
        st.markdown("### Policy evidence & agent analysis")

        tab1, tab2, tab3 = st.tabs(["Policy Evidence", "AI Review", "Validation"])
        with tab1:
            with st.expander("Retrieved policy evidence", expanded=True):
                st.write(result.get("retrieved_context") or "No policy evidence available.")
            with st.expander("A2A Warranty Specialist Findings"):
                st.write(result.get("warranty_findings") or "No specialist findings available.")
        with tab2:
            st.markdown("#### Policy Reviewer Report")
            st.write(result.get("review_report") or "No review report available.")
        with tab3:
            validation = result.get("validation") or {}
            if validation.get("valid"):
                st.success("Deterministic policy validation passed.")
            elif validation.get("issues"):
                st.error("Policy validation identified issues.")
                for issue in validation.get("issues", []):
                    st.write(f"- {issue}")
            else:
                st.info("Validation details are not available yet.")

        if st.session_state.pending:
            st.divider()
            st.markdown('<div class="section-kicker">04 / HUMAN OVERSIGHT</div>', unsafe_allow_html=True)
            st.markdown("### Supervisor decision")
            st.warning("This response requires supervisor review.")
            with st.container(border=True):
                st.markdown("#### Draft customer response")
                st.write(result.get("agent_result") or "No draft response available.")
                approve_col, reject_col = st.columns(2)
                with approve_col:
                    if st.button("✓ Approve response", use_container_width=True, key="dashboard_approve"):
                        run_supervisor_decision("approve")
                with reject_col:
                    if st.button("✕ Reject response", use_container_width=True, key="dashboard_reject"):
                        run_supervisor_decision("reject")

        elif result.get("status") == "APPROVED":
            st.divider()
            st.markdown('<div class="section-kicker">05 / FINAL OUTPUT</div>', unsafe_allow_html=True)
            st.markdown("### Approved customer response")
            st.success("Supervisor approval recorded successfully.")
            approved_response = result.get("approved_response") or "No approved response available."
            with st.container(border=True):
                st.write(approved_response)
                st.download_button(
                    "Download approved response",
                    data=approved_response,
                    file_name="approved_customer_response.txt",
                    mime="text/plain",
                )
                st.caption("The configured workflow triggers the n8n email notification after approval.")
        elif result.get("status") == "REJECTED":
            st.error("The response was rejected by the supervisor.")


elif page == "Workflow":
    st.markdown('<div class="section-kicker">WORKFLOW ORCHESTRATION</div>', unsafe_allow_html=True)
    st.title("Workflow")
    st.caption("Track the stages of a customer request as it moves through SupportSphere AI.")
    render_workflow_timeline()

    st.markdown("<br>", unsafe_allow_html=True)
    result = st.session_state.result or {}
    if result:
        status = current_status()
        st.markdown("### Latest workflow")
        st.markdown(render_status_badge(status), unsafe_allow_html=True)
        st.markdown("**Customer message**")
        st.write(st.session_state.customer_query or result.get("customer_query", "Not available"))
        details_col1, details_col2 = st.columns(2)
        with details_col1:
            st.markdown('<div class="panel"><b>Retrieved knowledge</b><br><br>Policy context is available.</div>', unsafe_allow_html=True) if result.get("retrieved_context") else st.info("Policy context is not available yet.")
        with details_col2:
            validation = result.get("validation") or {}
            label = "Passed" if validation.get("valid") else "Needs review" if validation else "Not available"
            st.markdown(f'<div class="panel"><b>Validation</b><br><br>{html.escape(label)}</div>', unsafe_allow_html=True)
    else:
        st.info("No workflow has been started. Go to Dashboard and submit a customer message.")


elif page == "Policy Library":
    st.markdown('<div class="section-kicker">KNOWLEDGE BASE</div>', unsafe_allow_html=True)
    st.title("Policy Library")
    st.caption("Policy evidence retrieved by the RAG pipeline for the latest customer request.")
    result = st.session_state.result or {}
    if result and result.get("retrieved_context"):
        st.markdown("### Retrieved policy evidence")
        st.write(result.get("retrieved_context"))
        if result.get("warranty_findings"):
            st.markdown("### Warranty specialist findings")
            st.write(result.get("warranty_findings"))
    else:
        st.info(
            "No retrieved policy evidence to display yet. Submit a customer request "
            "from Dashboard to see the relevant policy excerpts returned by RAG."
        )


elif page == "Supervisor Review":
    render_supervisor_review()


# =========================================================
# FOOTER
# =========================================================
st.markdown(
    """
    <div class="footer">
        <div class="footer-brand">SupportSphere AI ✳</div>
        <br>
        Intelligent support, grounded in trust.
        <br><br>
        CREWAI · LANGGRAPH · CHROMADB · A2A · n8n
    </div>
    """,
    unsafe_allow_html=True,
)
