import streamlit as st
import pandas as pd
import random
import joblib


# Load saved CatBoost model
@st.cache_resource
def load_model():
    return joblib.load("cat_model.pkl")


model = load_model()


# Feature options
road_type_options = ["highway", "rural", "urban"]
lighting_options = ["dim", "daylight", "night"]
weather_options = ["foggy", "clear", "rainy"]
time_of_day_options = ["morning", "evening", "afternoon"]


# Generate random scenario
def generate_scenario():
    return {
        "road_type": random.choice(road_type_options),
        "lighting": random.choice(lighting_options),
        "weather": random.choice(weather_options),
        "time_of_day": random.choice(time_of_day_options),
        "num_lanes": random.randint(1, 4),
        "curvature": round(random.uniform(0.0, 1.0), 2),
        "speed_limit": random.choice([25, 35, 45, 55, 60, 70]),
        "num_reported_accidents": random.randint(0, 7),
    }


# App UI
st.title("🚦 Pick the Safer Road: Road Safety Quiz")
st.write(
    "Guess if each road scenario is **Safe** or **Risky** based on the given conditions."
)

# Initialize session
if "questions" not in st.session_state:
    st.session_state.questions = [generate_scenario() for _ in range(5)]
    st.session_state.answers = [None] * 5
    st.session_state.completed = False

# Display questions
for i, scenario in enumerate(st.session_state.questions):
    st.markdown(f"### Question {i+1}")
    st.write(
        f"""
    **Road Type:** {scenario['road_type']}  
    **Lighting:** {scenario['lighting']}  
    **Weather:** {scenario['weather']}  
    **Time of Day:** {scenario['time_of_day']}  
    **Lanes:** {scenario['num_lanes']}  
    **Curvature:** {scenario['curvature']}  
    **Speed Limit:** {scenario['speed_limit']} km/h  
    **Reported Accidents Nearby:** {scenario['num_reported_accidents']}
    """
    )

    choice = st.radio(f"Your guess for Scenario {i+1}:", ["Safe", "Risky"], key=f"q{i}")
    st.session_state.answers[i] = choice

st.write("---")


# Predict and score
if st.button("Submit Answers"):
    correct = 0

    for i, scenario in enumerate(st.session_state.questions):
        df = pd.DataFrame([scenario])
        pred = float(model.predict(df)[0])
        predicted_label = "Safe" if pred < 0.5 else "Risky"
        user_choice = st.session_state.answers[i]

        st.markdown(f"**Scenario {i+1}:** Predicted `{predicted_label}` ({pred:.3f})")

        if user_choice == predicted_label:
            correct += 1
            st.success(f"✅ Correct! You chose `{user_choice}`.")
        else:
            st.error(f"❌ Wrong! Model predicted `{predicted_label}`.")

    st.subheader(f"🏁 Your Final Score: {correct}/5")
    if correct == 5:
        st.balloons()
    elif correct >= 3:
        st.info("Nice job! You understand road risk well.")
    else:
        st.warning("Keep practicing — the roads can be tricky!")

    st.session_state.completed = True


# Reset button
if st.session_state.completed:
    if st.button("Play Again"):
        st.session_state.questions = [generate_scenario() for _ in range(5)]
        st.session_state.answers = [None] * 5
        st.session_state.completed = False
        st.experimental_rerun()

st.markdown("---")
