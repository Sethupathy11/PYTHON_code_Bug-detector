
import streamlit as st
import pandas as pd
import plotly.express as px
import json

from bug_detector import detect_bugs
from bug_predictor import predict_bug
from fix_suggestion import suggest_fix


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="CodeDNA AI | Intelligence Platform",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------------
# CUSTOM PROFESSIONAL CSS
# -----------------------------------

st.markdown("""
<style>

.stApp {
    background: #0b1120;
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3 {
    color: #f8fafc !important;
}

p, label {
    color: #cbd5e1;
}

[data-testid="stMetric"] {
    background: #151f32;
    border: 1px solid #27364d;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #60a5fa;
}

[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
    width: 100%;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #6d28d9);
    color: white;
    border: none;
}

div[data-testid="stDownloadButton"] button {
    background: #172554;
    color: white;
    border: 1px solid #3b82f6;
    border-radius: 8px;
}

textarea {
    background-color: #111827 !important;
    color: #e2e8f0 !important;
}

.card {
    background: #151f32;
    border: 1px solid #27364d;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.hero {
    background: linear-gradient(120deg, #172554, #312e81);
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #3730a3;
    margin-bottom: 25px;
}

.small-text {
    color: #94a3b8;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# SESSION STATE
# -----------------------------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None


# -----------------------------------
# SIDEBAR
# -----------------------------------

with st.sidebar:

    st.markdown("# 🧬 CodeDNA AI")

    st.caption("INTELLIGENT CODE ANALYSIS")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Code Analyzer",
            "About Project"
        ]
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.success("Application Online")

    st.info("Python Analysis Enabled")

    st.caption("CodeDNA AI | Version 1.0")


# -----------------------------------
# HEADER
# -----------------------------------

st.markdown("""
<div class="hero">
    <h1>🧬 CodeDNA AI</h1>
    <p>
        Intelligent Software Bug Prediction
        & Root Cause Analysis
    </p>
    <p class="small-text">
        Analyze code • Detect issues • Predict risk • Improve quality
    </p>
</div>
""", unsafe_allow_html=True)


# ===================================
# DASHBOARD PAGE
# ===================================

if page == "Dashboard":

    st.title("📊 Analytics Dashboard")

    st.write(
        "Monitor your software code quality and analysis results."
    )

    if st.session_state.analysis is None:

        st.info(
            "No analysis available yet. Open Code Analyzer "
            "to start your first analysis."
        )

        st.subheader("Platform Features")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            <div class="card">
                <h3>🐛 Bug Detection</h3>
                <p>Identify common Python coding issues.</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div class="card">
                <h3>🧠 ML Prediction</h3>
                <p>Estimate software bug-prone patterns.</p>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div class="card">
                <h3>🛠️ Fix Suggestions</h3>
                <p>Understand issues and suggested corrections.</p>
            </div>
            """, unsafe_allow_html=True)

    else:

        result = st.session_state.analysis

        bugs = result["bugs"]
        prediction = result["prediction"]

        risk = (
            prediction["risk_score"]
            if prediction else None
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Detected Issues",
            len(bugs)
        )

        col2.metric(
            "ML Risk Score",
            f"{risk}%" if risk is not None else "N/A"
        )

        col3.metric(
            "High Severity",
            sum(b["severity"] == "High" for b in bugs)
        )

        col4.metric(
            "Medium Severity",
            sum(b["severity"] == "Medium" for b in bugs)
        )

        st.divider()

        left, right = st.columns([1, 1])

        with left:

            st.subheader("🎯 Risk Assessment")

            if risk is not None:

                st.progress(
                    min(max(risk / 100, 0), 1)
                )

                st.write(
                    f"Predicted risk: **{risk}%**"
                )

                st.caption(
                    "This is an estimate from the demonstration ML model."
                )

            else:
                st.warning("ML prediction unavailable.")

        with right:

            st.subheader("📈 Issue Summary")

            if bugs:

                df = pd.DataFrame(bugs)

                fig = px.pie(
                    df,
                    names="severity",
                    hole=0.55,
                    color="severity",
                    color_discrete_map={
                        "High": "#ef4444",
                        "Medium": "#f59e0b",
                        "Low": "#22c55e"
                    }
                )

                fig.update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font_color="#e2e8f0",
                    margin=dict(t=15, b=15, l=15, r=15),
                    legend_title_text="Severity"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.success("No issues detected.")

        st.divider()

        st.subheader("🐛 Recent Findings")

        if bugs:

            for bug in bugs:

                st.markdown(
                    f"""
                    <div class="card">
                        <h4>{bug['type']}</h4>
                        <p>Line: {bug['line']}</p>
                        <p>Severity: {bug['severity']}</p>
                        <p>{bug['message']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            st.success("No static-analysis findings.")

        st.caption(
            "Risk scores and static findings are estimates and "
            "should be independently verified."
        )


# ===================================
# CODE ANALYZER PAGE
# ===================================

elif page == "Code Analyzer":

    st.title("🔍 Code Analyzer")

    st.write(
        "Upload your Python source file or paste code below."
    )

    uploaded_file = st.file_uploader(
        "Upload Python File",
        type=["py"]
    )

    sample_code = """def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)
