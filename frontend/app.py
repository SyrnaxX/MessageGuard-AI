import streamlit as st
import sys
import os
import time
import json

# ==========================================================
# 1. PROJECT CONFIGURATION
# ==========================================================

import sys
import os
import time
import json

# ==========================================================
# 1. PROJECT CONFIGURATION
# ==========================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Automatically find the project root.
# Automatically find the project root.
if (
    os.path.isdir(os.path.join(CURRENT_DIR, "src"))
    and os.path.isdir(os.path.join(CURRENT_DIR, "artifacts"))
):
    PROJECT_ROOT = CURRENT_DIR
else:
    PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.predictor import MessageGuardPredictor

# ==========================================================
# 2. STREAMLIT PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="MessageGuard AI | Threat Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 3. CUSTOM DARK THEME CSS
# ==========================================================

def load_css():

    st.markdown("""
<style>

/* Global */

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263750;
}

/* Hide branding */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Headings */

h1, h2, h3 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

p, label {
    color: #CBD5E1;
}

/* Main title */

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -1px;
}

.subtitle {
    font-size: 15px;
    color: #94A3B8;
    margin-top: 5px;
}

/* Text input */

.stTextArea textarea {
    background-color: #111C30 !important;
    color: #F8FAFC !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    font-size: 15px !important;
    padding: 15px !important;
}

.stTextArea textarea:focus {
    border-color: #3B82F6 !important;
    box-shadow: 0 0 0 2px rgba(59,130,246,0.2) !important;
}

/* Selectbox */

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #111C30;
    border-color: #334155;
    color: #F8FAFC;
    border-radius: 10px;
}

/* Buttons */

.stButton button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
    transition: all 0.2s ease;
}

.stButton button[kind="primary"] {
    background-color: #2563EB;
    color: white;
    border: 1px solid #3B82F6;
}

.stButton button[kind="primary"]:hover {
    background-color: #1D4ED8;
    border-color: #60A5FA;
}

/* Metric cards */

[data-testid="stMetric"] {
    background-color: #111C30;
    border: 1px solid #263750;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
}

[data-testid="stMetricValue"] {
    color: #F8FAFC !important;
}

/* Expanders */

[data-testid="stExpander"] {
    background-color: #111C30;
    border: 1px solid #334155;
    border-radius: 10px;
}

/* Dividers */

hr {
    border-color: #263750 !important;
}

/* Sidebar */

.sidebar-title {
    font-size: 22px;
    font-weight: 800;
    color: #F8FAFC;
}

/* Footer */

.footer-text {
    text-align: center;
    color: #64748B;
    font-size: 12px;
}

/* Risk panels */

.risk-panel {
    padding: 22px;
    border-radius: 14px;
    margin: 12px 0;
}

.risk-high {
    background-color: #351B25;
    border-left: 5px solid #EF4444;
}

.risk-medium {
    background-color: #332719;
    border-left: 5px solid #F59E0B;
}

.risk-low {
    background-color: #153126;
    border-left: 5px solid #22C55E;
}

.risk-title {
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
    color: #CBD5E1;
}

.risk-value {
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

</style>
""", unsafe_allow_html=True)


load_css()


# ==========================================================
# 4. SESSION STATE
# ==========================================================

if "message_input" not in st.session_state:
    st.session_state.message_input = ""

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []


def clear_input():

    st.session_state.message_input = ""
    st.session_state.analysis_result = None


# ==========================================================
# 5. LOAD PREDICTOR
# ==========================================================

@st.cache_resource
def load_predictor():

    artifacts_path = os.path.join(
        PROJECT_ROOT,
        "artifacts"
    )

    return MessageGuardPredictor(
        artifacts_dir=artifacts_path
    )


# ==========================================================
# 6. HELPER FUNCTIONS
# ==========================================================

def get_risk_style(risk):

    risk = str(risk).upper()

    if "HIGH" in risk:
        return "risk-high", "🔴"

    elif "MEDIUM" in risk:
        return "risk-medium", "🟠"

    return "risk-low", "🟢"


def get_safe_value(data, key, default="N/A"):

    if isinstance(data, dict):
        return data.get(key, default)

    return default


