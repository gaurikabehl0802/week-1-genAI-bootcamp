from flask import Flask, render_template, request
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

app = Flask(__name__)

# Store chat history
chat_history = []

@app.route("/", methods=["GET", "POST"])
def home():

    response_text = ""

    if request.method == "POST":

        feature = request.form.get("feature")
        user_input = request.form.get("user_input")

        # Handle empty input
        if not user_input or not user_input.strip():

            response_text = "Please enter some text."

            return render_template(
                "index.html",
                response=response_text,
                history=chat_history
            )

        # Custom prompts
        prompts = {
            "explain":
                f"Explain the following concept in simple terms:\n\n{user_input}",

            "summarize":
                f"Summarize the following text in concise points:\n\n{user_input}",

            "quiz":
                f"Generate 5 quiz questions based on the following topic:\n\n{user_input}"
        }

        prompt = prompts.get(feature, user_input)

        try:
            response = model.generate_content(prompt)
            response_text = response.text

        except Exception as e:
            response_text = f"Error: {str(e)}"

        # Save chat history
        chat_history.append({
            "feature": feature,
            "input": user_input,
            "response": response_text
        })

    return render_template(
        "index.html",
        response=response_text,
        history=chat_history
    )

if __name__ == "__main__":
    app.run(debug=True)