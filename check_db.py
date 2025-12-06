import pymysql
import os
import time

print("Attempting to diagnose database connection...")

# Environment variables (matching settings.py defaults)
db_host = os.getenv('DB_HOST', '127.0.0.1')
db_port = int(os.getenv('DB_PORT', '3306'))
db_name = os.getenv('DB_NAME', 'web_movil_escolar_db')
db_user = os.getenv('DB_USER', 'root')
db_password = os.getenv('DB_PASSWORD', '')

print(f"Config: Connecting to database '{db_name}' on {db_host}:{db_port} with user '{db_user}'...")

max_retries = 30
retry_interval = 2

for i in range(max_retries):
    try:
        conn = pymysql.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password,
            database=db_name
        )
        print("\nSUCCESS: Database connection established successfully!")
        conn.close()
        exit(0)
    except pymysql.Error as e:
        print(f"Attempt {i+1}/{max_retries}: Failed to connect ({e}). Retrying in {retry_interval}s...")
        time.sleep(retry_interval)
    except Exception as e:
        print(f"Attempt {i+1}/{max_retries}: Unexpected error ({e}). Retrying in {retry_interval}s...")
        time.sleep(retry_interval)

print("\nERROR: Could not connect to the database after multiple attempts.")
exit(1)