def get_prediction(result):

    text_data = result.get("TEXT_ANALYSIS", {})
    url_data = result.get("URL_ANALYSIS", {})

    return {
        "risk": result.get("OVERALL_RISK", "UNKNOWN"),
        "reason": result.get(
            "REASON",
            "No explanation available."
        ),
        "text": get_safe_value(
            text_data,
            "prediction"
        ),
        "agreement": get_safe_value(
            text_data,
            "models_agreed"
        ),
        "url": get_safe_value(
            url_data,
            "status",
            "Not Assessed"
        ),
        "details": result.get("details", {})
    }


# ==========================================================
# 7. SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🛡️ MessageGuard AI</div>',
        unsafe_allow_html=True
    )

    st.caption("THREAT INTELLIGENCE PLATFORM")

    st.divider()

    st.markdown("### System Status")

    try:

        predictor = load_predictor()

        st.success("Analysis engine loaded")

    except Exception as e:

        st.error("Model loading failed")

        st.code(str(e))

        st.stop()

    st.divider()

    st.markdown("### Machine Learning Models")

    st.markdown("""
    **Text Classification**

    - Naive Bayes
    - Logistic Regression

    **URL Classification**

    - Random Forest
    """)

    st.divider()

    st.markdown("### About MessageGuard")

    st.write(
        "An intelligent message and URL risk "
        "assessment system powered by machine learning."
    )

    st.caption(
        "Educational prototype. Not a replacement "
        "for professional security software."
    )

    st.divider()

    st.markdown("### Analysis Statistics")

    st.metric(
        "Total Analyses",
        len(st.session_state.analysis_history)
    )

    st.button(
        "🗑️ Clear History",
        use_container_width=True,
        on_click=lambda: st.session_state.analysis_history.clear()
    )


# ==========================================================
# 8. MAIN HEADER
# ==========================================================

