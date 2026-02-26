from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load and prepare data (use sample for faster loading)
try:
    df = pd.read_csv('../data/tickets.csv', nrows=5000)  # Use only 5000 rows for faster loading
    print("Data loaded successfully!")
    # Simple rule-based classification instead of ML
    def classify_category(industry, booking_channel, reported_by_role, customer_sentiment, description):
        desc_lower = description.lower()
        if 'analytics' in desc_lower or 'data' in desc_lower:
            return 'analytics'
        elif 'mobile' in desc_lower or 'app' in desc_lower:
            return 'mobile'
        elif 'auth' in desc_lower or 'login' in desc_lower:
            return 'auth'
        elif 'notification' in desc_lower or 'email' in desc_lower:
            return 'notifications'
        elif industry.lower() == 'gaming':
            return 'mobile'
        elif industry.lower() == 'healthcare':
            return 'auth'
        elif booking_channel.lower() == 'email':
            return 'notifications'
        else:
            return 'analytics'  # default
except Exception as e:
    print(f"Error loading data: {e}")
    df = None

def assign_priority(customers_affected, downtime_min, security_flag):
    if customers_affected > 50 or downtime_min > 10 or security_flag == 1:
        return 'High'
    elif customers_affected > 10 or downtime_min > 1:
        return 'Medium'
    else:
        return 'Low'

@app.route('/', methods=['GET', 'POST'])
def index():
    print(f"Request method: {request.method}, URL: {request.url}")
    if df is None:
        return "Error: Data not loaded. Please check the data file."
    
    industries = sorted(df['industry'].unique()) if df is not None else []
    booking_channels = sorted(df['booking_channel'].unique()) if df is not None else []
    roles = sorted(df['reported_by_role'].unique()) if df is not None else []
    sentiments = ['neutral', 'positive', 'negative']
    
    if request.method == 'POST':
        try:
            industry = request.form['industry']
            booking_channel = request.form['booking_channel']
            reported_by_role = request.form['reported_by_role']
            customer_sentiment = request.form['customer_sentiment']
            customers_affected = int(request.form['customers_affected'])
            downtime_min = float(request.form['downtime_min'])
            security_incident = 1 if 'security_incident' in request.form else 0
            description = request.form['description']

            # Use rule-based classification
            category = classify_category(industry, booking_channel, reported_by_role, customer_sentiment, description)
            priority = assign_priority(customers_affected, downtime_min, security_incident)

            return render_template('index.html', 
                                 category=category, 
                                 priority=priority, 
                                 industries=industries,
                                 booking_channels=booking_channels,
                                 roles=roles,
                                 sentiments=sentiments)
        except Exception as e:
            print(f"Error processing POST request: {e}")
            return "Error processing request", 500
    return render_template('index.html', 
                         industries=industries,
                         booking_channels=booking_channels,
                         roles=roles,
                         sentiments=sentiments)

if __name__ == '__main__':
    app.run(debug=True)