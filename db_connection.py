# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 17:29:09 2026
Description: CS 623 Project  Postgre Database Connection
@author: arabaOcran

"""

import psycopg2
from getpass import getpass

def connect_db():
    return psycopg2.connect(
        database="cs623_project",
        user="postgres",
        password=getpass("PostgreSQL password: "),
        host="localhost",
        port="5432"
    )

# Test database connection
if __name__ == "__main__":
    try:
        conn = connect_db()
        print("Successfully connected to PostgreSQL!")
        conn.close()

    except psycopg2.Error as error:
        print("Connection failed:", error)