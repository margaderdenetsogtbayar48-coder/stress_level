
import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Stress Level Predictor",
    page_icon="🧠",
    layout="centered"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

h1{
    text-align:center;
    color:#7c3aed;
}

.stButton > button{
    width:100%;
    height:65px;
    font-size:22px;
    font-weight:bold;
    border-radius:15px;
    border:none;
    background:linear-gradient(90deg,#22c55e,#7c3aed);
    color:white;
}

.result-box{
    background:linear-gradient(90deg,#22c55e,#7c3aed);
    padding:25px;
    border-radius:20px;
    color:white;
    text-align:center;
    font-size:30px;
    font-weight:bold;
}

.low{
    background:#dcfce7;
    padding:15px;
    border-radius:12px;
}

.medium{
    background:#fef9c3;
    padding:15px;
    border-radius:12px;
}

.high{
    background:#fed7aa;
    padding:15px;
    border-radius:12px;
}

.veryhigh{
    background:#fecaca;
    padding:15px;
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD MODEL
# -----------------------------
model = joblib.load("Teen_Screen_Usage_model.pkl")

# -----------------------------
# TITLE
# -----------------------------
st.title("🧠 Teen Stress Level Predictor")

st.write(
    "Move the sliders below and click Predict to estimate stress level."
)

# -----------------------------
# INPUTS
# -----------------------------
daily_social_media_hours = st.slider(
    "📱 Daily Social Media Hours",
    0.0, 12.0, 2.0, 0.5
)

sleep_hours = st.slider(
    "😴 Sleep Hours",
    3.0, 12.0, 8.0, 0.5
)

physical_activity = st.slider(
    "🏃 Physical Activity (Hours)",
    0.0, 6.0, 1.0, 0.5
)

screen_time_before_sleep = st.slider(
    "🌙 Screen Time Before Sleep (Hours)",
    0.0, 5.0, 1.0, 0.5
)

academic_performance = st.slider(
    "📚 Academic Performance",
    1, 5, 3
)

# -----------------------------
# PREDICT
# -----------------------------
if st.button("🔮 Predict Stress Level"):

    your_data = pd.DataFrame(
        [[
            daily_social_media_hours,
            sleep_hours,
            physical_activity,
            screen_time_before_sleep,
            academic_performance
        ]],
        columns=[
            "daily_social_media_hours",
            "sleep_hours",
            "physical_activity",
            "screen_time_before_sleep",
            "academic_performance"
        ]
    )

    prediction = float(model.predict(your_data)[0])

    st.markdown(
        f"""
        <div class="result-box">
        🧠 Predicted Stress Level
        <br><br>
        {prediction:.2f} / 10
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # -------------------------
    # INTERPRET RESULT
    # -------------------------
    if prediction <= 3:

        st.markdown(
            """
            <div class="low">
            <h3>🟢 Low Stress</h3>
            Your stress level appears low and healthy.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("""
### 🌱 Recommendations

- Continue maintaining good sleep habits.
- Keep exercising regularly.
- Balance study and free time.
- Spend time with friends and family.
- Stay organized with your schoolwork.
""")

    elif prediction <= 6:

        st.markdown(
            """
            <div class="medium">
            <h3>🟡 Moderate Stress</h3>
            You may be experiencing some stress from school or daily activities.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("""
### 🌱 Recommendations

- Aim for 7–9 hours of sleep.
- Reduce social media before bedtime.
- Take short breaks while studying.
- Exercise for at least 30 minutes daily.
- Listen to calming music or practice relaxation.
""")

    elif prediction <= 8:

        st.markdown(
            """
            <div class="high">
            <h3>🟠 High Stress</h3>
            Your stress level is elevated and may affect focus or mood.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("""
### 🌱 Recommendations

- Create a structured daily schedule.
- Avoid screens before sleeping.
- Improve sleep quality.
- Spend more time outdoors.
- Talk with trusted friends, parents, or teachers.
""")

    else:

        st.markdown(
            """
            <div class="veryhigh">
            <h3>🔴 Very High Stress</h3>
            Your stress level appears very high and should be taken seriously.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("""
### 🌱 Recommendations

- Prioritize sleep and recovery.
- Reduce unnecessary screen time.
- Take regular breaks during the day.
- Reach out to a trusted adult.
- Consider speaking with a school counselor or mental health professional if stress continues.
""")

    with st.expander("📊 View Input Data"):
        st.dataframe(your_data)

