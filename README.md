# 🔍 Phishing URL Detection using Flask

A simple web application built with **Python** and **Flask** that detects potentially phishing URLs using rule-based analysis. Users can enter a website URL, and the application classifies it as **Safe** or **Phishing** based on predefined security rules.

---

## 📌 Features

- User-friendly web interface
- Rule-based phishing URL detection
- Detects IP address-based URLs
- Detects suspicious keywords in URLs
- Checks for excessive hyphens
- Identifies insecure HTTP URLs
- Instant results without page refresh
- Automatically opens in the default browser when the application starts

---

## 🛠️ Technologies Used

- Python 3
- Flask
- HTML5
- CSS3
- JavaScript
- Regular Expressions (Regex)
- urllib.parse

---

## 📂 Project Structure

```
Phishing-URL-Detection/
│
├── nandu.py          # Main Flask application
├── README.md         # Project documentation
└── requirements.txt  # Python dependencies (optional)
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Phishing-URL-Detection.git
```

### 2. Navigate to the project folder

```bash
cd Phishing-URL-Detection
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the application

```bash
python nandu.py
```

The browser will automatically open at:

```
http://127.0.0.1:5000
```

---

## 💻 How It Works

1. Enter a website URL.
2. Click the **Check URL** button.
3. The URL is sent to the Flask backend.
4. The backend checks the URL using predefined phishing rules.
5. The application displays the result as:

- ✅ Safe
- ❌ Phishing

---

## 🔍 Detection Rules

The application identifies phishing URLs using the following rules:

- URLs containing an IP address
- URLs with more than three hyphens
- URLs containing suspicious keywords:
  - verify
  - update
  - secure
  - free
  - bonus
  - win
  - bank
- URLs using HTTP instead of HTTPS

---

## 📸 Application Preview

Example:

```
🔍 Phishing URL Detection

----------------------------------
| Enter URL                     |
----------------------------------

[ Check URL ]

Result: Safe
```

---

## ⚠️ Limitations

This project uses a **rule-based approach** for educational purposes.

It may:
- Flag some legitimate websites as phishing.
- Miss sophisticated phishing websites.

For better accuracy, future versions can integrate:

- Machine Learning models
- WHOIS lookup
- Domain reputation services
- SSL certificate validation
- Google Safe Browsing API

---

## 🌟 Future Enhancements

- Machine Learning-based detection
- URL feature extraction
- Real-time phishing database integration
- User authentication
- Detection history
- Responsive UI
- Dashboard with statistics

---

## 📚 Learning Objectives

This project demonstrates:

- Flask web development
- REST API communication
- HTML, CSS, and JavaScript integration
- Rule-based cybersecurity concepts
- Basic phishing detection techniques

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Your Name**

GitHub: https://github.com/your-username

---

⭐ If you found this project useful, consider giving it a star on GitHub.
