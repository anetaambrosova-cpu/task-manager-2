def pridat_ukol_db(conn, cursor, nazev: str, popis: str) -> int:
    if conn is None or cursor is None:
        raise RuntimeError("No database connection.")
    if not nazev or not popis:
        raise ValueError("Název i popis musí být vyplněny.")
    cursor.execute("INSERT INTO ukoly (nazev, popis) VALUES (%s, %s)", (nazev, popis))
    conn.commit()
    return cursor.lastrowid


def zobrazit_ukoly_db(conn, cursor):
    if conn is None or cursor is None:
        raise RuntimeError("No database connection.")

    cursor.execute("SELECT id, nazev, popis, stav, datum_vytvoreni FROM ukoly WHERE stav IN ('nezahájeno','probíhá') ORDER BY id")
    return cursor.fetchall()  


def aktualizovat_ukol_db(conn, cursor, task_id: int, new_status: str) -> bool:
    if conn is None or cursor is None:
        raise RuntimeError("No database connection.")
    if new_status not in ("probíhá", "hotovo"):
        raise ValueError("Neplatný nový stav. Povolené: 'probíhá', 'hotovo'.")
    cursor.execute("UPDATE ukoly SET stav = %s WHERE id = %s", (new_status, task_id))
    conn.commit()
    return cursor.rowcount > 0


def odstranit_ukol_db(conn, cursor, task_id: int) -> bool:
    if conn is None or cursor is None:
        raise RuntimeError("No database connection.")
    cursor.execute("DELETE FROM ukoly WHERE id = %s", (task_id,))
    conn.commit()
    return cursor.rowcount > 0
