import pytest
import sys
import os

sys.path.append(os.path.dirname(__file__))

from db import init_db, pripojeni_db

@pytest.fixture(scope="session", autouse=True)
def setup_database():
    init_db()
    yield

@pytest.fixture
def conn_cursor():
    conn, cursor = pripojeni_db(include_database=True)
    if conn is None:
        pytest.skip("DB connection not available")
    try:
        cursor.execute("DELETE FROM ukoly")
        conn.commit()
        yield conn, cursor
    finally:
        cursor.execute("DELETE FROM ukoly")
        conn.commit()
        cursor.close()
        conn.close()
