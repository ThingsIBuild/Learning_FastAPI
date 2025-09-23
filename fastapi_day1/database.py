# database.py

# SQLAlchemy create engine for to create and connect to database
from sqlalchemy import create_engine

# SQLAlchemy declarative base for model classes
from sqlalchemy.ext.declarative import declarative_base

# SQLAlchemy sessionmaker for creating database sessions
from sqlalchemy.orm import sessionmaker

# Load environment variables from .env file
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
