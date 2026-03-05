import os
import psycopg2

def init_database():
    try:
        conn = psycopg2.connect("postgresql://postgres:postgres@localhost:5432/postgres")
    except Exception:
        try:
            conn = psycopg2.connect("postgresql://postgres:@localhost:5432/postgres")
        except Exception as e:
            print(f"Could not connect to PostgreSQL. Please ensure Postgres is running and your credentials are correct. Error: {e}")
            return
    conn.autocommit = True
    cur = conn.cursor()
    
    try:
        cur.execute("CREATE DATABASE note_query")
        print("Database 'note_query' created.")
    except psycopg2.errors.DuplicateDatabase:
        print("Database 'note_query' already exists.")
    finally:
        cur.close()
        conn.close()

    # Now run schema.sql on the new database
    conn = psycopg2.connect("postgresql://postgres:postgres@localhost:5432/note_query")
    conn.autocommit = True
    cur = conn.cursor()
    
    with open('schema.sql', 'r') as f:
        schema = f.read()
    
    try:
        cur.execute(schema)
        print("Schema applied successfully.")
    except Exception as e:
        print(f"Error applying schema: {e}")
    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    init_database()
