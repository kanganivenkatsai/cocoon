import streamlit as st
from datetime import datetime
import plotly.express as px
import pandas as pd


def breathing_animation():
    st.markdown(
        """
        <div class="breath-wrapper">
            <div class="breath-circle"></div>
        </div>
        <h3 style="text-align:center;">Inhale slowly... hold... exhale gently...</h3>
        """,
        unsafe_allow_html=True
    )


def get_release_activity(stress_type):
    if stress_type == "Racing mind":
        return st.text_area("Brain dump: write everything running in your mind.")
    if stress_type == "Body tension":
        st.info("Relax your jaw, drop your shoulders, loosen your hands, and take one slow breath.")
        return st.text_area("Where do you feel tension in your body?")
    if stress_type == "Emotionally drained":
        return st.text_area("What would feel kind to yourself right now?")
    if stress_type == "Overwhelmed":
        return st.text_input("Write only ONE thing that matters today.")
    return st.color_picker("Choose a colour that matches your feeling.")


def create_affirmation(name, stress_type):
    person = name if name else "You"
    affirmations = {
        "Racing mind": f"{person}, your thoughts can slow down. You are safe in this moment.",
        "Body tension": f"{person}, your body is allowed to soften and rest.",
        "Emotionally drained": f"{person}, you do not have to carry everything today.",
        "Overwhelmed": f"{person}, one small step is enough for now.",
        "Can't explain": f"{person}, even unnamed feelings deserve patience and care."
    }
    return affirmations.get(stress_type, f"{person}, you are doing better than you think.")


def render():
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-title">🫧 Stress Detox</div>
            <div class="hero-subtitle">
                A guided reset to release stress, calm your mind, and help you feel lighter.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Tell Cocoon how you feel")

        default_stress = st.session_state.get("prefill_stress", 5)

        stress_level = st.slider("Stress level", 1, 10, default_stress)
        stress_type = st.radio(
            "Type of stress",
            [
                "Racing mind",
                "Body tension",
                "Emotionally drained",
                "Overwhelmed",
                "Can't explain"
            ]
        )
        time_available = st.selectbox("Time available", ["3 min", "5 min", "10 min"])
        name = st.text_input("Your name optional")
        start = st.button("Start my session →")

    with col2:
        st.subheader("What this session does")
        st.write("✅ Arrive into the present")
        st.write("✅ Breathe with a calming visual")
        st.write("✅ Release stress safely")
        st.write("✅ Get a personal affirmation")
        st.write("✅ Save your session history")

    if start:
        st.session_state.active_session = True

    if st.session_state.get("active_session", False):
        st.markdown("---")
        st.header("🫧 Your Cocoon Session")

        st.markdown("### Stage 1: Arrive")
        grounding = st.text_input("Name 3 things you can see right now")

        st.markdown("### Stage 2: Breathe")
        breathing_animation()

        if stress_level <= 3:
            pattern = "Box Breathing: 4 seconds in → 4 hold → 4 out → 4 hold"
        elif stress_level <= 6:
            pattern = "4-7-8 Breathing: 4 in → 7 hold → 8 out"
        else:
            pattern = "Physiological Sigh: double inhale → long slow exhale"

        st.success(pattern)

        st.markdown("### Stage 3: Release")
        release_text = get_release_activity(stress_type)

        st.markdown("### Stage 4: Reflect")
        if release_text:
            st.info(f"Your stress seems connected to: **{stress_type.lower()}**. You gave it space instead of hiding it.")

        st.markdown("### Stage 5: Land")
        affirmation = create_affirmation(name, stress_type)
        st.markdown(
            f"""
            <div class="cocoon-card">
                <h3>🦋 Your affirmation</h3>
                <p style="font-size:20px;">{affirmation}</p>
                <p>You gave yourself a few minutes. That is not small.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("Save this session"):
            st.session_state.session_history.append({
                "time": datetime.now().strftime("%H:%M"),
                "stress_level": stress_level,
                "stress_type": stress_type,
                "affirmation": affirmation
            })
            st.success("Session saved successfully.")

    if st.session_state.session_history:
        st.markdown("---")
        st.header("📈 Your last sessions")

        df = pd.DataFrame(st.session_state.session_history)
        st.dataframe(df, use_container_width=True)

        fig = px.line(df, x="time", y="stress_level", markers=True, title="Stress trend")
        st.plotly_chart(fig, use_container_width=True)