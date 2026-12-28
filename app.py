from flask import Flask, render_template, request

app = Flask(__name__)
CORRECT_ANSWERS = {
    'question1': ['Doomsday'],
    'question2': ['A Good Girls Guide to Murder'],
    'question3': ['Love And Thunder'],
    'question4': ['Riri Williams'],
    'ironman': ['With a box of scraps']
}
@app.route("/")
def home():
    return render_template("quiz.html")

@app.route("/grade", methods=["POST"])
def grade():
    username = request.form.get("username", "Friend")
    score = 0

    for key, correct_answer in CORRECT_ANSWERS.items():
        user_answer = request.form.get(key, "").lower().strip()
        if user_answer == correct_answer:
            score += 1

    return render_template("result.html", username=username, score=score)

if __name__ == "__main__":
    app.run()