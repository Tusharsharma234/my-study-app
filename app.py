from flask import Flask, render_template, request
history = []

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    if request.method == "POST":
        question = request.form.get("question")

        if question:
            history.insert(0, question)
            if len(history) > 5:
                history.pop()

        if "forecast" in question.lower():
            answer = (
                "Traditional forecasting methods often rely on manual calculations "
                "and assumptions. With more data and computing power, "
                "machine learning techniques are widely used for forecasting."
            )
        else:
            answer = "This is a smart AI demo response."

    return render_template(
        "index.html",
        answer=answer,
        history=history
    )


if __name__ == "__main__":
    app.run(debug=True)
