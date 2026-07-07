from flask import Flask, render_template, request
from recommendation import recommend
import pandas as pd

app = Flask(__name__)

# Load dataset
data = pd.read_csv("dataset.csv")

@app.route("/")
def home():
    titles = data["title"].tolist()
    return render_template("index.html", titles=titles)

@app.route("/recommend", methods=["POST"])
def recommendation():
    selected_item = request.form.get("item")

    recommendations = recommend(selected_item)

    return render_template(
        "index.html",
        titles=data["title"].tolist(),
        selected_item=selected_item,
        recommendations=recommendations
    )

if __name__ == "__main__":
    app.run(debug=True)