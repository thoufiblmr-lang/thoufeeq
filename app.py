from flask import Flask, render_template, request, jsonify
from grid_simulator import simulator
from database import init_db, get_recent_history, get_all_incidents

app = Flask(__name__)

# Initialize database on startup
init_db()

@app.route("/")
def home():
    """Renders the main dashboard interface."""
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    """API endpoint for chatbot commands."""
    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"response": "Empty message."})
    
    bot_reply = simulator.process_nlp_command(user_message)
    return jsonify({"response": bot_reply})

@app.route("/api/metrics", methods=["GET"])
def get_metrics():
    """API endpoint for real-time telemetry."""
    return jsonify({
        "status": simulator.get_grid_status(),
        "weather": simulator.current_weather,
        "active_load": round(simulator.current_load, 1),
        "forecast_load": round(simulator.forecast_load, 1),
        "renewables": round(simulator.get_total_renewables(), 1),
    })

@app.route("/api/history", methods=["GET"])
def get_history():
    """API endpoint for historical trend data from SQLite."""
    history = get_recent_history(24)
    # Format for chart: [[hour, load, renewables], ...]
    return jsonify(history)

@app.route("/api/incidents", methods=["GET"])
def get_incidents():
    """API endpoint for recent incident logs."""
    incidents = get_all_incidents(10)
    return jsonify(incidents)

@app.route("/api/sectors", methods=["GET"])
def get_sectors():
    """API endpoint for detailed sector-wise status."""
    return jsonify(simulator.sectors)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
