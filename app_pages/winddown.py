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
        <h3 style="text-align:center; color:#171223;">
            Inhale slowly... hold gently... exhale completely...
        </h3>
        """,
        unsafe_allow_html=True
    )


def breathing_pattern(stress_level):
    if stress_level <= 3:
        return "Box Breathing: 4 seconds inhale → 4 hold → 4 exhale → 4 hold"
    if stress_level <= 6:
        return "4-7-8 Breathing: 4 seconds inhale → 7 hold → 8 exhale"
    return "Physiological Sigh: double inhale through nose → long slow exhale"


def stress_analysis(stress_level, stress_type):
    if stress_level <= 3:
        return {
            "title": "🌤️ Light Stress",
            "summary": "Your stress is low, but your mind still needs a small reset to stay balanced.",
            "meaning": "This usually means you are aware of your emotions early. A small pause can prevent stress from growing.",
            "color": "#e9fff8"
        }

    if stress_level <= 6:
        return {
            "title": "🌧️ Moderate Stress",
            "summary": "Your stress is noticeable. Your mind and body are asking for a real break.",
            "meaning": "This usually happens when responsibilities, thoughts, and emotions start overlapping.",
            "color": "#fff9df"
        }

    return {
        "title": "⛈️ High Stress",
        "summary": "Your stress level is high. You need calm, softness, and fewer demands right now.",
        "meaning": "This may happen when your nervous system feels overloaded. The goal is not to solve everything, only to feel safer first.",
        "color": "#ffe8f4"
    }


def relief_suggestions(stress_level, stress_type):
    if stress_level <= 3:
        return {
            "food": [
                "Drink water or warm lemon water.",
                "Eat a light fruit like banana, apple, or orange.",
                "Have curd, nuts, or a simple healthy snack."
            ],
            "hobby": [
                "Listen to one calm song.",
                "Water a plant or sit near a window.",
                "Do 5 minutes of sketching, journaling, or reading."
            ],
            "exercise": [
                "Do neck and shoulder stretches.",
                "Take a 5-minute slow walk.",
                "Try 10 deep breaths while standing."
            ]
        }

    if stress_level <= 6:
        return {
            "food": [
                "Drink water first, then eat something light.",
                "Choose warm food like dal rice, soup, upma, khichdi, or curd rice.",
                "Avoid too much caffeine or spicy food for now."
            ],
            "hobby": [
                "Play calming music for 10 minutes.",
                "Write a tiny to-do list with only 3 tasks.",
                "Watch something peaceful, not overstimulating."
            ],
            "exercise": [
                "Take a 10-minute walk.",
                "Do slow stretching for back, neck, and shoulders.",
                "Try 4-7-8 breathing for 3 rounds."
            ]
        }

    return {
        "food": [
            "Drink water slowly. Do not skip food completely.",
            "Eat a simple comfort meal like curd rice, dal rice, soup, or soft roti.",
            "Avoid energy drinks, excess coffee, and heavy junk food right now."
        ],
        "hobby": [
            "Keep phone away for 15 minutes.",
            "Sit in a quiet place with low light.",
            "Listen to soft music or nature sounds without multitasking."
        ],
        "exercise": [
            "Do physiological sigh breathing for 2 minutes.",
            "Relax jaw, shoulders, hands, and stomach.",
            "Take a slow walk only if you feel physically safe and comfortable."
        ]
    }


def detox_plan(stress_level, stress_type):
    body_plan = []
    mind_plan = []

    if stress_type == "Racing mind":
        body_plan = [
            "Slow your breathing before making decisions.",
            "Move away from your screen for a few minutes.",
            "Drink water and relax your shoulders."
        ]
        mind_plan = [
            "Choose only one thought to handle first.",
            "Do not solve everything at once.",
            "Say: I can return to the rest later."
        ]

    elif stress_type == "Body tension":
        body_plan = [
            "Relax your jaw and forehead.",
            "Drop your shoulders and unclench your hands.",
            "Stretch your neck, back, and legs slowly."
        ]
        mind_plan = [
            "Notice that your body is asking for rest.",
            "Reduce pressure for the next 15 minutes.",
            "Avoid rushing into another task immediately."
        ]

    elif stress_type == "Emotionally drained":
        body_plan = [
            "Eat something simple if you have not eaten.",
            "Sit or lie down in a comfortable position.",
            "Take a warm bath or wash your face."
        ]
        mind_plan = [
            "Do not force motivation right now.",
            "Let yourself be quiet without guilt.",
            "Choose support, softness, and rest."
        ]

    elif stress_type == "Overwhelmed":
        body_plan = [
            "Step away from the place where you feel overloaded.",
            "Take 5 slow breaths.",
            "Drink water and sit upright."
        ]
        mind_plan = [
            "Pick one small task only.",
            "Break it into a 5-minute action.",
            "Postpone non-urgent things."
        ]

    else:
        body_plan = [
            "Choose a quiet space.",
            "Breathe slowly for 2 minutes.",
            "Let your body relax without needing to explain the feeling."
        ]
        mind_plan = [
            "It is okay if you cannot name the emotion.",
            "Focus on comfort, not answers.",
            "Let the feeling pass slowly."
        ]

    return body_plan, mind_plan


def entertainment_suggestions(stress_level):
    if stress_level <= 3:
        return {
            "novels": [
                "The Alchemist — Paulo Coelho",
                "Malgudi Days — R. K. Narayan",
                "Ikigai — Héctor García and Francesc Miralles"
            ],
            "english_songs": [
                "Here Comes the Sun — The Beatles",
                "Count on Me — Bruno Mars",
                "Better Together — Jack Johnson"
            ],
            "telugu_songs": [
                "Neeve — Geetha Govindam",
                "Inkem Inkem Inkem Kaavaale — Geetha Govindam",
                "Samajavaragamana — Ala Vaikunthapurramuloo"
            ],
            "hindi_songs": [
                "Ilahi — Yeh Jawaani Hai Deewani",
                "Shaam — Aisha",
                "Phir Se Ud Chala — Rockstar"
            ]
        }

    if stress_level <= 6:
        return {
            "novels": [
                "The Midnight Library — Matt Haig",
                "Tuesdays with Morrie — Mitch Albom",
                "The Little Prince — Antoine de Saint-Exupéry"
            ],
            "english_songs": [
                "Fix You — Coldplay",
                "Let It Be — The Beatles",
                "Yellow — Coldplay"
            ],
            "telugu_songs": [
                "Yemito — Andala Rakshasi",
                "Oohalu Oorege Gaalanthaa — Sammohanam",
                "Adiga Adiga — Ninnu Kori"
            ],
            "hindi_songs": [
                "Kun Faya Kun — Rockstar",
                "Agar Tum Saath Ho — Tamasha",
                "Kabira — Yeh Jawaani Hai Deewani"
            ]
        }

    return {
        "novels": [
            "The Boy, the Mole, the Fox and the Horse — Charlie Mackesy",
            "Reasons to Stay Alive — Matt Haig",
            "Man's Search for Meaning — Viktor Frankl"
        ],
        "english_songs": [
            "Weightless — Marconi Union",
            "Someone Like You — Adele",
            "The Night We Met — Lord Huron"
        ],
        "telugu_songs": [
            "Chitti — Jathi Ratnalu",
            "Priyathama Priyathama — Majili",
            "Vellipomaakey — Saahasam Swaasaga Saagipo"
        ],
        "hindi_songs": [
            "Channa Mereya — Ae Dil Hai Mushkil",
            "Tera Yaar Hoon Main — Sonu Ke Titu Ki Sweety",
            "Zinda — Bhaag Milkha Bhaag"
        ]
    }


def create_takeaway(name, stress_level, stress_type):
    person = name if name else "You"

    if stress_level <= 3:
        return f"{person}, you noticed stress early. That awareness itself is a powerful form of self-care."

    if stress_level <= 6:
        return f"{person}, you do not need to fix the whole day. One calm step is enough right now."

    return f"{person}, pause gently. You are not weak for feeling overloaded. You deserve a softer moment."


def render_list(items):
    for item in items:
        st.markdown(f"- {item}")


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
        start = st.button("Start my detox →")

    with col2:
        st.subheader("What Stress Detox gives you")
        st.write("🫧 Breathing reset")
        st.write("📊 Stress level analysis")
        st.write("🍲 Food, hobby, and exercise suggestions")
        st.write("🧘 Body + mind detox plan")
        st.write("🎵 Songs and novel suggestions")
        st.write("📈 Save session history")

    if start:
        st.session_state.active_session = True

    if st.session_state.get("active_session", False):
        st.markdown("---")
        st.header("🫧 Your Stress Detox Session")

        st.markdown("## 1. Breathe First")
        st.write("Before trying to solve anything, allow your body to feel safe.")
        breathing_animation()
        st.success(breathing_pattern(stress_level))

        st.markdown("## 2. Stress Level Analysis")
        analysis = stress_analysis(stress_level, stress_type)

        st.markdown(
            f"""
            <div class="cocoon-card" style="background:{analysis["color"]};">
                <h3>{analysis["title"]}</h3>
                <p style="font-size:19px;"><b>{analysis["summary"]}</b></p>
                <p>{analysis["meaning"]}</p>
                <p><b>Stress type selected:</b> {stress_type}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("## 3. Relief Suggestions")
        suggestions = relief_suggestions(stress_level, stress_type)

        food_col, hobby_col, exercise_col = st.columns(3)

        with food_col:
            st.markdown(
                """
                <div class="soft-card">
                    <h3>🍲 Food Comfort</h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            render_list(suggestions["food"])

        with hobby_col:
            st.markdown(
                """
                <div class="soft-card">
                    <h3>🎨 Hobby Reset</h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            render_list(suggestions["hobby"])

        with exercise_col:
            st.markdown(
                """
                <div class="soft-card">
                    <h3>🚶 Exercise Relief</h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            render_list(suggestions["exercise"])

        st.markdown("## 4. Body + Mind Detox Plan")
        body_plan, mind_plan = detox_plan(stress_level, stress_type)

        body_col, mind_col = st.columns(2)

        with body_col:
            st.markdown(
                """
                <div class="cocoon-card">
                    <h3>💆 Body Detox</h3>
                    <p>Simple actions to release physical stress.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            render_list(body_plan)

        with mind_col:
            st.markdown(
                """
                <div class="cocoon-card">
                    <h3>🧠 Mind Detox</h3>
                    <p>Simple thoughts to reduce mental pressure.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            render_list(mind_plan)

        st.markdown("## 5. Calm Takeaway + Soft Recommendations")
        takeaway = create_takeaway(name, stress_level, stress_type)
        entertainment = entertainment_suggestions(stress_level)

        st.markdown(
            f"""
            <div class="cocoon-card">
                <h3>🦋 Calm Takeaway</h3>
                <p style="font-size:21px; font-weight:800; color:#7f5af0;">
                    {takeaway}
                </p>
                <p>You gave yourself a pause. That pause can change the direction of your day.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        rec_col1, rec_col2 = st.columns(2)

        with rec_col1:
            st.subheader("📚 Novel Suggestions")
            render_list(entertainment["novels"])

            st.subheader("🎧 English Songs")
            render_list(entertainment["english_songs"])

        with rec_col2:
            st.subheader("🎶 Telugu Songs")
            render_list(entertainment["telugu_songs"])

            st.subheader("🎵 Hindi Songs")
            render_list(entertainment["hindi_songs"])

        st.markdown("## 6. Save Session")

        if st.button("Save this detox session"):
            st.session_state.session_history.append({
                "time": datetime.now().strftime("%H:%M"),
                "stress_level": stress_level,
                "stress_type": stress_type,
                "takeaway": takeaway
            })
            st.success("Stress Detox session saved successfully.")

    if st.session_state.session_history:
        st.markdown("---")
        st.header("📈 Your Stress Detox History")

        df = pd.DataFrame(st.session_state.session_history)
        st.dataframe(df, use_container_width=True)

        fig = px.line(df, x="time", y="stress_level", markers=True, title="Stress Trend")
        st.plotly_chart(fig, use_container_width=True)