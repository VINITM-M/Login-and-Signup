from fastapi import HTTPException
from app.database.connection import db_pool, get_db
from app.algorithms.bloom_filter import DatabaseEmailBloomFilter
from app.security.hashing import hash_password

email_bloom_filter = DatabaseEmailBloomFilter()

def get_user_by_email(email):
    with get_db() as (conn, cursor):
        try: 
            cursor.execute(
                """
                SELECT email, password
                FROM Users
                WHERE email = %s
                LIMIT 1
                """,
                (email,)
            )
            return cursor.fetchone() 
        except Exception as e:
            print("Error getting user:", e)
            raise HTTPException(status_code=500, detail="Internal Server Error")
             

def create_user(first_name, last_name, email, password):
    hashed_pw = hash_password(password)

    with get_db() as (conn, cursor):
        try:
            cursor.execute(
                """
                INSERT INTO users_address (
                    first_name,
                    last_name,
                    email,
                    created_at
                )
                VALUES (%s, %s, %s, CURRENT_TIMESTAMP)
                """,
                (first_name, last_name, email)
            )

            cursor.execute(
                """
                INSERT INTO users (email, password)
                VALUES (%s, %s)
                """,
                (email, hashed_pw)
            )            
            conn.commit()
            return {"message": "User registered successfully"}
        except Exception as e:
            print("Error creating user:", e)
            raise HTTPException(status_code=500, detail="Internal Server Error")