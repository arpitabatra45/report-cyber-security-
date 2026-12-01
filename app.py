from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_url(url):
    score = 0
    reasons = []

    if not url.startswith("https"):
        score += 2
        reasons.append("No HTTPS - Not Secure")
    
    if len(url) > 75:
        score += 1
        reasons.append("URL is too long")
    
    if "@" in url:
        score += 2
        reasons.append("Contains @ symbol")
    
    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 2
        reasons.append("Contains IP Address")
    
    # Fake words check
    fake_words = ["login", "free", "offer", "verify", "secure"]
    for word in fake_words:
        if word in url.lower() and "google" not in url.lower():
            if url.count(word) > 0:
                score += 1
                break
    
    if "-" in url and url.count("-") > 2:
        score += 1
        reasons.append("Too many hyphens")

    if score >= 3:
        return "PHISHING - UNSAFE ❌", reasons, score
    elif score >= 1:
        return "SUSPICIOUS ⚠️", reasons, score
    else:
        return "SAFE ✅", reasons, score

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    reasons = []
    url = ""
    if request.method == "POST":
        url = request.form.get("url")
        result, reasons, score = check_url(url)
    return render_template("index.html", result=result, reasons=reasons, url=url)

if __name__ == "__main__":
    app.run(debug=True)