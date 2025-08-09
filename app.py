from flask import Flask, render_template, request

app = Flask(__name__)

CAREER_MAP = {
    "Technology": ["Science & Technology", "Solving puzzles or coding", "Logical and analytical problems", "Tech office or lab"],
    "Creative Arts": ["Arts & Design", "Painting or designing", "Creative challenges", "Creative studio"],
    "Business": ["Business & Management", "Planning events or leading teams", "Organizing and planning", "Corporate boardroom"],
    "Social Work": ["Social Sciences", "Helping people in need", "Helping people solve personal issues", "Fieldwork or outdoors"]
}

CAREER_SUGGESTIONS = {
    "Technology": ["Software Developer", "Data Scientist", "Cybersecurity Analyst", "AI Engineer"],
    "Creative Arts": ["Graphic Designer", "Animator", "Interior Designer", "Fashion Designer"],
    "Business": ["Business Analyst", "Marketing Manager", "Entrepreneur", "Project Manager"],
    "Social Work": ["Teacher", "Psychologist", "Social Worker", "NGO Manager"]
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

@app.route("/submit", methods=["POST"])
def submit():
    answers = [request.form.get(f'q{i}') for i in range(1, 11)]
    scores = {cat: 0 for cat in CAREER_MAP.keys()}

    for answer in answers:
        for category, keywords in CAREER_MAP.items():
            if answer in keywords:
                scores[category] += 1

    best_category = max(scores, key=scores.get)
    career_list = CAREER_SUGGESTIONS[best_category]

    return render_template("result.html", category=best_category, careers=career_list)

if __name__ == "__main__":
    app.run(debug=True)
