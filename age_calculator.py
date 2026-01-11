from flask import Flask, render_template_string, request
from datetime import datetime, date

app = Flask(__name__)

def calculate_age(birth_date):
    today = date.today()
    
    # Calculate years
    years = today.year - birth_date.year
    
    # Calculate months
    months = today.month - birth_date.month
    if months < 0:
        years -= 1
        months += 12
    
    # Calculate days
    days = today.day - birth_date.day
    if days < 0:
        months -= 1
        if months < 0:
            years -= 1
            months += 12
        
        # Get last day of previous month
        if today.month == 1:
            last_month = 12
            year = today.year - 1
        else:
            last_month = today.month - 1
            year = today.year
        
        # Days in previous month
        if last_month in [1, 3, 5, 7, 8, 10, 12]:
            days_in_month = 31
        elif last_month in [4, 6, 9, 11]:
            days_in_month = 30
        else:
            # February
            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                days_in_month = 29
            else:
                days_in_month = 28
        
        days += days_in_month
    
    # Total days lived
    total_days = (today - birth_date).days
    
    # Total weeks
    total_weeks = total_days // 7
    
    # Total months (approximate)
    total_months = years * 12 + months
    
    # Total hours (approximate)
    total_hours = total_days * 24
    
    # Total minutes (approximate)
    total_minutes = total_hours * 60
    
    # Next birthday
    next_birthday = date(today.year, birth_date.month, birth_date.day)
    if next_birthday < today:
        next_birthday = date(today.year + 1, birth_date.month, birth_date.day)
    
    days_to_birthday = (next_birthday - today).days
    
    return {
        'years': years,
        'months': months,
        'days': days,
        'total_days': total_days,
        'total_weeks': total_weeks,
        'total_months': total_months,
        'total_hours': total_hours,
        'total_minutes': total_minutes,
        'days_to_birthday': days_to_birthday,
        'next_birthday': next_birthday.strftime('%B %d, %Y')
    }

@app.route('/', methods=['GET', 'POST'])
def home():
    age_data = None
    error = None
    birth_date_str = ""
    
    if request.method == 'POST':
        birth_date_str = request.form.get('birthdate', '')
        
        if birth_date_str:
            try:
                birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d').date()
                today = date.today()
                
                if birth_date > today:
                    error = "Birthdate cannot be in the future!"
                elif birth_date == today:
                    error = "Happy Birthday! You were just born today! 🎉"
                else:
                    age_data = calculate_age(birth_date)
                    
            except ValueError:
                error = "Invalid date format. Please select a valid date."
        else:
            error = "Please select your birthdate."
    
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Age Calculator</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 40px 20px;
            }
            .container {
                max-width: 900px;
                margin: 0 auto;
            }
            .header {
                text-align: center;
                color: white;
                margin-bottom: 40px;
            }
            h1 {
                font-size: 3em;
                margin-bottom: 10px;
            }
            .tagline {
                font-size: 1.2em;
                opacity: 0.9;
            }
            .input-box {
                background: white;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
                margin-bottom: 30px;
                text-align: center;
            }
            .date-input-group {
                display: flex;
                flex-direction: column;
                align-items: center;
                gap: 20px;
            }
            label {
                font-size: 1.3em;
                color: #333;
                font-weight: bold;
            }
            input[type="date"] {
                padding: 15px 25px;
                border: 2px solid #ddd;
                border-radius: 10px;
                font-size: 18px;
                width: 100%;
                max-width: 300px;
                transition: border 0.3s;
            }
            input[type="date"]:focus {
                outline: none;
                border-color: #667eea;
            }
            button {
                padding: 15px 50px;
                background: #667eea;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 18px;
                cursor: pointer;
                transition: all 0.3s;
                font-weight: bold;
            }
            button:hover {
                background: #5568d3;
                transform: scale(1.05);
            }
            .result-box {
                background: white;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
            }
            .main-age {
                text-align: center;
                padding: 30px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border-radius: 15px;
                color: white;
                margin-bottom: 30px;
            }
            .age-display {
                font-size: 2.5em;
                font-weight: bold;
                margin-bottom: 10px;
            }
            .age-label {
                font-size: 1.2em;
                opacity: 0.9;
            }
            .stats-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }
            .stat-card {
                background: #f8f9fa;
                padding: 25px;
                border-radius: 10px;
                text-align: center;
                border: 2px solid #e9ecef;
            }
            .stat-value {
                font-size: 2em;
                font-weight: bold;
                color: #667eea;
                margin-bottom: 8px;
            }
            .stat-label {
                font-size: 1em;
                color: #666;
            }
            .birthday-card {
                background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                padding: 25px;
                border-radius: 10px;
                text-align: center;
                color: white;
            }
            .birthday-emoji {
                font-size: 3em;
                margin-bottom: 10px;
            }
            .birthday-text {
                font-size: 1.3em;
                font-weight: bold;
                margin-bottom: 5px;
            }
            .birthday-date {
                font-size: 1.1em;
                opacity: 0.9;
            }
            .error {
                background: #ff6b6b;
                color: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
                font-size: 1.1em;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🎂 Age Calculator</h1>
                <div class="tagline">Calculate your exact age and fun statistics</div>
            </div>
            
            <div class="input-box">
                <form method="POST">
                    <div class="date-input-group">
                        <label for="birthdate">Enter Your Birthdate:</label>
                        <input type="date" id="birthdate" name="birthdate" value="{{ birth_date_str }}" required>
                        <button type="submit">Calculate Age</button>
                    </div>
                </form>
            </div>
            
            {% if error %}
            <div class="result-box">
                <div class="error">{{ error }}</div>
            </div>
            {% endif %}
            
            {% if age_data %}
            <div class="result-box">
                <div class="main-age">
                    <div class="age-display">
                        {{ age_data.years }} Years, {{ age_data.months }} Months, {{ age_data.days }} Days
                    </div>
                    <div class="age-label">Your Exact Age</div>
                </div>
                
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-value">{{ "{:,}".format(age_data.total_months) }}</div>
                        <div class="stat-label">Total Months</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{{ "{:,}".format(age_data.total_weeks) }}</div>
                        <div class="stat-label">Total Weeks</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{{ "{:,}".format(age_data.total_days) }}</div>
                        <div class="stat-label">Total Days</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{{ "{:,}".format(age_data.total_hours) }}</div>
                        <div class="stat-label">Total Hours</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{{ "{:,}".format(age_data.total_minutes) }}</div>
                        <div class="stat-label">Total Minutes</div>
                    </div>
                </div>
                
                <div class="birthday-card">
                    <div class="birthday-emoji">🎉</div>
                    <div class="birthday-text">Next Birthday In:</div>
                    <div class="birthday-date">{{ age_data.days_to_birthday }} Days ({{ age_data.next_birthday }})</div>
                </div>
            </div>
            {% endif %}
        </div>
    </body>
    </html>
    '''
    
    return render_template_string(html, age_data=age_data, error=error, birth_date_str=birth_date_str)

if __name__ == '__main__':
    app.run(debug=True)