from db import init_db, pripojeni_db
from app_crud import pridat_ukol_db, zobrazit_ukoly_db, aktualizovat_ukol_db, odstranit_ukol_db

def pridat_ukol_ui(conn, cursor):
    while True:
        nazev = input("Zadejte název úkolu: ").strip()
        if not nazev:
            print("Chyba: název nesmí být prázdný.")
            continue
        break
    while True:
        popis = input("Zadejte popis úkolu: ").strip()
        if not popis:
            print("Chyba: popis nesmí být prázdný.")
            continue
        break
    try:
        tid = pridat_ukol_db(conn, cursor, nazev, popis)
        print(f"Úkol přidán (ID {tid}).")
    except Exception as e:
        print("Chyba při přidávání úkolu:", e)


def zobrazit_ukoly_ui(conn, cursor):
    try:
        rows = zobrazit_ukoly_db(conn, cursor)
        if not rows:
            print("Žádné úkoly k zobrazení.")
            return
        for r in rows:
            print(f"{r['id']}. {r['nazev']} — {r['popis']} | Stav: {r['stav']} | Vytvořeno: {r['datum_vytvoreni']}")
    except Exception as e:
        print("Chyba při načítání úkolů:", e)


def aktualizovat_ukol_ui(conn, cursor):
    try:
        rows = zobrazit_ukoly_db(conn, cursor)
        if not rows:
            print("Žádné úkoly k aktualizaci.")
            return
        for r in rows:
            print(f"{r['id']}. {r['nazev']} | Stav: {r['stav']}")
        while True:
            vstup = input("Zadejte ID úkolu k aktualizaci: ").strip()
            if not vstup.isdigit():
                print("Zadejte platné číselné ID.")
                continue
            task_id = int(vstup)
            break
        print("1) Probíhá\n2) Hotovo")
        while True:
            volba = input("Volba (1-2): ").strip()
            if volba == "1":
                novy = "probíhá"
                break
            elif volba == "2":
                novy = "hotovo"
                break
            else:
                print("Neplatná volba.")
        ok = aktualizovat_ukol_db(conn, cursor, task_id, novy)
        if ok:
            print("Úspěšně aktualizováno.")
        else:
            print("Úkol s daným ID nebyl nalezen.")
    except Exception as e:
        print("Chyba při aktualizaci:", e)


def odstranit_ukol_ui(conn, cursor):
    try:
        rows = zobrazit_ukoly_db(conn, cursor)
        if not rows:
            print("Žádné úkoly k odstranění.")
            return
        for r in rows:
            print(f"{r['id']}. {r['nazev']} | Stav: {r['stav']}")
        while True:
            vstup = input("Zadejte ID úkolu k odstranění: ").strip()
            if not vstup.isdigit():
                print("Zadejte platné číselné ID.")
                continue
            task_id = int(vstup)
            break
        potvrzeni = input(f"Opravdu smazat úkol ID {task_id}? (a/n): ").strip().lower()
        if potvrzeni not in ("a", "y", "ano", "yes"):
            print("Smazání zrušeno.")
            return
        ok = odstranit_ukol_db(conn, cursor, task_id)
        if ok:
            print("Úkol odstraněn.")
        else:
            print("Úkol s daným ID nebyl nalezen.")
    except Exception as e:
        print("Chyba při mazání:", e)


def hlavni_menu():
    # Připravíme DB (vytvoří databázi a tabulku pokud chybí)
    init_db()
    conn, cursor = pripojeni_db(include_database=True)
    if conn is None:
        print("Nelze se připojit k DB. Program končí.")
        return

    try:
        while True:
            print("\n=== Správce úkolů ===")
            print("1. Přidat úkol")
            print("2. Zobrazit úkoly")
            print("3. Aktualizovat úkol")
            print("4. Odstranit úkol")
            print("5. Konec")
            volba = input("Vyberte (1-5): ").strip()
            if volba == "1":
                pridat_ukol_ui(conn, cursor)
            elif volba == "2":
                zobrazit_ukoly_ui(conn, cursor)
            elif volba == "3":
                aktualizovat_ukol_ui(conn, cursor)
            elif volba == "4":
                odstranit_ukol_ui(conn, cursor)
            elif volba == "5":
                print("Konec programu.")
                break
            else:
                print("Neplatná volba. Zadejte 1–5.")
    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    hlavni_menu()
