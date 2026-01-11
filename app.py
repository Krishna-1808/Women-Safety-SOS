from flask import Flask, render_template, request, jsonify
from email_alert import send_email_alert

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/send_alert", methods=["POST"])
def send_alert():
    data = request.get_json()
    lat = data.get("latitude")     
    lon = data.get("longitude")

    # Google Maps live location link
    location_link = f"https://www.google.com/maps?q={lat},{lon}"

    parents_emails = ["patelkavy1011@gmail.com"]

    message = f"""
🚨 SOS ALERT 🚨
Your child clicked "I AM NOT SAFE".

📍 Live Location:
{location_link}

Please take action immediately!
"""

    send_email_alert(parents_emails, message)

    return jsonify({"status": "SOS sent with live location!"})

if __name__ == "__main__":
    app.run(debug=True)