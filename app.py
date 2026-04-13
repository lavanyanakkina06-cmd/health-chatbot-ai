from flask import Flask, render_template, request, jsonify
from nlp_engine import NLPEngine

app = Flask(__name__)
nlp = NLPEngine("knowledge_base.json")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")
    if not user_input or user_input.strip() == "":
        return jsonify({"response": "Please enter a valid query.", "type": "error"})
    
    # Process through the NLP engine
    response_data = nlp.process_query(user_input)
    
    return jsonify(response_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
