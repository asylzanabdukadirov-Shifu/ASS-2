# ASS-2
# Assignment 2 — Banking System (Python Version)

## Student Information

Name: Assylzhan
Group: SE2512

---

## Project Description

This project simulates a simple banking system using logical and physical data structures.
The system allows users to create accounts, perform transactions, and manage banking operations.

---

## Data Structures Used

### List (as LinkedList)

Used to store all bank accounts:

* Add account
* Display accounts
* Search account

### Stack (list)

Used for transaction history (LIFO):

* Store deposit and withdraw operations
* Undo last transaction
* View last transaction

### Queue (deque)

Used for bill payments (FIFO):

* Add bill
* Process bill
* Display queue

### Array (fixed list)

Used to store 3 predefined accounts.

---

## Features

### Account Management

* Add new account
* Display all accounts
* Search account by username

### Transactions

* Deposit money
* Withdraw money
* Update balance

### Transaction History

* Save transactions
* Show last transaction
* Undo last transaction

### Bill Payment Queue

* Add bills to queue
* Process bills in order
* Display queue

### Array

* Store and display predefined accounts

---

## How to Run

1. Install Python
2. Run the file:

```bash
python main.py
```

---

## Example Output

```
1 - Add account
2 - Show accounts
3 - Search account
4 - Deposit
5 - Withdraw
...
```

---

## Summary

In this assignment:

* Implemented LinkedList (using Python list), Stack, Queue, and Array
* Built a working banking system
* Applied object-oriented programming concepts

---

## Notes

* Python list is used instead of LinkedList
* deque is used for queue implementation

---

## Conclusion

This project demonstrates how data structures can be used to simulate real banking operations.
