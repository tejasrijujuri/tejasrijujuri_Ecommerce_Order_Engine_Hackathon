# 🛒 Ecommerce Order Engine (Hackathon Project)

## 📌 Project Overview

This project is a **Command-Line Interface (CLI) based E-commerce Backend System** developed as part of a hackathon challenge.

It simulates real-world e-commerce platforms like **Amazon / Flipkart**, handling:

* Multiple users
* Product inventory
* Order processing
* Payment failures
* Concurrency issues

The system ensures **data consistency, fault tolerance, and realistic backend behavior**.

---

## 🚀 Features Implemented

### 🧾 Product Management

* Add new products
* Prevent duplicate product IDs
* View all products
* Low stock alert system

### 🛒 Cart System

* Separate cart for each user
* Add items to cart
* Remove items from cart
* Real-time stock reservation

### 📦 Order Management

* Place order (Cart → Order)
* Cancel order
* Return product
* View all orders

### 💳 Payment Simulation

* Random success/failure
* Failure mode toggle
* Automatic rollback on failure

### 🔁 Transaction Rollback

* Restores stock if payment fails
* Ensures atomic operations (all-or-nothing)

### 🔐 Concurrency Handling

* Uses `threading.Lock`
* Prevents overselling issues

### 🎯 Coupon & Discount System

* 10% discount if total > ₹1000
* Extra 5% discount for quantity > 3

### ⚠️ Failure Injection

* Simulates system failures
* Ensures safe recovery

### 📊 Logging System

* Tracks all actions with timestamps
* Immutable logs

### 🚨 Fraud Detection

* Blocks users placing more than 3 orders per minute

---

## 🧠 Design Approach

The system follows a **modular architecture**:

* **Product Service** → Handles inventory management
* **Cart Service** → Manages user carts & stock reservation
* **Order Service** → Processes orders and state transitions
* **Payment Service** → Simulates transaction outcomes

### Key Concepts Used:

* Concurrency Control using Locks
* Atomic Transactions
* Rollback Mechanism
* Order State Management
* Failure Simulation

---

## ⚠️ Assumptions

* Uses **in-memory storage (Python dictionaries)** instead of a database
* CLI-based interface (no frontend UI)
* Payment is simulated randomly
* Concurrency is simulated using threads
* Full return implemented (partial return can be extended)

---

## ▶️ How to Run the Project

### Step 1: Clone Repository

```bash
git clone <your-repo-url>
cd <repo-name>
```

### Step 2: Run Python File

```bash
python ecommerce.py
```

### Step 3: Use Menu

Follow the on-screen menu to:

* Add products
* Manage cart
* Place orders
* Simulate failures

---

## 📋 CLI Menu

```
1. Add Product
2. View Products
3. Add to Cart
4. Remove from Cart
5. View Cart
6. Apply Coupon
7. Place Order
8. Cancel Order
9. View Orders
10. Low Stock Alert
11. Return Product
12. Simulate Concurrent Users
13. View Logs
14. Trigger Failure Mode
0. Exit
```

---

## 📌 Conclusion

This project demonstrates how real-world e-commerce systems handle:

* Concurrency issues
* Payment failures
* Data consistency
* Order lifecycle management

It provides a simplified but realistic simulation of backend systems used in large-scale applications.

---

## 🔗 GitHub Repository

(Add your repository link here after uploading)
