import streamlit as st
import pandas as pd
import random
import joblib


# Load model
@st.cache_resource
def load_model():
    data = joblib.load("cat_model.pkl")
    return joblib.load("cat_model.pkl")


model = load_model()
cat_features = [
    "road_type",
    "lighting",
    "weather",
    "time_of_day",
]
feature_columns = [
    "road_type",
    "num_lanes",
    "curvature",
    "speed_limit",
    "lighting",
    "weather",
    "road_signs_present",
    "public_road",
    "time_of_day",
    "holiday",
    "school_season",
    "num_reported_accidents",
]

# Options
road_type_options = ["highway", "rural", "urban"]
lighting_options = ["dim", "daylight", "night"]
weather_options = ["foggy", "clear", "rainy"]
time_of_day_options = ["morning", "evening", "afternoon"]
bool_options = [True, False]


# Generate one random scenario
def generate_scenario():
    return {
        "road_type": random.choice(road_type_options),
        "num_lanes": random.randint(1, 4),
        "curvature": round(random.uniform(0.0, 1.0), 2),
        "speed_limit": random.choice([25, 35, 45, 55, 60, 70]),
        "lighting": random.choice(lighting_options),
        "weather": random.choice(weather_options),
        "road_signs_present": random.choice(bool_options),
        "public_road": random.choice(bool_options),
        "time_of_day": random.choice(time_of_day_options),
        "holiday": random.choice(bool_options),
        "school_season": random.choice(bool_options),
        "num_reported_accidents": random.randint(0, 7),
    }


# Streamlit UI
st.title("🚦 Pick the Safer Road: Road Safety Quiz")
st.write(
    "Use your intuition to guess whether each road scenario is **Safe** or **Risky**."
)
st.write("Then see how your guess compares to the model’s prediction!")

# Session state setup
if "questions" not in st.session_state:
    st.session_state.questions = [generate_scenario() for _ in range(5)]
    st.session_state.answers = [None] * 5
    st.session_state.completed = False

# Display Questions
for i, scenario in enumerate(st.session_state.questions):
    st.markdown(f"### 🛣️ Scenario {i+1}")
    st.write(
        f"""
        **Road Type:** {scenario['road_type']}  
        **Lighting:** {scenario['lighting']}  
        **Weather:** {scenario['weather']}  
        **Time of Day:** {scenario['time_of_day']}  
        **Lanes:** {scenario['num_lanes']}  
        **Curvature:** {scenario['curvature']}  
        **Speed Limit:** {scenario['speed_limit']} km/h  
        **Road Signs Present:** {scenario['road_signs_present']}  
        **Public Road:** {scenario['public_road']}  
        **Holiday:** {scenario['holiday']}  
        **School Season:** {scenario['school_season']}  
        **Reported Accidents Nearby:** {scenario['num_reported_accidents']}
        """
    )

    choice = st.radio(
        f"Your guess for Scenario {i+1}:",
        ["Safe", "Risky"],
        key=f"q{i}",
        horizontal=True,
    )
    st.session_state.answers[i] = choice

st.write("---")

# Prediction & Feedback
if st.button("Submit Answers"):
    correct = 0
    st.write("### 🧠 Model Predictions:")

    for i, scenario in enumerate(st.session_state.questions):
        df = pd.DataFrame([scenario])[feature_columns]

        # Ensure proper dtypes
        for col in cat_features:
            df[col] = df[col].astype("category")

        pred = float(model.predict(df)[0])
        predicted_label = "Safe" if pred < 0.5 else "Risky"
        user_choice = st.session_state.answers[i]

        st.markdown(
            f"**Scenario {i+1}:** Model predicts `{predicted_label}` (score: {pred:.3f})"
        )

        if user_choice == predicted_label:
            correct += 1
            st.success(f"✅ Correct! You chose `{user_choice}`.")
        else:
            st.error(f"❌ Wrong! Model predicted `{predicted_label}`.")

    st.subheader(f"🏁 Final Score: {correct}/5")

    if correct == 5:
        st.balloons()
        st.info("Perfect! You really understand the road risks.")
    elif correct >= 3:
        st.success("Nice job! You did well.")
    else:
        st.warning("Keep practicing — road safety isn’t always intuitive!")

    st.session_state.completed = True

# Reset Game
if st.session_state.completed:
    if st.button("Play Again"):
        st.session_state.questions = [generate_scenario() for _ in range(5)]
        st.session_state.answers = [None] * 5
        st.session_state.completed = False
        st.rerun()

st.markdown("---")
