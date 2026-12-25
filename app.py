
import os
import streamlit as st

from agent import create_assessment


# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="Fitness & Education Tracker",
    page_icon="🎯",
    layout="centered"
)


# -----------------------------
# GROQ API CONFIGURATION
# -----------------------------

try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass


# -----------------------------
# APPLICATION HEADER
# -----------------------------

st.title("🎯 Fitness & Education Tracker")

st.write(
    "An AI-powered assistant for tracking general "
    "fitness goals and educational progress."
)

st.divider()


# -----------------------------
# USER INFORMATION
# -----------------------------

st.header("1. Personal Information")

name = st.text_input("Your Name")

age_range = st.selectbox(
    "Age Range (Optional)",
    [
        "Prefer not to say",
        "Under 18",
        "18-25",
        "26-35",
        "36-45",
        "Above 45"
    ]
)

st.header("2. Education Information")

education = st.selectbox(
    "Education Level",
    [
        "Matric",
        "FSc",
        "Intermediate - Other",
        "Bachelor's",
        "Master's",
        "Other"
    ]
)

education_progress = st.text_area(
    "Describe your educational progress",
    placeholder="Mention your studies, achievements and goals..."
)


# -----------------------------
# FITNESS INFORMATION
# -----------------------------

st.header("3. Fitness Information")

fitness_goal = st.selectbox(
    "Your Fitness Goal",
    [
        "Improve General Fitness",
        "Improve Stamina",
        "Improve Flexibility",
        "Build Healthy Exercise Habits",
        "Maintain Current Fitness"
    ]
)

activity = st.text_area(
    "Describe your current physical activities",
    placeholder="For example: walking, cycling, sports or other activities..."
)

fitness_notes = st.text_area(
    "Additional Information (Optional)",
    placeholder="Describe your personal fitness goals..."
)


# -----------------------------
# GENERATE REPORT
# -----------------------------

st.divider()

if st.button("Generate AI Progress Report", type="primary"):

    if not name.strip():
        st.warning("Please enter your name.")

    elif not education_progress.strip() and not activity.strip():
        st.warning(
            "Please provide some education or fitness progress information."
        )

    elif not os.environ.get("GROQ_API_KEY"):
        st.error(
            "Groq API key is missing. Please configure Streamlit Secrets."
        )

    else:

        user_data = {
            "Name": name,
            "Age Range": age_range,
            "Education": education,
            "Education Progress": education_progress,
            "Fitness Goal": fitness_goal,
            "Physical Activities": activity,
            "Additional Notes": fitness_notes
        }

        with st.spinner("AI is preparing your progress report..."):

            try:
                report = create_assessment(user_data)

                st.success("Your report is ready!")

                st.header("Your AI Progress Report")

                st.markdown(report)

                st.download_button(
                    label="Download Report",
                    data=report,
                    file_name="progress_report.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Something went wrong: {str(e)}")


# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.caption(
    "AI-powered Fitness & Education Progress Tracker. "
    "This application provides general educational guidance, "
    "not medical or recruitment decisions."
)
