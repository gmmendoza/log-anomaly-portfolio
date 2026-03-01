# 🛡️ Log Sentinel: Real-time Anomaly Detection

A robust, real-time log analysis and anomaly detection system built to demonstrate advanced system administration, concurrent programming, and data parsing skills.

## 📌 Project Overview
**Log Sentinel** is designed to monitor server logs (`server.log`) in real-time, analyzing incoming data streams to detect critical failures. It utilizes sliding-window algorithms to identify bursts of HTTP 500 Internal Server Errors, immediately alerting administrators before systems crash.

The project is split into an efficient **Python Backend Engine** that processes files via multi-threading and regex, and a **Glassmorphism Web Dashboard** that visualizes the state of the server in real-time.

## 🚀 Key Features
- **Concurrent Processing**: Employs Python `threading` to simultaneously generate mock server logs and read/analyze them in real-time without blocking.
- **Efficient I/O (Tail-F)**: Streams file additions seamlessly without loading the entire file into memory.
- **Regex Patter Matching**: Parses unstructured text logs into structured data (Timestamp, Severity, Message) using Python's `re` module.
- **Sliding Window Algorithm**: Detects anomalies based on time-bound events (e.g., > 3 errors within a 60-second rolling window) using `collections.deque`.
- **Real-time Web Dashboard**: A stunning UI built with HTML/CSS/JS and served via Flask, displaying live terminal feeds and critical alerts.

## 🛠️ Technology Stack
- **Backend Core**: Python 3.x
- **Web Server**: Flask
- **Frontend**: HTML5, Vanilla JavaScript, CSS3 (Glassmorphism & Flexbox/Grid)

## ⚙️ How to Run Locally

### 1. Prerequisites
Ensure you have Python installed. You will need `flask` to run the web dashboard.
```bash
pip install flask
```

### 2. Start the System
Navigate to the project folder and start the application:
```bash
python app.py
```

### 3. View the Dashboard
Open your web browser and go to:
[http://localhost:5000](http://localhost:5000)

*The dashboard will automatically update every second, streaming new logs and triggering visual alerts whenever the backend simulates a server anomaly.*

## 🧠 Technical Architecture
1. **log_engine.py**: 
   - `_generator_thread`: Simulates a volatile server environment.
   - `_reader_thread`: Parses the log file in real-time.
   - `_check_anomalies`: Implements the sliding time window logic.
2. **app.py**: A lightweight Flask wrapper that exposes the engine's real-time state via a JSON API (`/api/stats`).
3. **static/js/main.js**: Polls the asynchronous API and dynamically updates the DOM using data-binding techniques.

## 🤝 Contact
Created to demonstrate high-performance log parsing and modern web visualization.
