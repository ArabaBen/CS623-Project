# CS623-Project
CS623 DATABASE MANAGEMENT SYSTEM FINAL PROJECT FOR FALL2026: 

This Project testing understanding of transactions and ACID property transactions using Python and PostgreSQL. This repository contains sample transaction datasets including a ACID rollback test. Reactive constraints are also implemented using ON DELETE CASCADE and ON UPDATE CASCADE

**Tools:**
* Python (Sypder ide)
* pgAdmin4 
* PostgreSQL

**Project Overview Tasks: from project docx**
"This is the list of transactions to be implemented:
1.	The product p1 is deleted from Product and Stock.
2.	The depot d1 is deleted from Depot and Stock.
3.	The product p1 changes its name to pp1 in Product and Stock.
4.	The depot d1 changes its name to dd1 in Depot and Stock.
5.	We add a product (p100, cd, 5) in Product and (p100, d2, 50) in Stock.
6.	We add a depot (d100, Chicago, 100) in Depot and (p1, d100, 100) in Stock.
"

**What these codes do:**
1. delet product p1 from Product and Stock
2.delete depot d1 from Depot and Stock.
3. update product ID p1 to pp1
4.update depot ID d1 to dd1
5.insert a new product and its stock record
6.insert a new depot and its stock record
7. test ACID property of PostgreSQL

**ACID Impletementd and Tested:**

1. **_Atomicity_:** testing if transactions will be all-or-nothing. If any part fails, the entire transaction is rolled back to keep the database consistent. Using Commit and Abort/Rollback
2. **_Consistency_** the database must remain in a valid state before and after a transaction so all Primary keys, foreign keys, and referential integrity constraints.
3. **_Isolation:_** All transactions running independent of each other
4. **_Durability:_** PostgreSQL remains persistent after any and all committed transactions. Ensuring that once a transaction is committed, its changes are permanently saved, even if the system fails. 
