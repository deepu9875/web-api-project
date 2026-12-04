import os
from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

app = FastAPI(title="Get Users API")

# TiDB connection
database_url = URL.create(
    drivername="mysql+pymysql",
    username=os.environ["TIDB_USER"],
    password=os.environ["TIDB_PASSWORD"],
    host=os.environ["TIDB_HOST"],
    port=4000,
    database="Ecommerce",
    query={
        "ssl_verify_cert": "true",
        "ssl_verify_identity": "true"
    }
)

engine = create_engine(
    database_url,
    pool_pre_ping=True
)


# Home API
@app.get("/")
def home():
    return {"message": "Get Users API is running"}


# GET Users API
@app.get("/getusers")
def get_users():

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT * FROM users")
            )

            users = [
                dict(row)
                for row in result.mappings().all()
            ]

            return {
                "status": "success",
                "count": len(users),
                "users": users
            }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to fetch users"
        )