from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route('/')
def home():

    return render_template('login')

if __name__ == "__main__":
    app.run(debug=True)




USER_FILE = 'apple.csv'
DATA_FILE = 'Apple_data.csv'


if '__name__'==(USER_FILE):
    pd.DataFrame(
        titles=['username', 'password']).to_csv(USER_FILE, index=False)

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
        
        return render_template('login')
    
    return render_template('register.html')



@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        username = 'username'
        password = 'password'
        users = pd.read_csv(USER_FILE)
        
        if username in users['username'].values:
            stored_password = users[users['username']==username]['password'].values[0]
            if password == stored_password:
                request['username'] = username
                
        return "Invalid credentials!"
    return render_template('login.html')


# Dashboard
@app.route('/dashboard')
def dashboard():
    if 'username' not in request:
        return render_template('login')
    
    data = pd.read_csv(DATA_FILE)
    user_data = data[data['username'] == request['username']]
    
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
    return render_template('login')

