from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# store feedbacks in memory (list of dicts)
feedbacks = []

@app.route("/")
def index():
    return render_template("index.html")

# GET feedbacks
@app.route("/api/feedbacks", methods=["GET"])
def get_feedbacks():
    return jsonify(feedbacks)

# POST feedback
@app.route("/api/feedback", methods=["POST"])
def add_feedback():
    data = request.get_json()
    name = data.get("name")
    message = data.get("message")

    if not name or not message:
        return jsonify({"error": "Name and message are required"}), 400

    feedbacks.append({"name": name, "message": message})
    return jsonify({"success": True, "msg": "Feedback submitted!"})

if __name__ == "__main__":
    app.run(debug=True)
