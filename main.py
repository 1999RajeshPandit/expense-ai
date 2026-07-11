import os
from app.config import load_environment
from app.database import engine, Base
import app.models
from seed import seed_database

load_environment()

Base.metadata.create_all(bind=engine)
print("Database created successfully.")
seed_database()






def main():
    print("Hello from expense-ai!")


if __name__ == "__main__":
    main()
