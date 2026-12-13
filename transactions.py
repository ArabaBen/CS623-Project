# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 17:29:09 2026
Description: CS 623 Project  Postgre Database Tranactions
@author: arabaOcran

"""

import psycopg2
from db_connection import connect_db


#trans1: Delete product p1
def transaction1(cursor):
    cursor.execute("""
        DELETE FROM Product
        WHERE prodid = 'p1';
    """)


#trans2 - Delete depot d1
def transaction2(cursor):
    cursor.execute("""
        DELETE FROM Depot
        WHERE depid = 'd1';
    """)


#trans3 : update product p1 to pp1
def transaction3(cursor):
    cursor.execute("""
        UPDATE Product
        SET prodid = 'pp1'
        WHERE prodid = 'p1';
    """)


#trans 4: update depot d1 to dd1
def transaction4(cursor):
    cursor.execute("""
        UPDATE Depot
        SET depid = 'dd1'
        WHERE depid = 'd1';
    """)


#trans5: Insert new product and stock
def transaction5(cursor):
    cursor.execute("""
        INSERT INTO Product (prodid, pname, price)
        VALUES ('p100', 'cd', 5);
    """)

    cursor.execute("""
        INSERT INTO Stock (prodid, depid, quantity)
        VALUES ('p100', 'd2', 50);
    """)


#tranaction6: Insert new depot and stock
def transaction6(cursor):
    cursor.execute("""
        INSERT INTO Depot (depid, addr, volume)
        VALUES ('d100', 'Chicago', 100);
    """)

    cursor.execute("""
        INSERT INTO Stock (prodid, depid, quantity)
        VALUES ('p1', 'd100', 100);
    """)


#ACID properites
def execute_transaction(conn, transaction):
    try:
        conn.set_session(
            isolation_level="SERIALIZABLE",
            autocommit=False
        )

        with conn.cursor() as cursor:
            transaction(cursor)

        conn.commit()
        print("Transaction committed successfully.")

    except psycopg2.Error as error:
        conn.rollback()
        print("Transaction failed:", error)
        print("Transaction rolled back.")