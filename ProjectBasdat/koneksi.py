from sqlalchemy import create_engine

DB_USER = "root"
DB_PASS = ""  
DB_HOST = "127.0.0.1"
DB_NAME = "konser_db"

engine = create_engine(f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}")
db = engine 

print(db)