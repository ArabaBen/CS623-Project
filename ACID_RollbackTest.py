# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 17:57:49 2026

Description: CS 623 Project- ACID PROPERITES ROLLBACK TEST 
About: by forcing a foreign key violation to prove that Postgre SQL rollbacks on an unsucessful tranbsaction
 
@author: arabaOcran
"""

from db_connection import connect_db
from transactions import execute_transaction
from main import reset_database, display_tables


def failed_transaction(cursor):

    # Valid insertion
    cursor.execute("""
        INSERT INTO Product (prodid, pname, price)
        VALUES ('p999', 'test', 10);
    """)

    # Invalid insertion: depot d999 does not exist
    cursor.execute("""
        INSERT INTO Stock (prodid, depid, quantity)
        VALUES ('p999', 'd999', 50);
    """)


if __name__ == "__main__":
    conn = connect_db()

    try:
        reset_database(conn)

        print("\n===== BEFORE TRANSACTION =====")
        display_tables(conn)

        print("\n===== TESTING ROLLBACK =====")
        execute_transaction(conn, failed_transaction)

        print("\n===== AFTER ROLLBACK =====")
        display_tables(conn)

    finally:
        conn.close()