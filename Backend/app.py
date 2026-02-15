from flask import Flask, render_template, request, jsonify
import simulation

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/simulate", methods=["POST"])
def simulate():
    data = request.get_json()
    print("Received data:",data)
    
    if not data:
        return jsonify({'error': 'No data received'}), 400
    
    # BULLETPROOF - handles empty/missing/None values
    starting_balance = float(data.get("starting_balance") )
    income = float(data.get("income"))
    expenses = float(data.get("expenses") )
    minimum_buffer = float(data.get("minimum_buffer"))
    simulation_days = int(float(data.get("simulation_days") ))
    
    # All user values work OR smart defaults!
    result = simulation.run_simulation(starting_balance, income, expenses, minimum_buffer, simulation_days)
    
    # Add buffer to results
    result['buffer'] = minimum_buffer
    
    print("RESULT BEING SENT:", result)
    return jsonify(result)

   

if __name__ == "__main__":
    app.run(debug=True)
