import psycopg2
from psycopg2 import pool
from config import Config

class DatabaseManager:
    _connection_pool = None

    @classmethod
    def initialize_pool(cls):
        if cls._connection_pool is None:
            try:
                cls._connection_pool = psycopg2.pool.SimpleConnectionPool(
                    1, 10,
                    user=Config.DB_USER,
                    password=Config.DB_PASS,
                    host=Config.DB_HOST,
                    port=Config.DB_PORT,
                    database=Config.DB_NAME
                )
                print("Database connection pool initialized.")
            except (Exception, psycopg2.DatabaseError) as error:
                print(f"Error while connecting to PostgreSQL: {error}")
                raise

    @classmethod
    def get_connection(cls):
        if cls._connection_pool is None:
            cls.initialize_pool()
        return cls._connection_pool.getconn()

    @classmethod
    def return_connection(cls, conn):
        cls._connection_pool.putconn(conn)

    @classmethod
    def execute_query(cls, query, params=None, fetch=True):
        conn = cls.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                if fetch:
                    return cursor.fetchall()
                conn.commit()
                return None
        except (Exception, psycopg2.DatabaseError) as error:
            print(f"Error executing query: {error}")
            conn.rollback()
            raise
        finally:
            cls.return_connection(conn)

db_manager = DatabaseManager()
