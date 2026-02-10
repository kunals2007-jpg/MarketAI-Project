from flask import Flask, render_template, request, jsonify # type: ignore
import os
import requests # type: ignore
from dotenv import load_dotenv # type: ignore

load_dotenv()

app = Flask(__name__)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def call_groq(prompt):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
       "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    print("Groq response:", result)
    text = result["choices"][0]["message"]["content"]
    clean_text = text.replace("*", "")
    return clean_text

        
# ---------------- ROUTES ----------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/campaign")
def campaign_page():
    return render_template("campaign.html")


@app.route("/pitch")
def pitch_page():
    return render_template("pitch.html")


@app.route("/lead")
def lead_page():
    return render_template("lead.html")


# ---------------- API ENDPOINTS ----------------

@app.route("/generate-campaign", methods=["POST"])
def generate_campaign():
    data = request.get_json()

    prompt = f"""
    Create a marketing campaign for:
    Product: {data['product']}
    Audience: {data['audience']}
    Platform: {data['platform']}

    Provide:
    - Campaign objective
    - 5 content ideas
    - 3 ad copies
    - Call-to-action
    """

    response = call_groq(prompt)
    return jsonify({"response": response})


@app.route("/generate-pitch", methods=["POST"])
def generate_pitch():
    data = request.get_json()

    prompt = f"""
    Create a sales pitch for:
    Product: {data['product']}
    Customer: {data['persona']}

    Provide:
    - 30-second pitch
    - Value proposition
    - Differentiators
    - Call-to-action
    """

    response = call_groq(prompt)
    return jsonify({"response": response})


@app.route("/score-lead", methods=["POST"])
def score_lead():
    data = request.get_json()

    prompt = f"""
    Score this lead from 0-100:

    Name: {data['name']}
    Budget: {data['budget']}
    Need: {data['need']}
    Urgency: {data['urgency']}

    Provide:
    - Lead score
    - Reasoning
    - Conversion probability
    """

    response = call_groq(prompt)
    return jsonify({"response": response})


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True, port=5002)

