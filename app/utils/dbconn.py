import sqlite3
from dotenv import load_dotenv
import os

load_dotenv(os.getcwd()+"/.env")

####################

class Datanager:
    
  def __init__(self):
    self._path = os.path.expanduser('~') + "/" + os.getenv("DB_NAME") + ".db"
    self.dbconn = sqlite3.connect(self._path, check_same_thread=False)
    print("# SQLITE [" + os.getenv("DB_NAME") + "] OPEN and SAVED in " + self._path)

    with self.dbconn:
      cursor = self.dbconn.cursor()
      cursor.execute("""
        CREATE TABLE IF NOT EXISTS monthly_clients (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          complete_name TEXT NOT NULL,
          contact_numb TEXT NOT NULL,
          vehicle_type TEXT NOT NULL,
          plate_numb TEXT UNIQUE NOT NULL,
          comment TEXT NULL,
          created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
      """)
      cursor.close()

  #..................#

  def CUD(self, query: str, params: tuple = ()) -> int:
    with self.dbconn:
      cursor = self.dbconn.cursor()
      cursor.execute(query, params)
      rowcount = cursor.rowcount
      cursor.close()
      return rowcount

  def R(self, query: str, params: tuple = ()) -> list:
    self.dbconn.row_factory = sqlite3.Row
    cursor = self.dbconn.cursor()
    cursor.execute(query, params)
    fetchall = [dict(row) for row in cursor.fetchall()]
    cursor.close()
    return fetchall

  #..................#

  def close(self):
    if self.dbconn:
      self.dbconn.close()
      print("# SQLITE [" + os.getenv("DB_NAME") + "] CLOSED SAFELY")

  def __del__(self):
    self.close()
