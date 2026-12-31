import streamlit as st
import pandas as pd
from datetime import date

# ---------------------------------------------------------
# Page Config & Executive Styling
# ---------------------------------------------------------
st.set_page_config(
    page_title="Fintera Co. | AI Governance & E-23 Model Risk Register",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# Synthetic Seed Data (Aligned to OSFI Guideline E-23)
# ---------------------------------------------------------
def load_initial_data() -> pd.DataFrame:
    return pd.DataFrame([
        {
            "Model ID": "AI-2026-001",
            "Use Case Name": "Commercial Credit Memo Summarizer",
            "Line of Business": "Commercial Banking",
            "Model Type": "Generative AI (LLM / RAG)",
            "Vendor / Source": "Third-Party API (Enterprise)",
            "Owner": "VP Credit Risk",
            "Data Sensitivity": "Confidential (PII / Financial)",
            "Risk Rating": "Tier 1 - High",
            "Lifecycle Stage": "Production Monitoring",
            "HITL Control": "Required (Analyst Sign-Off)",
            "Explainability Met": True,
            "Audit Trail Enabled": True,
            "Last Review Date": date(2026, 9, 15),
            "Next Review Due": date(2027, 3, 15),
            "Compliance Score": 92,
            "RAG Status": "Green",
        },
        {
            "Model ID": "AI-2026-002",
            "Use Case Name": "Automated Trade Surveillance NLP",
            "Line of Business": "Capital Markets",
            "Model Type": "AI / ML (NLP)",
            "Vendor / Source": "In-House + NICE Actimize",
            "Owner": "Director, Compliance",
            "Data Sensitivity": "Restricted (Trade / Comms)",
            "Risk Rating": "Tier 1 - High",
            "Lifecycle Stage": "Independent Validation",
            "HITL Control": "Required (Compliance Officer)",
            "Explainability Met": True,
            "Audit Trail Enabled": True,
            "Last Review Date": date(2026, 11, 1),
            "Next Review Due": date(2027, 5, 1),
            "Compliance Score": 78,
            "RAG Status": "Amber",
        },
        {
            "Model ID": "AI-2026-003",
            "Use Case Name": "KYC / AML Adverse Media Triage Agent",
            "Line of Business": "Financial Crime",
            "Model Type": "Agentic AI",
            "Vendor / Source": "Third-Party SaaS",
            "Owner": "Head of AML Ops",
            "Data Sensitivity": "Restricted (PII / Sanctions)",
            "Risk Rating": "Tier 1 - High",
            "Lifecycle Stage": "Pre-Deployment Review",
            "HITL Control": "Required (Dual Approval)",
            "Explainability Met": False,
            "Audit Trail Enabled": True,
            "Last Review Date": date(2026, 12, 5),
            "Next Review Due": date(2027, 2, 1),
            "Compliance Score": 60,
            "RAG Status": "Red",
        },
        {
            "Model ID": "AI-2026-004",
            "Use Case Name": "Regulatory Reporting Policy Copilot",
            "Line of Business": "Finance & Risk",
            "Model Type": "Generative AI (LLM / RAG)",
            "Vendor / Source": "Internal Azure OpenAI",
            "Owner": "Sr. Manager, Reg Reporting",
            "Data Sensitivity": "Internal (Public Rules + Policy)",
            "Risk Rating": "Tier 2 - Medium",
            "Lifecycle Stage": "Production Monitoring",
            "HITL Control": "Advisory (Citation Check)",
            "Explainability Met": True,
            "Audit Trail Enabled": True,
            "Last Review Date": date(2026, 10, 20),
            "Next Review Due": date(2027, 10, 20),
            "Compliance Score": 95,
            "RAG Status": "Green",
        },
        {
            "Model ID": "AI-2026-005",
            "Use Case Name": "Intraday Liquidity Forecast ML",
            "Line of Business": "Treasury",
            "Model Type": "AI / ML (Time Series)",
            "Vendor / Source": "In-House (Python / SQL)",
            "Owner": "VP Liquidity Risk",
            "Data Sensitivity": "Confidential (Treasury Flows)",
            "Risk Rating": "Tier 1 - High",
            "Lifecycle Stage": "Production Monitoring",
            "HITL Control": "Required (Treasury Desk)",
            "Explainability Met": True,
            "Audit Trail Enabled": True,
            "Last Review Date": date(2026, 8, 12),
            "Next Review Due": date(2027, 2, 12),
            "Compliance Score": 88,
            "RAG Status": "Green",
        },
        {
            "Model ID": "AI-2026-006",
            "Use Case Name": "Legacy FAQ Chatbot (v1)",
            "Line of Business": "Retail Banking",
            "Model Type": "Generative AI (LLM)",
            "Vendor / Source": "Third-Party SaaS",
            "Owner": "Director, Digital Channels",
            "Data Sensitivity": "Public",
            "Risk Rating": "Tier 3 - Low",
            "Lifecycle Stage": "Decommissioned",
            "HITL Control": "N/A (Retired)",
            "Explainability Met": True,
            "Audit Trail Enabled": True,
            "Last Review Date": date(2026, 6, 30),
            "Next Review Due": date(2027, 6, 30),
            "Compliance Score": 100,
            "RAG Status": "Green",
        },
    ])

if "inventory" not in st.session_state:
    st.session_state.inventory = load_initial_data()

df = st.session_state.inventory

# ---------------------------------------------------------
# Sidebar Filters & Branding
# ---------------------------------------------------------
with st.sidebar:
    st.title("🛡️ Fintera Co.")
    st.caption("AI Governance & Model Risk Lab • Synthetic Demo")
    st.divider()

    st.subheader("Filter Inventory")
    risk_filter = st.multiselect(
        "Risk Rating (E-23 Tier)",
        options=sorted(df["Risk Rating"].unique()),
        default=sorted(df["Risk Rating"].unique()),
    )
    stage_filter = st.multiselect(
        "Lifecycle Stage",
        options=sorted(df["Lifecycle Stage"].unique()),
        default=sorted(df["Lifecycle Stage"].unique()),
    )
    type_filter = st.multiselect(
        "Model Type",
        options=sorted(df["Model Type"].unique()),
        default=sorted(df["Model Type"].unique()),
    )
    st.divider()
    st.info(
        "**Regulatory Reference:**\n\n"
        "Structured around **OSFI Guideline E-23** (*Model Risk Management*, effective May 2027) "
        "covering inventory tracking, risk ratings, human-in-the-loop oversight, and lifecycle governance."
    )

filtered_df = df[
    df["Risk Rating"].isin(risk_filter)
    & df["Lifecycle Stage"].isin(stage_filter)
    & df["Model Type"].isin(type_filter)
]

# ---------------------------------------------------------
# Main Header & KPI Metrics
# ---------------------------------------------------------
st.title("Enterprise AI Governance & Model Risk Register")
st.markdown(
    "Interactive inventory tracking AI, ML, Generative AI, and Agentic models across "
    "materiality tiers, **OSFI E-23** lifecycle stages, and human-in-the-loop controls."
)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Models Logged", len(filtered_df))
with col2:
    high_risk = len(filtered_df[filtered_df["Risk Rating"] == "Tier 1 - High"])
    st.metric("Tier 1 (High Materiality)", high_risk)
with col3:
    needs_action = len(filtered_df[filtered_df["RAG Status"].isin(["Amber", "Red"])])
    st.metric("Amber / Red Attention", needs_action)
with col4:
    avg_score = int(filtered_df["Compliance Score"].mean()) if len(filtered_df) else 0
    st.metric("Avg Control Completion", f"{avg_score}%")

st.divider()

# ---------------------------------------------------------
# Tabs: Inventory | Register New Use Case | Control Matrix
# ---------------------------------------------------------
tab_inv, tab_add, tab_controls = st.tabs([
    "📋 Model Inventory",
    "➕ Register New AI Use Case",
    "📊 Governance & RAG Summary",
])

with tab_inv:
    display_cols = [
        "Model ID",
        "Use Case Name",
        "Risk Rating",
        "RAG Status",
        "Compliance Score",
        "Lifecycle Stage",
        "Line of Business",
        "Model Type",
        "Vendor / Source",
        "Owner",
        "Data Sensitivity",
        "HITL Control",
        "Explainability Met",
        "Audit Trail Enabled",
        "Last Review Date",
        "Next Review Due",
    ]
    st.dataframe(
        filtered_df[display_cols],
        use_container_width=True,
        hide_index=True,
        column_config={
            "Compliance Score": st.column_config.ProgressColumn(
                "Control Score",
                help="Completion % of mandatory E-23 documentation, explainability, and audit controls",
                format="%d%%",
                min_value=0,
                max_value=100,
            ),
            "Last Review Date": st.column_config.DateColumn("Last Review", format="YYYY-MM-DD"),
            "Next Review Due": st.column_config.DateColumn("Next Review Due", format="YYYY-MM-DD"),
            "Explainability Met": st.column_config.CheckboxColumn("Explainability"),
            "Audit Trail Enabled": st.column_config.CheckboxColumn("Audit Trail"),
        },
    )

    csv_data = filtered_df[display_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Export Filtered Inventory (CSV)",
        data=csv_data,
        file_name="fintera_ai_model_risk_inventory.csv",
        mime="text/csv",
    )

with tab_add:
    st.subheader("Intake Assessment — Register a New AI / ML Use Case")
    with st.form("register_model_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            use_case_name = st.text_input("Use Case Name *", placeholder="e.g., Commercial Loan Covenant Extractor")
            lob = st.selectbox("Line of Business", ["Capital Markets", "Commercial Banking", "Finance & Risk", "Treasury", "Financial Crime", "Retail Banking"])
            model_type = st.selectbox("Model Type", ["Generative AI (LLM / RAG)", "Agentic AI", "AI / ML (NLP)", "AI / ML (Time Series)", "Traditional Statistical"])
            vendor_source = st.text_input("Vendor / Source", placeholder="e.g., Internal Azure OpenAI / Third-Party SaaS")
        with c2:
            owner = st.text_input("Model Owner *", placeholder="e.g., Director, Risk Data Governance")
            data_sens = st.selectbox("Data Sensitivity", ["Public", "Internal (Public Rules + Policy)", "Confidential (PII / Financial)", "Restricted (Trade / Comms)"])
            lifecycle = st.selectbox("Initial Lifecycle Stage", ["Design & Development", "Pre-Deployment Review", "Independent Validation", "Production Monitoring"])
            hitl = st.selectbox("Human-in-the-Loop (HITL)", ["Required (Dual Approval)", "Required (Analyst Sign-Off)", "Advisory (Citation Check)", "N/A"])

        explainability = st.checkbox("Explainability & limitation documentation completed")
        audit_trail = st.checkbox("Immutable runtime audit trail / logging enabled")
        submitted = st.form_submit_button("Calculate Tier & Add to Register")

        if submitted:
            if not use_case_name or not owner:
                st.error("Please enter both Use Case Name and Model Owner.")
            else:
                # Automated Tiering Logic
                if data_sens in ["Restricted (Trade / Comms)", "Confidential (PII / Financial)"] or model_type == "Agentic AI":
                    tier = "Tier 1 - High"
                elif data_sens == "Internal (Public Rules + Policy)":
                    tier = "Tier 2 - Medium"
                else:
                    tier = "Tier 3 - Low"

                score = 40 + (30 if explainability else 0) + (30 if audit_trail else 0)
                rag = "Green" if score >= 85 else ("Amber" if score >= 65 else "Red")
                new_id = f"AI-2026-{len(st.session_state.inventory) + 1:03d}"

                new_row = pd.DataFrame([{
                    "Model ID": new_id,
                    "Use Case Name": use_case_name,
                    "Line of Business": lob,
                    "Model Type": model_type,
                    "Vendor / Source": vendor_source or "In-House",
                    "Owner": owner,
                    "Data Sensitivity": data_sens,
                    "Risk Rating": tier,
                    "Lifecycle Stage": lifecycle,
                    "HITL Control": hitl,
                    "Explainability Met": explainability,
                    "Audit Trail Enabled": audit_trail,
                    "Last Review Date": date.today(),
                    "Next Review Due": date(2027, 6, 30),
                    "Compliance Score": score,
                    "RAG Status": rag,
                }])
                st.session_state.inventory = pd.concat([st.session_state.inventory, new_row], ignore_index=True)
                st.success(f"Added **{new_id}: {use_case_name}** — Auto-classified as **{tier}** (RAG: **{rag}**).")
                st.rerun()

with tab_controls:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Models by Risk Rating")
        st.bar_chart(filtered_df["Risk Rating"].value_counts())
    with c2:
        st.subheader("Models by RAG Compliance Health")
        st.bar_chart(filtered_df["RAG Status"].value_counts())