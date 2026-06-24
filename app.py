from flask import Flask, render_template, request
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from pymongo import MongoClient

app = Flask(__name__)

app.config['TEMPLATES_AUTO_RELOAD'] = True

df = pd.read_csv("subject (1).csv")

X = pd.DataFrame(range(len(df)), columns=["TopicIndex"])
y = df["Marks"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["examDB"]
    collection = db["predictions"]
    mongo_connected = True

except:
    mongo_connected = False
    print("MongoDB Connection Failed")


@app.route("/", methods=["GET"])
def home():

    topics = df["Topic"].tolist()

    return render_template(
        "index.html",
        topics=topics,
        prediction=None,
        topic_marks={}
    )


@app.route("/predict", methods=["POST"])
def predict():

    selected_topics = request.form.getlist("selected_topics")

    topics = df["Topic"].tolist()

    topic_marks = {}
    total_marks = 0

    if not selected_topics:

        return render_template(
            "index.html",
            topics=topics,
            prediction=0,
            topic_marks={},
            error="Please select at least one topic"
        )

    for topic in selected_topics:

        filtered = df[df["Topic"] == topic]

        if filtered.empty:
            continue

        idx = filtered.index[0]

        input_data = pd.DataFrame(
            [[idx]],
            columns=["TopicIndex"]
        )

        predicted = model.predict(input_data)[0]

        predicted = int(predicted)

        topic_marks[topic] = predicted

        total_marks += predicted

    total_marks = min(total_marks, 100)

    if mongo_connected:

        collection.insert_one({
            "selected_topics": selected_topics,
            "topic_marks": topic_marks,
            "total_marks": total_marks
        })

    return render_template(
        "index.html",
        topics=topics,
        prediction=total_marks,
        topic_marks=topic_marks
    )


if __name__ == "__main__":
    app.run(debug=True)