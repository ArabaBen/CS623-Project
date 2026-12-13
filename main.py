# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 17:51:14 2026

Description: CS 623 Project  Postgre Database Tranactions-main
@author: arabaOcran

"""

from pathlib import Path
from db_connection import connect_db
from transactions import (
    transaction1,
    transaction2,
    transaction3,
    transaction4,
    transaction5,
    transaction6,
    execute_transaction
)


# Restore original sample data
def reset_database(conn):
    with conn:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM Stock;")
            cursor.execute("DELETE FROM Product;")
            cursor.execute("DELETE FROM Depot;")

            sample_file = Path(__file__).parent / "sampleData.sql"
            cursor.execute(sample_file.read_text(encoding="utf-8"))

    print("Original database restored.")


# Display all three tables
def display_tables(conn):
    with conn:
        with conn.cursor() as cursor:
            for table in ["Product", "Depot", "Stock"]:
                print(f"\n{table.upper()} TABLE")
                print("-" * 45)

                cursor.execute(f"SELECT * FROM {table} ORDER BY 1, 2;")

                columns = [desc[0] for desc in cursor.description]
                print(" | ".join(columns))

                for row in cursor.fetchall():
                    print(" | ".join(str(value) for value in row))


# Transaction menu
def main():
    conn = connect_db()

    transactions = {
        "1": transaction1,
        "2": transaction2,
        "3": transaction3,
        "4": transaction4,
        "5": transaction5,
        "6": transaction6
    }

    try:
        while True:
            print("\n===== CS623 FINAL PROJECT =====")
            print("1. Delete product p1")
            print("2. Delete depot d1")
            print("3. Update product p1 to pp1")
            print("4. Update depot d1 to dd1")
            print("5. Insert product p100 and stock")
            print("6. Insert depot d100 and stock")
            print("0. Exit")

            choice = input("\nSelect a transaction: ")

            if choice == "0":
                break

            if choice not in transactions:
                print("Invalid selection.")
                continue

            reset_database(conn)

            print("\n===== BEFORE TRANSACTION =====")
            display_tables(conn)

            print(f"\n===== EXECUTING TRANSACTION {choice} =====")
            execute_transaction(conn, transactions[choice])

            print("\n===== AFTER TRANSACTION =====")
            display_tables(conn)

    finally:
        conn.close()
        print("Database connection closed.")


if __name__ == "__main__":
    main()