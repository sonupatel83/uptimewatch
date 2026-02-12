# ------------------------------- SQLite Version -------------------------------

# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base
# from dotenv import load_dotenv
# import os

# load_dotenv()

# DATABASE_TYPE = os.getenv("DATABASE_TYPE", "sqlite")

# if DATABASE_TYPE == "sqlite":
#     DATABASE_URL = "sqlite:///./uptimewatch.db"
# else:
#     # This will be used later for AWS RDS MySQL
#     DATABASE_URL = (
#         f"mysql+pymysql://{os.getenv('MYSQLUSER')}:"
#         f"{os.getenv('MYSQLPASSWORD')}@"
#         f"{os.getenv('MYSQLHOST')}:"
#         f"{os.getenv('MYSQLPORT')}/"
#         f"{os.getenv('MYSQLDATABASE')}"
#     )

# engine = create_engine(
#     DATABASE_URL,
#     connect_args={"check_same_thread": False} if DATABASE_TYPE == "sqlite" else {},
#     pool_pre_ping=True
# )

# SessionLocal = sessionmaker(
#     autocommit=False,
#     autoflush=False,
#     bind=engine
# )

# Base = declarative_base()



# ------------------------------- MySQL Version -------------------------------

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not set in environment variables")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
