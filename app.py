3from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 1. Object-Oriented Programming: Patient class
class Patient:
    def __init__(self, name: str, age: int, arrival_time: datetime):
        self.name = name
        self.age = age
        self.arrival_time = arrival_time

    def get_details(self) -> str:
        """Return a formatted patient detail string."""
        return f"{self.name}, {self.age} years old, arrived at {self.arrival_time.strftime('%Y-%m-%d %H:%M:%S')}"

    def display_info(self) -> dict:
        """Return patient info as a dictionary for template rendering."""
        return {
            "name": self.name,
            "age": self.age,
            "arrival_time": self.arrival_time.strftime('%Y-%m-%d %H:%M:%S')
        }

# 2. Data Structure: Queue implementation (FIFO) using list
patient_queue = []  # type: list[Patient]
# 6. Additional Features: total patients served today (or served count in session)
total_served_today = 0

@app.route('/')
def home():
    """Home route to display the current waiting list."""
    waiting_list = [p.display_info() for p in patient_queue]
    return render_template('home.html', patients=waiting_list, total_served=total_served_today)

@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    """Add patient route with form input."""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        age = request.form.get('age', '').strip()

        if not name or not age:
            return render_template('add.html', error='Please provide name and age.', name=name, age=age)

        try:
            age_int = int(age)
            if age_int <= 0:
                raise ValueError('Age must be greater than 0.')
        except ValueError:
            return render_template('add.html', error='Age must be a positive integer.', name=name, age=age)

        arrival_time = datetime.now()
        patient = Patient(name, age_int, arrival_time)

        # Add to the end of queue
        patient_queue.append(patient)

        return redirect(url_for('home'))

    return render_template('add.html', error=None, name='', age='')

@app.route('/serve', methods=['POST'])
def serve_patient():
    """Serve the first patient (FIFO) and remove from queue."""
    global total_served_today
    if patient_queue:
        served = patient_queue.pop(0)
        total_served_today += 1
        return redirect(url_for('home'))

    return redirect(url_for('home'))

if __name__ == '__main__':
    # 8. Output: include instructions in comments on how to run the app.
    # In the terminal:
    #   set FLASK_APP=app.py   (Windows)
    #   flask run
    # or
    #   python app.py
    app.run(debug=True)
