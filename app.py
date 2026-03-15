from flask import Flask,render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Configure API
genai.configure(api_key="AIzaSyDws73Vdb44zCorixzsZzZ-EWovAo2azXo")

model = genai.GenerativeModel("gemini-2.5-flash")

# Function to check if question is eye related
def is_eye_question(user_input):

    classification_prompt = f"""
    You are a classifier.

    Check whether the following question is related to:
    Eye health, vision, eye diseases, eye symptoms, eye treatments, or eye care.

    Reply ONLY with:
    YES
    or
    NO

    Question: {user_input}
    """

    response = model.generate_content(classification_prompt)
    result = response.text.strip().upper()

    return "YES" in result

# Home page route
@app.route("/")
def home():
    return render_template("chatbot.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()
    user_message = data.get("message")

    if not user_message:
        return jsonify({"reply": "Please enter a message."})

    # Step 1: Check if question belongs to eye domain
    if not is_eye_question(user_message):
        return jsonify({
            "reply": "I am trained only for eye-related problems. I do not provide answers for other questions."
        })

    # Step 2: Generate eye-related answer
    eye_prompt = f"""
    You are an Eye Health AI Assistant.

    Rules:
    - Answer ONLY eye-related questions.
    - If the question is not about eyes, say:
      "I am trained only for eye-related problems."

    User Question:
    {user_message}
    """

    response = model.generate_content(eye_prompt)

    return jsonify({
        "reply": response.text
    })


if __name__ == "__main__":
    app.run(debug=True)