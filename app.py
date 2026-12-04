
import streamlit as st
import uuid

from src.workflow.graph import build_support_graph
from langgraph.types import Command


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SupportSphere AI",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 SupportSphere AI")
st.subheader("Multi-Agent Customer Support & Escalation System")

st.info(
    "AI-powered customer support with policy-grounded responses "
    "and human supervisor approval."
)


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "graph" not in st.session_state:
    st.session_state.graph = build_support_graph()

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "pending" not in st.session_state:
    st.session_state.pending = False

if "result" not in st.session_state:
    st.session_state.result = None


# --------------------------------------------------
# CUSTOMER QUERY INPUT
# --------------------------------------------------

customer_query = st.text_area(
    "Enter customer query",
    placeholder=(
        "Example: I purchased a laptop 45 days ago "
        "and it is defective. Can I get a refund?"
    ),
    height=120
)


# --------------------------------------------------
# RUN SUPPORT WORKFLOW
# --------------------------------------------------

if st.button("Analyze Customer Query", type="primary"):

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
            "approved_response": ""
        }

        # Generate a fresh thread for each new query
        st.session_state.thread_id = str(uuid.uuid4())

        config = {
            "configurable": {
                "thread_id": st.session_state.thread_id
            }
        }

        with st.spinner(
            "Running support agents and checking policies..."
        ):
            try:
                result = st.session_state.graph.invoke(
                    initial_state,
                    config=config
                )

                st.session_state.result = result
                st.session_state.pending = bool(
                    result.get("__interrupt__")
                )

            except Exception as error:
                st.error(f"Workflow error: {error}")


# --------------------------------------------------
# DISPLAY ANALYSIS RESULTS
# --------------------------------------------------

if st.session_state.result:

    result = st.session_state.result

    st.divider()
    st.header("Analysis Results")

    st.write(
        "**Workflow status:**",
        result.get("status", "PENDING")
    )

    # Retrieved RAG evidence
    with st.expander("Retrieved policy evidence"):
        st.write(
            result.get(
                "retrieved_context",
                "No evidence available."
            )
        )

    # A2A specialist findings
    with st.expander("A2A Warranty Specialist Findings"):
        st.write(
            result.get(
                "warranty_findings",
                "No findings available."
            )
        )

    # Policy reviewer report
    with st.expander("Policy Reviewer Report"):
        st.write(
            result.get(
                "review_report",
                "No review available."
            )
        )

    # Deterministic validation
    validation = result.get("validation", {})

    if validation.get("valid"):
        st.success(
            "Deterministic policy validation passed."
        )
    else:
        st.error("Policy validation failed.")

        for issue in validation.get("issues", []):
            st.write(f"- {issue}")

    # --------------------------------------------------
    # HUMAN APPROVAL
    # --------------------------------------------------

    if st.session_state.pending:

        st.warning("Supervisor approval is required.")

        st.subheader("Draft Customer Response")

        st.write(result.get("agent_result", ""))

        col1, col2 = st.columns(2)

        # APPROVE BUTTON
        with col1:

            if st.button("Approve Response"):

                with st.spinner(
                    "Recording supervisor approval..."
                ):

                    final_result = st.session_state.graph.invoke(
                        Command(resume="approve"),
                        config={
                            "configurable": {
                                "thread_id": st.session_state.thread_id
                            }
                        }
                    )

                    st.session_state.result = final_result
                    st.session_state.pending = False

                    st.rerun()

        # REJECT BUTTON
        with col2:

            if st.button("Reject Response"):

                final_result = st.session_state.graph.invoke(
                    Command(resume="reject"),
                    config={
                        "configurable": {
                            "thread_id": st.session_state.thread_id
                        }
                    }
                )

                st.session_state.result = final_result
                st.session_state.pending = False

                st.rerun()

    # --------------------------------------------------
    # FINAL WORKFLOW STATUS
    # --------------------------------------------------

    else:

        status = result.get("status", "UNKNOWN")

        if status == "APPROVED":

            st.success(
                "Response approved by supervisor."
            )

            st.subheader("Approved Customer Response")

            st.write(
                result.get(
                    "approved_response",
                    "No approved response available."
                )
            )

        elif status == "REJECTED":

            st.error(
                "Response rejected by supervisor."
            )

        elif status == "PENDING_HUMAN_REVIEW":

            st.warning(
                "Awaiting supervisor decision."
            )