"""

    if uploaded_file:

        try:
            code = uploaded_file.getvalue().decode("utf-8")

        except UnicodeDecodeError:
            st.error("Invalid file encoding. Use UTF-8.")
            st.stop()

    else:
        code = sample_code

    st.subheader("💻 Source Code")

    edited_code = st.text_area(
        "Python Code Editor",
        value=code,
        height=320
    )

    analyze = st.button(
        "🚀 Analyze My Code",
        type="primary"
    )

    if analyze:

        if not edited_code.strip():

            st.warning("Please enter some Python code.")

        else:

            with st.spinner("AI engine analyzing your code..."):

                bugs = detect_bugs(edited_code)

                try:
                    prediction = predict_bug(edited_code)
                    model_error = None

                except Exception as error:
                    prediction = None
                    model_error = str(error)

                st.session_state.analysis = {
                    "bugs": bugs,
                    "prediction": prediction,
                    "model_error": model_error,
                    "code": edited_code,
                    "filename": (
                        uploaded_file.name
                        if uploaded_file
                        else "sample.py"
                    )
                }

            st.success("Code analysis completed!")

    # -----------------------------------
    # RESULTS
    # -----------------------------------

    if st.session_state.analysis is not None:

        result = st.session_state.analysis

        bugs = result["bugs"]
        prediction = result["prediction"]

        st.divider()

        st.subheader("📊 Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Issues",
            len(bugs)
        )

        if prediction:

            col2.metric(
                "ML Risk Score",
                f"{prediction['risk_score']}%"
            )

            col3.metric(
                "Prediction",
                prediction["prediction"]
            )

        else:

            col2.metric("ML Risk Score", "N/A")

            col3.metric("Prediction", "Unavailable")

            st.warning(result["model_error"])

        st.divider()

        st.subheader("🐛 Bug Detection")

        if bugs:

            for i, bug in enumerate(bugs, 1):

                with st.expander(
                    f"{i}. {bug['type']} | Line {bug['line']}"
                ):

                    st.write("Severity:", bug["severity"])

                    st.write("Description:", bug["message"])

                    fix = suggest_fix(bug["type"])

                    st.markdown("### 🧠 Root Cause")

                    st.write(fix["cause"])

                    st.markdown("### 🛠️ Suggested Fix")

                    st.write(fix["fix"])

                    st.code(
                        fix["example"],
                        language="python"
                    )

        else:

            st.success(
                "No issues detected by current static checks."
            )

        st.divider()

        st.subheader("📈 Severity Distribution")

        if bugs:

            df = pd.DataFrame(bugs)

            fig = px.bar(
                df.groupby("severity").size().reset_index(
                    name="count"
                ),
                x="severity",
                y="count",
                color="severity",
                color_discrete_map={
                    "High": "#ef4444",
                    "Medium": "#f59e0b",
                    "Low": "#22c55e"
                }
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#e2e8f0",
                showlegend=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        report = {
            "project": "CodeDNA AI",
            "filename": result["filename"],
            "issues": bugs,
            "prediction": prediction,
            "code": result["code"]
        }

        st.download_button(
            "⬇️ Download Analysis Report",
            data=json.dumps(report, indent=4),
            file_name="CodeDNA_Report.json",
            mime="application/json"
        )


# ===================================
# ABOUT PROJECT PAGE
# ===================================

elif page == "About Project":

    st.title("ℹ️ About CodeDNA AI")

    st.markdown("""
    <div class="card">
        <h2>🧬 CodeDNA AI</h2>
        <p>
        CodeDNA AI is a Data Science project designed to
        identify potential software bugs and estimate
        bug-prone code patterns using machine learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Technology Stack")

    technologies = pd.DataFrame({
        "Technology": [
            "Python",
            "Streamlit",
            "AST",
            "Scikit-learn",
            "Pandas",
            "Plotly"
        ],
        "Purpose": [
            "Programming language",
            "Dashboard",
            "Static code analysis",
            "Machine learning",
            "Data processing",
            "Visualization"
        ]
    })

    st.table(technologies)

    st.subheader("Project Modules")

    st.markdown("""
    - Bug Detection
    - ML Risk Prediction
    - Root Cause Explanation
    - Fix Suggestions
    - Analysis Dashboard
    """)

    st.info(
        "This is a research prototype. Predictions depend on "
        "training data and should not be treated as guaranteed "
        "software defect detection."
    )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.markdown(
    "<p style='text-align:center;color:#64748b;'>"
    "🧬 CodeDNA AI | Intelligent Software Analysis | Version 1.0"
    "</p>",
    unsafe_allow_html=True
)
