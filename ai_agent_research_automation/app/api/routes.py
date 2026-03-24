from flask import Blueprint, request, jsonify
from app.agent.agent import create_agent

api = Blueprint("api", __name__)
agent = create_agent()

@api.route("/query", methods=["POST"])
def query():
    user_input = request.json.get("query")
    response = agent.invoke({"input": user_input})
    return jsonify({"response": response["output"]})