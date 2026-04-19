from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base ;

DATABASE_URL="mysql+pymysql://root:good124@127.0.0.1:3306/management_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()
