import os
import pytest
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """
    Sets up the testing database before any tests are run.
    Connects to MySQL using environment variables, creates the test database
    if it does not exist, and initializes the 'users' table.
    """
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "admin"),
    )
    cursor = conn.cursor()

    test_db = os.getenv("TEST_DB_NAME", "qa_testing")
    
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {test_db}")
    cursor.execute(f"USE {test_db}")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INT PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL
    )
    """)
    
    conn.commit()
    conn.close()