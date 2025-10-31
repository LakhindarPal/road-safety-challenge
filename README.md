# 🚦 Road Accident Risk Prediction — Streamlit App

[![Streamlit](https://img.shields.io/badge/Made%20with-Streamlit-blue)](https://streamlit.io/)
[![Kaggle Notebook](https://img.shields.io/badge/View%20on-Kaggle-orange)](https://www.kaggle.com/code/lakhindarpal/predicting-road-accident-risk)
[![Challenge](https://img.shields.io/badge/Stack%20Overflow-Challenge%20%2310-blueviolet)](https://stackoverflow.com/beta/challenges/79780240/challenge-10-road-safety-challenge-joint-with-kaggle)

## 🎯 Overview

This project predicts the **risk of road accidents** using machine learning models trained on the [Playground Series S5E10](https://www.kaggle.com/competitions/playground-series-s5e10/) dataset.  
It was built as part of **Code Challenge #10: Road Safety Challenge (joint with Kaggle)** on Stack Overflow.

The app is live here:  
👉 **[road-safety-challenge.streamlit.app](https://road-safety-challenge.streamlit.app/)**

---

## 🧠 Model & Data

The dataset provides various features describing road, environment, and weather conditions.  
The model learns patterns that contribute to higher or lower accident risk.

You can explore the complete training process and analysis in this Kaggle notebook:  
🔗 [Predicting Road Accident Risk — Kaggle Notebook](https://www.kaggle.com/code/lakhindarpal/predicting-road-accident-risk)

**Key steps:**

- Data preprocessing and feature engineering
- Model training using LightGBM / XGBoost
- Cross-validation and evaluation
- Saving trained artifacts for inference in Streamlit

---

## 🌐 Live Demo

Try the app here:  
**[https://road-safety-challenge.streamlit.app/](https://road-safety-challenge.streamlit.app/)**

**App features:**

- Interactive input for road, weather, and lighting conditions
- Real-time prediction of accident risk (%)
- Simple, responsive layout built with Streamlit
- Optional explanations of risk factors (if implemented)

---

## 🚀 Run Locally

1. Clone this repository:

   ```bash
   git clone https://github.com/<your-username>/road-safety-challenge.git
   cd road-safety-challenge
   ```

2. (Optional) Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

5. Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## ⚙️ Example Inputs

| Feature     | Example Value |
| ----------- | ------------- |
| Road Type   | Urban         |
| Speed Limit | 60 km/h       |
| Curvature   | 0.3           |
| Weather     | Rainy         |
| Lighting    | Night         |
| Public Road | Yes           |

---

## 🔍 Insights & Future Work

- Accident risk increases on curved roads at night with poor weather.
- Better lighting and moderate speed limits lower predicted risk.
- Future updates may include:

  - Feature importance visualization
  - Map-based accident simulation
  - Model explainability with SHAP

---

## 🙏 Acknowledgements

- [Kaggle Playground Series S5E10](https://www.kaggle.com/competitions/playground-series-s5e10/) for the dataset
- [Stack Overflow Challenge #10](https://stackoverflow.com/beta/challenges/79780240/challenge-10-road-safety-challenge-joint-with-kaggle) for the inspiration
- Libraries used: `streamlit`, `pandas`, `numpy`, `scikit-learn`, `catboost`, `joblib`

---

**Author:** [Lakhindar Pal](https://www.kaggle.com/lakhindarpal)
🌐 [Live App](https://road-safety-challenge.streamlit.app/) | 📘 [Notebook](https://www.kaggle.com/code/lakhindarpal/predicting-road-accident-risk)

---
