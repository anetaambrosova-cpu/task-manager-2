import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

load_dotenv()  # načte .env

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "ukoly_db_test")


def pripojeni_db(include_database=True):
    """Vrací připojení a cursor. Pokud include_database=False, připojí se jen k MySQL serveru."""
    try:
        if include_database:
            conn = mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME
            )
        else:
            conn = mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD
            )
        cursor = conn.cursor(dictionary=True)
        return conn, cursor

    except Error as err:
        print("Chyba při připojování k databázi:", err)
        return None, None


def init_db():
    #Vytvoří databázi i tabulku, pokud neexistují.
    conn, cursor = pripojeni_db(include_database=False)
    if conn is None:
        raise RuntimeError("Nelze se připojit k MySQL serveru.")

    try:
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {DB_NAME} "
            f"CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
        )
        conn.commit()

        # Přepnutí na vytvořenou DB
        conn.database = DB_NAME

        # Vytvoření tabulky
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ukoly (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nazev VARCHAR(255) NOT NULL,
                popis TEXT,
                stav ENUM('nezahájeno','probíhá','hotovo') DEFAULT 'nezahájeno',
                datum_vytvoreni TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """)
        conn.commit()

        print("Databáze a tabulka jsou připraveny.")

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    init_db()
