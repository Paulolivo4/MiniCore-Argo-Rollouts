import sqlite3
import os

def check_data():
    db_path = os.path.join(os.path.dirname(__file__), 'db.sqlite3')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Check vendedores
    print("Checking vendedores table:")
    cursor.execute("SELECT * FROM vendedores")
    print(cursor.fetchall())
    
    # Check ventas
    print("\nChecking ventas table:")
    cursor.execute("SELECT * FROM ventas")
    print(cursor.fetchall())
    
    # Check reglas
    print("\nChecking reglas table:")
    cursor.execute("SELECT * FROM reglas")
    print(cursor.fetchall())
    
    conn.close()

if __name__ == "__main__":
    check_data()