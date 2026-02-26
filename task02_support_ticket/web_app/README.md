# Support Ticket Classification Web App

This is a Flask web application for classifying support tickets into categories and assigning priorities.

## Features
- Interactive ticket classification using HTML forms
- Machine learning integration with Logistic Regression
- Priority assignment based on business logic
- Modern CSS styling for a professional look

## Installation
1. Navigate to the web_app directory.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python app.py`

## Usage
- Open your browser to http://127.0.0.1:5000/
- Fill in the ticket details in the form.
- Click "Classify Ticket" to get predictions.
- View the results below the form.

## Troubleshooting
- Ensure the data/tickets.csv file is in the parent data/ directory.
- If NLTK data is missing, the app will download it automatically.