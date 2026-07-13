from flask import Flask, request, jsonify
import re
from urllib.parse import urlparse
import webbrowser
from threading import Timer

app = Flask(__name__)

# -------------------------------
# Simple phishing detection logic
# -------------------------------
def is_phishing(url):
    if not url:
        return True

    try:
        parsed = urlparse(url)
    except Exception:
        return True

    # URL must have scheme and domain
    if not parsed.scheme or not parsed.netloc:
        return True

    # Rule 1: IP address in URL
    ip_regex = r"^\d{1,3}(\.\d{1,3}){3}$"
    if re.match(ip_regex, parsed.hostname or ""):
        return True

    # Rule 2: Too many hyphens
    if url.count("-") > 3:
        return True

    # Rule 3: Suspicious keywords
    bad_words = ["verify", "update", "secure", "free", "bonus", "win", "bank"]
    if any(word in url.lower() for word in bad_words):
        return True

    # Rule 4: HTTP instead of HTTPS
    if parsed.scheme.lower() == "http":
        return True

    return False


# ---------------------
# HTML Page
# ---------------------
html_page = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Phishing URL Detection</title>

<style>
body{
    font-family:Arial,sans-serif;
    background:#d9e9ff;
    text-align:center;
    padding:40px;
}

.box{
    width:450px;
    margin:auto;
    background:white;
    padding:30px;
    border-radius:12px;
    box-shadow:0 0 10px gray;
}

input{
    width:90%;
    padding:10px;
    font-size:16px;
    border-radius:6px;
    border:1px solid #888;
}

button{
    margin-top:15px;
    padding:10px 20px;
    background:#0077ff;
    color:white;
    border:none;
    border-radius:6px;
    cursor:pointer;
    font-size:16px;
}

button:hover{
    background:#005fcc;
}

#result{
    margin-top:20px;
    font-size:22px;
    font-weight:bold;
}
</style>

</head>

<body>

<div class="box">

<h2>🔍 Phishing URL Detection</h2>

<input
type="text"
id="url"
placeholder="Enter website URL (https://example.com)"
>

<br>

<button onclick="checkURL()">Check URL</button>

<p id="result"></p>

</div>

<script>

function checkURL(){

    const url=document.getElementById("url").value.trim();
    const result=document.getElementById("result");

    if(url===""){
        result.style.color="red";
        result.innerHTML="Please enter a URL.";
        return;
    }

    fetch("/check",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            url:url
        })
    })

    .then(response=>response.json())

    .then(data=>{

        if(data.result==="Phishing"){
            result.style.color="red";
        }
        else{
            result.style.color="green";
        }

        result.innerHTML="Result : "+data.result;

    })

    .catch(error=>{

        result.style.color="red";
        result.innerHTML="Server Error.";

    });

}

</script>

</body>
</html>
"""

# ---------------------
# Home Page
# ---------------------
@app.route("/")
def home():
    return html_page


# ---------------------
# API Endpoint
# ---------------------
@app.route("/check", methods=["POST"])
def check():

    data = request.get_json(silent=True)

    if not data or "url" not in data:
        return jsonify({"result": "Invalid Input"}), 400

    url = data["url"].strip()

    if is_phishing(url):
        result = "Phishing"
    else:
        result = "Safe"

    return jsonify({"result": result})


# ---------------------
# Open Browser Automatically
# ---------------------
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


# ---------------------
# Run Flask App
# ---------------------
if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
