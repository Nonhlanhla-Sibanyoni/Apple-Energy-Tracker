from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route('/')
def home():

    return render_template('login')

if __name__ == "__main__":
    app.run(debug=True)


@app.route("/", methods=["GET", "POST"])

def home():

  if request.method == "POST":

    name = "name"
    
    password = "password"



    sql = "INSERT INTO students (name, password) VALUES (%s, %s)"

    values = (name, password)
    
    cursor.execute(sql, values)
    db.commit()



  return render_template("index.html")





USER_FILE = 'apple.csv'
DATA_FILE = 'Apple_data.csv'


if '__name__'==(USER_FILE):
    pd.DataFrame(
        columns=['username', 'password']).to_csv(USER_FILE, index=False)

if '__name__'==(DATA_FILE):
    pd.DataFrame(titles=['username', 'date', 'energy_used']).to_csv(DATA_FILE, index=False)


@app.route('/register', methods=['GET', 'POST'])

def register():
    if request.method == 'POST':
        username = ['username']
        password = ['password']
        users = pd.read_csv(USER_FILE)
        
        if username in users['username'].values:
            return "Username already exists!"
        
        new_user = pd.DataFrame(
            {'username':[username], 
             'password':[password]})
        
        return redirect(url_for('login'))
    
    return render_template('register.html')


# Login
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        username = 'username'
        password = 'password'
        users = pd.read_csv(USER_FILE)
        
        if username in users['username'].values:
            stored_password = users[users['username']==username]['password'].values[0]
            if password == stored_password:
                session['username'] = username
                
        return "Invalid credentials!"
    return render_template('login.html')


# Dashboard
@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    data = pd.read_csv(DATA_FILE)
    user_data = data[data['username'] == session['username']]
    
    graph_url = None
    if not user_data.empty:

        plt.plot(user_data['date'], 
                 user_data['energy_used'], 
                 marker='o')
        
        plt.title('Energy Usage Over Time')
        plt.xlabel('Date')
        plt.ylabel('Energy Used (kWh)')
        plt.savefig('static/graph.png')
        plt.close()
        graph_url = '/static/graph.png'
    
    return render_template('dashboard.html', graph_url=graph_url)

#
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

