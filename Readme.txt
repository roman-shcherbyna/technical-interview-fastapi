Python 3.12.10

## 1. Create virtual environment --------------------------
# Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
.\venv\Scripts\activate

## 2. Install dependencies --------------------------
pip install -r requirements.txt

## 3. Create PostgreSQL database --------------------------
psql -U postgres
CREATE DATABASE tododb;
\q

## 4. Create .env file in project root --------------------------
SECRET_KEY = "secret"
ALGORITHM = "HS256"

DB_USER = 'postgres'
DB_PASSWORD = 'qwerty19'
DB_NAME = 'backend_demo'
DB_HOST = 'localhost'
DB_PORT = '5432'

## 5. Run the server --------------------------
uvicorn main:app --reload