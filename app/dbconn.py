import sqlite3
from dotenv import load_dotenv
import os

load_dotenv(os.getcwd()+"/.env")

####################

class Datanager:
    
  def __init__(self):
    self._path = os.path.expanduser('~') + "/" + os.getenv("DB_NAME") + ".db"
    self.dbconn = sqlite3.connect(self._path)
    self.cursor = self.dbconn.cursor()
  
  #..................#

  def close(self):
    self.dbconn.close()

####################

if __name__ == "__main__":
  DBDOOR = Datanager()
  print(f"# Current parking.db Path:\n  >> {DBDOOR._path}")
  DBDOOR.close()
