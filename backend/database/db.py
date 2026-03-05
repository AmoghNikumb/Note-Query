import os
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import current_app, g

def get_db():
    if 'db' not in g:
        db_url = os.environ.get('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/note_query')
        try:
            g.db = psycopg2.connect(db_url, cursor_factory=RealDictCursor)
            g.db.autocommit = True
        except psycopg2.OperationalError as e:
            # Provide a more helpful error message for authentication failures
            error_msg = str(e)
            if "password authentication failed" in error_msg:
                raise Exception(
                    "Database authentication failed. Please ensure your password is correct in the .env file. "
                    f"Attempted connection string: {db_url.split('@')[1] if '@' in db_url else 'unknown'} (password hidden). "
                    f"Original error: {error_msg}"
                ) from e
            raise e
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    db = get_db()
    with open(os.path.join(os.path.dirname(__file__), 'schema.sql'), 'r') as f:
        schema = f.read()
    
    with db.cursor() as cur:
        cur.execute(schema)

# Integration with Flask app
def init_app(app):
    app.teardown_appcontext(close_db)
    # Basic health check / Init tables
    with app.app_context():
        try:
            init_db()
            print("Database initialized successfully.")
        except Exception as e:
            print("\n" + "="*50)
            print("DATABASE CONNECTION ERROR")
            print("="*50)
            print(f"Error: {e}")
            print("\nHow to fix:")
            print("1. Ensure PostgreSQL is running.")
            print("2. Check that the 'note_query' database exists.")
            print("3. Verify your credentials in backend/.env (use .env.example as a template).")
            print("="*50 + "\n")
