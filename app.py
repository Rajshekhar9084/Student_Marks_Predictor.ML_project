
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

@st.cache_resource
def load_artifacts():
    model = joblib.load("linear_model.pkl")
    scaler = joblib.load("scaler.pkl")
    columns = joblib.load("columns.pkl")
    return model, scaler, columns

model, scaler, columns = load_artifacts()

defaults = {
    "study_hours": 5.0,
    "screen_time": 5.0,
    "sleep_hours": 7.0,
    "physical_activity": 1.0,
    "social_media": 2.0,
    "attendance": 85,
    "previous_marks": 70.0,
    "study_breaks": 3,
    "stress": "Medium"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

def validate_time(key):
    time_keys = [
        "study_hours",
        "screen_time",
        "sleep_hours",
        "physical_activity"
    ]

    other_hours = sum(
        st.session_state[k]
        for k in time_keys if k != key
    )

    available = max(0.0, 24.0 - other_hours)

    if st.session_state[key] > available:
        st.session_state[key] = available

    if st.session_state.social_media > st.session_state.screen_time:
        st.session_state.social_media = st.session_state.screen_time

def validate_social():
    if st.session_state.social_media > st.session_state.screen_time:
        st.session_state.social_media = st.session_state.screen_time

st.markdown("""
<style>
.stApp {
    background-color: #F7F7F2;
    color: #405143;
}

.block-container {
    max-width: 1400px;
    padding: 0.7rem 1.4rem 0.3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: #E8EDE4;
    border: 1px solid #DDE4D8;
    border-radius: 15px;
    padding: 15px 22px;
    margin-bottom: 13px;
}

.hero h1 {
    color: #354D38 !important;
    font-size: 28px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #758071 !important;
    font-size: 12px;
    margin: 4px 0 0;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E3E5DC;
    border-radius: 13px;
    padding: 12px 15px;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.35rem;
}

.section-title {
    color: #405B43;
    font-size: 18px;
    font-weight: 800;
}

.section-caption {
    color: #898B80;
    font-size: 11px;
    margin-bottom: 5px;
}

.section-label {
    color: #A27D5E;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 0.8px;
    margin: 4px 0;
}

div[data-testid="stNumberInput"] label,
div[data-testid="stSelectbox"] label {
    color: #626F61 !important;
    font-size: 11px;
    font-weight: 650;
}

div[data-testid="stNumberInput"] input {
    background: #FAFAF7;
    color: #405143;
    border: 1px solid #DDE1D7;
    border-radius: 7px;
}

div[data-baseweb="select"] > div {
    background: #FAFAF7;
    border-color: #DDE1D7;
    border-radius: 7px;
}

.stButton button {
    background: #58745A;
    color: white;
    border: none;
    border-radius: 8px;
    height: 41px;
    font-weight: 750;
}

.stButton button:hover {
    background: #466249;
    color: white;
    border: none;
}

.result-card {
    background: #EAF0E7;
    border: 1px solid #D9E3D5;
    border-radius: 12px;
    padding: 19px 8px;
    text-align: center;
}

.result-label {
    color: #75846F;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.result-score {
    color: #3D6242;
    font-size: 52px;
    line-height: 1.2;
    font-weight: 850;
}

.result-category {
    color: #657C60;
    font-size: 14px;
    font-weight: 750;
}

.metric-card {
    background: #F8F8F4;
    border: 1px solid #E5E6DE;
    border-radius: 9px;
    text-align: center;
    padding: 11px 2px;
}

.metric-value {
    color: #58745A;
    font-size: 19px;
    font-weight: 800;
}

.metric-label {
    color: #85887C;
    font-size: 9px;
    font-weight: 750;
}

.info-card {
    background: #F7F6F0;
    border-left: 3px solid #B68A66;
    border-radius: 5px;
    padding: 10px;
    color: #77796F;
    font-size: 11px;
}

.stProgress > div > div {
    background: #71886C;
}

hr {
    border-color: #E8E8E0;
    margin: 7px 0;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🎓 Student Performance Predictor</h1>
    <p>📚 Academic background &nbsp; • &nbsp; 🌿 Lifestyle habits &nbsp; • &nbsp; 📊 Machine Learning insights</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.15, 0.85], gap="medium")

with left:
    with st.container(border=True):

        st.markdown(
            '<div class="section-title">📖 Student Profile</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-caption">Enter student details to estimate academic performance.</div>',
            unsafe_allow_html=True
        )

        academic, lifestyle = st.columns(2, gap="medium")

        with academic:
            st.markdown(
                '<div class="section-label">📚 ACADEMIC DETAILS</div>',
                unsafe_allow_html=True
            )

            st.number_input(
                "Daily Study Hours",
                min_value=0.0,
                max_value=12.0,
                step=0.5,
                key="study_hours",
                on_change=validate_time,
                args=("study_hours",)
            )

            st.number_input(
                "Attendance (%)",
                min_value=0,
                max_value=100,
                key="attendance"
            )

            st.number_input(
                "Previous Exam Marks",
                min_value=0.0,
                max_value=100.0,
                step=0.5,
                key="previous_marks"
            )

            st.number_input(
                "Study Breaks Per Day",
                min_value=0,
                max_value=10,
                key="study_breaks"
            )

            st.selectbox(
                "Stress Level",
                ["Low", "Medium", "High"],
                key="stress"
            )

        with lifestyle:
            st.markdown(
                '<div class="section-label">🌿 LIFESTYLE DETAILS</div>',
                unsafe_allow_html=True
            )

            st.number_input(
                "Sleep Hours",
                min_value=0.0,
                max_value=12.0,
                step=0.5,
                key="sleep_hours",
                on_change=validate_time,
                args=("sleep_hours",)
            )

            st.number_input(
                "Screen Time Hours",
                min_value=0.0,
                max_value=15.0,
                step=0.5,
                key="screen_time",
                on_change=validate_time,
                args=("screen_time",)
            )

            st.number_input(
                "Physical Activity Hours",
                min_value=0.0,
                max_value=5.0,
                step=0.5,
                key="physical_activity",
                on_change=validate_time,
                args=("physical_activity",)
            )

            st.number_input(
                "Social Media Hours",
                min_value=0.0,
                max_value=min(10.0, st.session_state.screen_time),
                step=0.5,
                key="social_media",
                on_change=validate_social
            )

        total_hours = (
            st.session_state.study_hours
            + st.session_state.screen_time
            + st.session_state.sleep_hours
            + st.session_state.physical_activity
        )

        remaining_hours = max(0.0, 24.0 - total_hours)

        st.markdown("---")

        t1, t2 = st.columns(2)

        with t1:
            st.markdown("**⏰ Daily Time Allocation**")

        with t2:
            st.markdown(
                f"<div style='text-align:right;color:#58745A;font-weight:750'>{total_hours:.1f} / 24 hrs</div>",
                unsafe_allow_html=True
            )

        st.progress(min(total_hours / 24, 1.0))

        st.caption(
            f"{remaining_hours:.1f} hours remaining. Social media is included in screen time."
        )

        predict_clicked = st.button(
            "📊 Generate Performance Prediction",
            use_container_width=True
        )

with right:
    with st.container(border=True):

        st.markdown(
            '<div class="section-title">📈 Performance Report</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-caption">Your estimated academic performance.</div>',
            unsafe_allow_html=True
        )

        if "prediction_result" in st.session_state:

            prediction = st.session_state.prediction_result

            if prediction >= 80:
                category = "🌟 Excellent Performance"
            elif prediction >= 65:
                category = "🌱 Good Performance"
            elif prediction >= 50:
                category = "📘 Average Performance"
            else:
                category = "📌 Needs Improvement"

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">PREDICTED FINAL MARKS</div>
                <div class="result-score">{prediction:.1f}<span style="font-size:17px"> / 100</span></div>
                <div class="result-category">{category}</div>
            </div>
            """, unsafe_allow_html=True)

            previous = st.session_state.previous_marks
            difference = prediction - previous

            st.markdown("<br>", unsafe_allow_html=True)

            m1, m2, m3 = st.columns(3)

            with m1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{previous:.1f}</div>
                    <div class="metric-label">📖 PREVIOUS</div>
                </div>
                """, unsafe_allow_html=True)

            with m2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{prediction:.1f}</div>
                    <div class="metric-label">🎯 PREDICTED</div>
                </div>
                """, unsafe_allow_html=True)

            with m3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{difference:+.1f}</div>
                    <div class="metric-label">📊 DIFFERENCE</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("**🎯 Predicted Score**")
            st.progress(prediction / 100)

        else:
            st.markdown("""
            <div class="result-card">
                <div class="result-label">PREDICTED FINAL MARKS</div>
                <div class="result-score">--<span style="font-size:17px"> / 100</span></div>
                <div class="result-category">Waiting for student details</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            st.markdown("""
            <div class="info-card">
                📌 Your predicted marks, performance category and comparison with previous marks will appear here.
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("**⚙️ MODEL INFORMATION**")

        m1, m2 = st.columns(2)

        with m1:
            st.markdown("**Algorithm**")
            st.caption("Linear Regression")

        with m2:
            st.markdown("**Test R² Score**")
            st.caption("64.5%")

        st.markdown("""
        <div class="info-card">
            ℹ️ Educational project using a synthetic dataset. Predictions are estimates, not guaranteed exam results.
        </div>
        """, unsafe_allow_html=True)

if predict_clicked:

    input_data = pd.DataFrame([{
        "Study_Hours": st.session_state.study_hours,
        "Screen_Time": st.session_state.screen_time,
        "Sleep_Hours": st.session_state.sleep_hours,
        "Physical_Activity": st.session_state.physical_activity,
        "Attendance": st.session_state.attendance,
        "Stress_Level": {
            "High": 0,
            "Low": 1,
            "Medium": 2
        }[st.session_state.stress],
        "Social_Media_Hours": st.session_state.social_media,
        "Study_Breaks": st.session_state.study_breaks,
        "Previous_Marks": st.session_state.previous_marks
    }])

    input_data = input_data.reindex(
        columns=columns,
        fill_value=0
    )

    scaled_input = scaler.transform(input_data)

    prediction = float(model.predict(scaled_input)[0])
    prediction = max(0.0, min(100.0, prediction))

    st.session_state.prediction_result = prediction
    st.rerun()

st.markdown("""
<div style="text-align:center;color:#929487;font-size:10px;padding:4px">
    Student Performance Predictor · Linear Regression · Synthetic Dataset
</div>
""", unsafe_allow_html=True)
