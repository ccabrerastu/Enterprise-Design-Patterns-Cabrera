from src.models.customer import Customer

def test_customer_creation():
    c = Customer(1, "Alice")
    assert c.customer_id == 1
    assert c.name == "Alice"

def test_customer_info():
    c = Customer(2, "Bob")
    assert c.get_info() == "Customer 2: Bob"
