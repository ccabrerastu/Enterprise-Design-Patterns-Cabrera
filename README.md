# 🏦 Bank System with Design Patterns

This project demonstrates **Enterprise Design Patterns** in Python, illustrating how to structure a simple banking system with maintainable, scalable, and testable code. It also applies **Domain Model, Table Data Gateway, and Service Layer** patterns.



## 🛠️ How It Works

1. **Domain Model**: `Account` and `Customer` encapsulate the core business data and behavior.  
2. **Table Data Gateway**: `AccountGateway` abstracts data access (simulated in memory for this demo).  
3. **Service Layer**: `BankService` orchestrates operations between accounts and customers.  

The code demonstrates **SOLID principles**:  
- **SRP**: Each class has a single responsibility.  
- **OCP**: Classes can be extended (e.g., new account types) without modifying existing ones.  
- **LSP**: Subclasses like `Account` maintain expected behavior.  
- **DRY**: Reusable methods like `deposit` and `withdraw`.  
- **KISS**: Simple design, easy to read and maintain.  

## ▶️ Running the Project

1. Install dependencies:

```bash
pip install -r requirements.txt
Run the demo:
```
2. Run: 

```bash
python -m src.main
```

3. Expected Output:

```bash
Alice's balance: $300.0
Bob's balance: $300.0
```

4. Run tests:

```bash
pytest
All tests should pass:
5 passed in 0.03s
```
