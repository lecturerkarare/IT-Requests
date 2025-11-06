# IT Service Request Tracker (Flask App)

## Overview
A simple web-based system to manage internal IT service requests (password resets, printer issues, etc.).

## Features
- Submit IT service requests
- View and resolve requests (admin view)
- SQLite database integration
- Automatic status update

## Setup Instructions
```bash
# Clone repo
git clone https://github.com/lecturerkarare/IT-Requests.git
cd it_service_tracker

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run app
python app.py
