import os
import requests
from flask import Flask

# Variable declaration and initialization
app = Flask(__name__)

# Function to fetch and process status safely
def get_system_status():
    target_url = os.environ.get("CONFIG_URL", "https://github.com")
    
    # Crucial: All the logic must be tabbed inside the function scope
    try:
        response = requests.get(target_url, timeout=5)
        if response.status_code == 200:
            return "Active / operational"
        else:
            return f"Maintenance Mode (status: {response.status_code})"
    except Exception as error:
        return f"System offline (Error: {error})"

# Interface Layer Route Mapping
@app.route("/")
def dashboard():
    current_status = get_system_status()
    company = os.environ.get("COMPANY_NAME", "DXC_Technology")

    # Crucial: The template return must be tabbed inside the function scope
    return f"""
    <h1>{company} Operation Center</h1>
    <p>Current status: <b>{current_status}</b></p>
    """

if __name__ == "__main__":
    # Custom engineering port mapping
    app.run(host="0.0.0.0", port=2000)
