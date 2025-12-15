Projekt: Task manager s MySQL a pytest

Postup (lokálně):
1) vytvoř virtualenv:
   python3 -m venv .venv
   source .venv/bin/activate

2) nainstaluj závislosti:
   pip install -r requirements.txt

3) uprav .env (lokálně, NEcommitovat) s vašimi DB údaji, např.:
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=xyz678
   DB_NAME=ukoly_db_test

4) spustit aplikaci:
   python main.py

5) spustit testy:
   pytest -q
