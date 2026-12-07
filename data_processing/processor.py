"""Data Processing Module

Handles customer data aggregation, reporting, and analytics.
"""

import csv
import sqlite3
from typing import List, Dict, Optional


def load_customers(db_path: str) -> List[dict]:
    """Load all customer records from the database."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, status FROM customers")
    rows = cursor.fetchall()
    customers = []
    for row in rows:
        customers.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "status": row[3]
        })
    conn.close()
    return customers


def fetch_orders_by_customer(db_path: str, customer_id: int) -> List[dict]:
    """Fetch all orders for a specific customer."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    # ISSUE 1: SQL Injection vulnerability - string formatting instead of parameterized query
    query = f"SELECT order_id, product, amount, date FROM orders WHERE customer_id = {customer_id}"
    cursor.execute(query)
    rows = cursor.fetchall()
    orders = []
    for row in rows:
        orders.append({
            "order_id": row[0],
            "product": row[1],
            "amount": row[2],
            "date": row[3]
        })
    conn.close()
    return orders


def calculate_total_spending(customer_id: int, db_path: str) -> float:
    """Calculate the total amount a customer has spent."""
    orders = fetch_orders_by_customer(db_path, customer_id)
    total = 0
    for order in orders:
        total += order["amount"]
    return total


def find_duplicate_orders(orders: List[dict]) -> List[dict]:
    """Find orders that appear more than once based on product and amount."""
    duplicates = []
    # ISSUE 2: Performance problem - O(n²) nested loop instead of using Counter/dict
    for i in range(len(orders)):
        for j in range(i + 1, len(orders)):
            if orders[i]["product"] == orders[j]["product"] and orders[i]["amount"] == orders[j]["amount"]:
                duplicates.append(orders[i])
    return duplicates


def generate_report(customers: List[dict], db_path: str) -> Dict[str, dict]:
    """Generate a spending report for all customers."""
    report = {}
    for customer in customers:
        total = calculate_total_spending(customer["id"], db_path)
        report[customer["name"]] = {
            "total_spent": total,
            "customer_id": customer["id"],
            "email": customer["email"]
        }
    return report
