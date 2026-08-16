from flask import Flask, render_template, request
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

app = Flask(__name__)

# Same sample dataset as the original program
data = {
    "Age": [22, 25, 28, 30, 35, 40, 45, 50, 55, 60,
            23, 27, 32, 38, 42, 48, 52, 58, 62, 29],

    "Annual_Income": [25000, 30000, 35000, 40000, 50000, 60000,
                      70000, 80000, 90000, 100000, 28000, 36000,
                      45000, 55000, 65000, 75000, 85000, 95000,
                      110000, 42000],

    "Purchased": [0, 0, 0, 0, 1, 1, 1, 1, 1, 1,
                  0, 0, 0, 1, 1, 1, 1, 1, 1, 0]
}

df = pd.DataFrame(data)

X = df[["Age", "Annual_Income"]]
y = df["Purchased"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    values = {
        "age": "35",
        "income": "60000"
    }

    if request.method == "POST":
        values["age"] = request.form.get("age", "")
        values["income"] = request.form.get("income", "")

        try:
            age = float(values["age"])
            income = float(values["income"])

            customer = pd.DataFrame({
                "Age": [age],
                "Annual_Income": [income]
            })

            prediction = int(model.predict(customer)[0])

        except (ValueError, TypeError):
            error = "Please enter valid numbers."

    return render_template(
        "index.html",
        prediction=prediction,
        error=error,
        values=values,
        accuracy=accuracy
    )


if __name__ == "__main__":
    app.run(debug=True)
