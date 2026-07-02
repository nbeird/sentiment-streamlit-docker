import streamlit as st
import joblib


st.title("Movie Review Sentiment Analyzer")

st.write(
    "This app uses a machine learning model trained on IMDB movie reviews "
    "to predict whether a review is positive or negative."
)


@st.cache_data
def load_model():
    model = joblib.load("model.pkl")
    return model


model = load_model()

user_text = st.text_area("Enter a movie review to analyze:")

if st.button("Analyze"):
    if user_text.strip() == "":
        st.warning("Please enter a movie review before analyzing.")
    else:
        prediction = model.predict([user_text])[0]
        probabilities = model.predict_proba([user_text])[0]

        class_labels = model.classes_
        probability_dict = dict(zip(class_labels, probabilities))

        predicted_probability = probability_dict[prediction]

        if prediction == "positive":
            st.success(f"Predicted Sentiment: Positive")
        else:
            st.error(f"Predicted Sentiment: Negative")

        st.subheader("Prediction Probability")
        st.write(f"Confidence: {predicted_probability:.2%}")

        st.write("Class probabilities:")
        st.write({
            label: f"{probability:.2%}"
            for label, probability in probability_dict.items()
        })