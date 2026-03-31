import joblib

# Load the model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

while True:
    message = input("Enter a message (q to quit): ")

    if message.lower() == "q":
        break

    message_vector = vectorizer.transform([message])
    prediction = model.predict(message_vector)

    print("Prediction:", prediction[0])