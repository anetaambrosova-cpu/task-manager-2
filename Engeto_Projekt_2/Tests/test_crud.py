from app_crud import pridat_ukol_db, zobrazit_ukoly_db, aktualizovat_ukol_db, odstranit_ukol_db
import pytest

def test_create_task_positive(conn_cursor):
    conn, cursor = conn_cursor
    tid = pridat_ukol_db(conn, cursor, "TestTitle", "TestDesc")
    assert isinstance(tid, int) and tid > 0
    rows = zobrazit_ukoly_db(conn, cursor)
    row = next((r for r in rows if r["id"] == tid), None)
    assert row is not None
    assert row["nazev"] == "TestTitle"

def test_create_task_negative_missing_fields(conn_cursor):
    conn, cursor = conn_cursor
    with pytest.raises(ValueError):
        pridat_ukol_db(conn, cursor, "", "")  # chybí název a popis

def test_update_task_positive(conn_cursor):
    conn, cursor = conn_cursor
    tid = pridat_ukol_db(conn, cursor, "UpTitle", "UpDesc")

    ok = aktualizovat_ukol_db(conn, cursor, tid, "hotovo")
    assert ok is True

    rows = zobrazit_ukoly_db(conn, cursor)
    ids = [r["id"] for r in rows]

    assert tid not in ids

def test_update_task_negative_nonexistent(conn_cursor):
    conn, cursor = conn_cursor
    ok = aktualizovat_ukol_db(conn, cursor, 9999999, "hotovo")
    assert ok is False

def test_delete_task_positive(conn_cursor):
    conn, cursor = conn_cursor
    tid = pridat_ukol_db(conn, cursor, "DelTitle", "DelDesc")
    ok = odstranit_ukol_db(conn, cursor, tid)
    assert ok is True
    rows = zobrazit_ukoly_db(conn, cursor)
    row = next((r for r in rows if r["id"] == tid), None)
    assert row is None

def test_delete_task_negative_nonexistent(conn_cursor):
    conn, cursor = conn_cursor
    ok = odstranit_ukol_db(conn, cursor, 9999999)
    assert ok is False
