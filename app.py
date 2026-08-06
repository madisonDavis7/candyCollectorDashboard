#candy collector app 
import sqlite3

# step 1: create a database

file = 'candy_collector.db'

try:
  conn = sqlite3.connect(file)
  print("database created successfully")
except:
  print("database creation failed")

connection = sqlite3.connect(file)

conn.close()