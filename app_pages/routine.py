import streamlit as st
from datetime import datetime, timedelta
from components.metrics import calculate_metrics


def add_minutes(time_value, minutes):
    base = datetime.combine(datetime.today(), time_value)
    return (base + timedelta(minutes=minutes)).strftime("%I:%M %p")


def workout_plan(goal, activity):
    if goal == "Lose weight":
        return "30 minutes brisk walking + 10 minutes core exercises."
    if goal == "Gain muscle":
        return "45 minutes resistance training: push, pull, legs rotation."
    if goal == "Improve energy":
        return "20 minutes yoga + 10 minutes breathing."
    if goal == "Better sleep":
        return "Evening walk for 20 minutes. Avoid intense workout after 7 PM."
    if goal == "Reduce stress":
        return "Calm yoga, nature walk, or light stretching."
    return "30 minutes balanced movement: walk, stretch, and mobility."


def meal_plan(goal, food_pref):
    food_text = ", ".join(food_pref) if food_pref else "balanced food"

    if goal == "Lose weight":
        return f"High-protein {food_text} meal with vegetables, dal/eggs/chicken/paneer, and limited rice."
    if goal == "Gain muscle":
        return f"Protein-rich {food_text} meal with rice/roti, dal, paneer/eggs/chicken, curd, and nuts."
    if goal == "Better sleep":
        return f"Light {food_text} meal: khichdi, curd rice, soup, or soft roti with vegetables."
    return f"Balanced {food_text} meal with carbs, protein, vegetables, and healthy fats."


def render():
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-title">🌿 My Daily Health Routine</div>
            <div class="hero-subtitle">
                A personalized full-day plan for food, movement, hydration, sleep, and calm.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("routine_form"):
        st.subheader("Build your personal routine")

        with st.expander("A. Body Stats", expanded=True):
            col1, col2, col3 = st.columns(3)
            with col1:
                age = st.number_input("Age", min_value=10, max_value=100, value=20)
            with col2:
                sex = st.selectbox("Biological sex", ["Male", "Female", "Other"])
            with col3:
                height = st.number_input("Height in cm", min_value=100, max_value=230, value=170)

            weight = st.number_input("Weight in kg", min_value=30, max_value=200, value=70)
            conditions = st.multiselect(
                "Medical conditions",
                ["None", "Diabetes", "Hypertension", "PCOS", "Thyroid", "Other"],
                default=["None"]
            )

        with st.expander("B. Lifestyle", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                wake_time = st.time_input("Wake-up time")
                work_type = st.selectbox("Work type", ["Student", "Desk job", "Physical work", "Mixed"])
            with col2:
                sleep_time = st.time_input("Target sleep time")
                activity = st.selectbox(
                    "Activity level",
                    ["Sedentary", "Lightly active", "Moderately active", "Very active"]
                )

        with st.expander("C. Health Goals", expanded=True):
            goal = st.selectbox(
                "Primary goal",
                [
                    "Lose weight",
                    "Gain muscle",
                    "Improve energy",
                    "Better sleep",
                    "Reduce stress",
                    "General wellness"
                ]
            )

            meals = st.slider("Meals per day", 2, 5, 3)
            food_pref = st.multiselect(
                "Food preference",
                ["Vegetarian", "Vegan", "Non-veg", "Eggetarian", "Dairy-free", "Gluten-free"]
            )
            water_now = st.selectbox("Current water intake", ["Less than 1L", "1–2L", "2L+ per day"])

        with st.expander("D. Mental & Sleep", expanded=True):
            stress = st.slider("Average daily stress level", 1, 10, 5)
            sleep_quality = st.selectbox("Sleep quality", ["Poor", "Average", "Good"])
            sunlight = st.radio("Do you get morning sunlight?", ["Yes", "No"])
            screen_time = st.selectbox("Screen time before bed", ["None", "<30 min", "30–60 min", "1 hr+"])

        submitted = st.form_submit_button("Generate My Routine →")

    if submitted:
        metrics = calculate_metrics(age, sex, height, weight, activity, goal)

        st.markdown("---")
        st.header("📊 Your Health Metrics")

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("BMI", metrics["bmi"], metrics["bmi_category"])
        c2.metric("Calories", f'{metrics["calories"]} kcal/day')
        c3.metric("Water", f'{metrics["water_ml"]} ml/day')
        c4.metric("Protein", f'{metrics["protein_g"]} g/day')

        st.info(f"Recommended sleep for your age: **{metrics['sleep']}**")

        st.markdown("---")
        st.header("🗓️ Your Personalized Daily Routine")

        breakfast = meal_plan(goal, food_pref)
        lunch = meal_plan(goal, food_pref)
        dinner = meal_plan("Better sleep", food_pref)
        workout = workout_plan(goal, activity)

        st.markdown(
            f"""
            <div class="cocoon-card">
                <h3>🌅 Morning Block</h3>
                <p><b>{add_minutes(wake_time, 0)}</b> — Wake up. Avoid phone for first 10 minutes.</p>
                <p><b>{add_minutes(wake_time, 5)}</b> — Drink 2 glasses of water.</p>
                <p><b>{add_minutes(wake_time, 15)}</b> — Get 5–10 minutes morning sunlight.</p>
                <p><b>{add_minutes(wake_time, 30)}</b> — Light movement or stretching.</p>
                <p><b>{add_minutes(wake_time, 60)}</b> — Breakfast: {breakfast}</p>
            </div>

            <div class="cocoon-card">
                <h3>☀️ Mid-Morning Block</h3>
                <p>Drink one glass of water.</p>
                <p>If you selected {meals} meals, include a fruit, nuts, curd, or boiled eggs as a snack.</p>
                <p>For {work_type}, take a 2-minute posture break every 45 minutes.</p>
            </div>

            <div class="cocoon-card">
                <h3>🍽️ Lunch Block</h3>
                <p>{lunch}</p>
                <p>Take a 10-minute slow walk after lunch.</p>
                <p>If stress is high, avoid eating while scrolling your phone.</p>
            </div>

            <div class="cocoon-card">
                <h3>🌤️ Afternoon Block</h3>
                <p>Energy dip solution: drink water, stretch, and take 5 slow breaths.</p>
                <p>Current water habit: {water_now}. Try to move closer to your target.</p>
                <p>Focus window: choose one important task and work for 25 minutes.</p>
            </div>

            <div class="cocoon-card">
                <h3>🏋️ Exercise Block</h3>
                <p>{workout}</p>
                <p>Activity level selected: {activity}</p>
            </div>

            <div class="cocoon-card">
                <h3>🌙 Evening Block</h3>
                <p>Dinner: {dinner}</p>
                <p>Screen time before bed: {screen_time}. Reduce brightness and stop screens slowly.</p>
                <p>Sleep quality: {sleep_quality}. Keep your room cool and quiet.</p>
                <p>Medical notes selected: {", ".join(conditions)}</p>
            </div>

            <div class="cocoon-card">
                <h3>😴 Sleep Target</h3>
                <p>Target sleep time: <b>{sleep_time.strftime("%I:%M %p")}</b></p>
                <p>Your body needs consistency more than perfection.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if stress > 5:
            st.warning("Your stress level is high. Use Stress Detox tonight before sleeping.")

        if st.button("🫧 Start tonight's Stress Detox"):
            st.session_state.prefill_stress = stress
            st.success("Now go to the sidebar and open Stress Detox. Your stress level will be pre-filled.")