st.markdown(
    '<div class="main-title">🛡️ MessageGuard AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Message & URL Threat Detection System'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================================
# 9. INPUT SECTION
# ==========================================================

st.markdown("### 🔍 Analyze a Suspicious Message")

st.caption(
    "Paste an SMS, email or message to evaluate its potential security risk."
)


# Sample messages

examples = {

    "Phishing SMS":
        "Congratulations! You have won a free iPhone. "
        "Claim your reward now at http://suspicious-example.com",

    "Bank Fraud":
        "URGENT: Your bank account will be blocked. "
        "Verify your details immediately using this link.",

    "Normal Message":
        "Hey! Are we still meeting tomorrow at 10 AM? "
        "Let me know when you are free."
}


selected_example = st.selectbox(
    "Try an example message",
    ["Select an example"] + list(examples.keys())
)


if st.button("Load Example"):

    if selected_example != "Select an example":

        st.session_state.message_input = examples[selected_example]
        st.session_state.analysis_result = None
        st.rerun()


# Message input

user_input = st.text_area(
    "Message",
    height=160,
    placeholder="Paste your suspicious message here...",
    key="message_input",
    label_visibility="collapsed"
)


# Buttons

col1, col2, col3 = st.columns([2, 1, 5])

with col1:

    analyze_btn = st.button(
        "🔍 Analyze Message",
        type="primary",
        use_container_width=True
    )

with col2:

    st.button(
        "Clear",
        use_container_width=True,
        on_click=clear_input
    )


# ==========================================================
# 10. RUN PREDICTION
# ==========================================================

if analyze_btn:

    if not user_input.strip():

        st.warning(
            "⚠️ Please enter a message before analysis."
        )

    else:

        try:

            with st.spinner(
                "🤖 Running Multi-Model Analysis..."
            ):

                start_time = time.perf_counter()

                result = predictor.analyze_message(
                    user_input
                )

                processing_time = round(
                    time.perf_counter() - start_time,
                    3
                )

            if "error" in result:

                st.error(result["error"])

                st.session_state.analysis_result = None

            else:

                st.session_state.analysis_result = {
                    "input": user_input,
                    "result": result,
                    "time": processing_time
                }

                st.session_state.analysis_history.append({
                    "message": user_input[:65],
                    "risk": result.get(
                        "OVERALL_RISK",
                        "UNKNOWN"
                    ),
                    "time": processing_time
                })

        except Exception as e:

            st.error("Analysis failed.")

            st.exception(e)


# ==========================================================
# 11. DISPLAY SECURITY REPORT
# ==========================================================

if st.session_state.analysis_result is not None:

    analysis = st.session_state.analysis_result

    result = analysis["result"]

    processing_time = analysis["time"]

    prediction = get_prediction(result)

    risk_level = str(prediction["risk"])

    risk_class, risk_icon = get_risk_style(
        risk_level
    )

    st.divider()

    st.markdown("## 📊 Security Analysis Report")

    st.caption(
        f"Analysis completed in {processing_time} seconds"
    )


    # --------------------------------------
    # Overall Risk Assessment
    # --------------------------------------

    st.markdown("### Overall Threat Assessment")

    st.markdown(
        f"""
        <div class="risk-panel {risk_class}">
            <div class="risk-title">
                THREAT LEVEL
            </div>
            <div class="risk-value">
                {risk_icon} {risk_level}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------
    # Prediction Metrics
    # --------------------------------------

    st.markdown("### Model Analysis")

    metric1, metric2, metric3 = st.columns(3)

    with metric1:

        text_prediction = str(
            prediction["text"]
        ).split()[0]

        st.metric(
            "Text Prediction",
            text_prediction
        )

    with metric2:

        agreement = prediction["agreement"]

        if agreement is True:
            agreement_text = "Yes"

        elif agreement is False:
            agreement_text = "No"

        else:
            agreement_text = "N/A"

        st.metric(
            "Model Agreement",
            agreement_text
        )

    with metric3:

        url_status = str(
            prediction["url"]
        )

        st.metric(
            "URL Status",
            url_status.split()[0]
        )


    # --------------------------------------
    # Reason
    # --------------------------------------

    st.markdown("### 🧠 Why Was This Result Generated?")

    st.info(str(prediction["reason"]))


    # --------------------------------------
    # Original Message
    # --------------------------------------

    with st.expander("📩 View Analyzed Message"):

        st.code(
            analysis["input"],
            language="text"
        )


    # --------------------------------------
    # Technical Details
    # --------------------------------------

    with st.expander("⚙️ View Technical Model Details"):

        details = prediction["details"]

        if isinstance(details, dict):

            # Text predictions

            if "text_predictions" in details:

                st.markdown("#### Text Model Predictions")

                st.json(
                    details["text_predictions"]
                )


            # Text probabilities

            if "text_probabilities" in details:

                st.markdown("#### Text Model Probabilities")

                st.json(
                    details["text_probabilities"]
                )


            # URL prediction

            if "url_prediction" in details:

                st.markdown("#### URL Model Prediction")

                st.write(
                    details["url_prediction"]
                )


            # URL probability

            if "url_probability" in details:

                st.markdown("#### URL Probability")

                st.write(
                    details["url_probability"]
                )


            # Extracted URL

            if "extracted_url" in details:

                st.markdown("#### Extracted URL")

                st.write(
                    details["extracted_url"] or "No URL detected"
                )


            # Cleaned text

            if "cleaned_text" in details:

                st.markdown("#### Processed Text")

                st.write(
                    details["cleaned_text"]
                )


        else:

            st.json(details)


    # --------------------------------------
    # Complete Prediction Output
    # --------------------------------------

    with st.expander("📄 View Complete Prediction Output"):

        st.json(result)


# ==========================================================
# 12. RECENT ANALYSIS HISTORY
# ==========================================================

if st.session_state.analysis_history:

    st.divider()

    st.markdown("## 📈 Recent Analysis Activity")

    recent_history = st.session_state.analysis_history[-5:]

    for index, item in enumerate(
        reversed(recent_history),
        start=1
    ):

        with st.container(border=True):

            col1, col2 = st.columns([4, 1])

            with col1:

                st.write(
                    f"**{index}. {item['message']}**"
                )

                st.caption(
                    f"Risk: {item['risk']}"
                )

            with col2:

                st.caption(
                    f"{item['time']} sec"
                )


# ==========================================================
# 13. FOOTER
# ==========================================================

st.divider()

st.markdown(
    '<div class="footer-text">'
    '🛡️ MessageGuard AI | Intelligent Threat Detection'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="footer-text">'
    'Built with Python, Streamlit & Machine Learning'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="footer-text">'
    '© 2026 MessageGuard AI | Educational Purpose'
    '</div>',
    unsafe_allow_html=True
)
