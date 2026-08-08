#candy collector app 
import sqlite3
from flask import Flask
from flask import render_template

app = Flask(__name__)

# step 1: create a database and table to store candy collection data
file = 'candy_collector.db'

'''
try:
  conn = sqlite3.connect(file)
  print("database created successfully")
except:
  print("database creation failed")
'''

connection = sqlite3.connect(file, check_same_thread=False)
cursor = connection.cursor()

create_table_query = """  
CREATE TABLE IF NOT EXISTS candy_collected (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    candy_type TEXT NOT NULL,  
    neighborhood TEXT,  
    quantity INTEGER NOT NULL,
    date_collected DATE NOT NULL  
);  
"""  
cursor.execute(create_table_query)
connection.commit()

@app.route('/print_items')
@app.route('/')
def print_items():
    cursor = connection.execute('SELECT candy_type, neighborhood, quantity, date_collected FROM candy_collected')
    return render_template('index.html', items=cursor.fetchall())

if __name__ == '__main__':
  app.run(debug=True)