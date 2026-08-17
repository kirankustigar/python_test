import os
import requests
from flask import Flask

# 1. FIXED: Double underscores around name
app = Flask(__name__)

def cloud_health_check():
    # 2. FIXED: Removed the giant broken link and set a clean URL string on a single line
    target_url = os.environ.get("CONFIG_URL", "https://amazon.com")
    
    # 3. NEW: Added browser metadata signatures to bypass the 503 blocking engine
    browser_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    }
    
    # 4. FIXED: Properly tabbed the execution layers to sit inside the function scope
    try:
        response = requests.get(target_url, headers=browser_headers, timeout=5)
        if response.status_code == 200:
            return "Cloud infrastructure is : stable"
        else:
            return f"Cloud warning (HTTP code:{response.status_code})"
    except Exception as error:
        return f"Network Breached failed : {error}"

# 5. FIXED: Shifted route mappings all the way against the left wall
@app.route("/")
def dashboard():
    cloud_status = cloud_health_check()
    company = os.environ.get("COMPANY_NAME", "amazon_website")

    return f"""
    <h1>{company} operation control</h1>
    <p>system gateway status: <b>{cloud_status}</b></p>
    """

# 6. FIXED: Double underscores around name and main
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
