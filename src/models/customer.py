class Customer:
    def __init__(self, customer_id: int, name: str):
        self.customer_id = customer_id
        self.name = name

    def get_info(self) -> str:
        return f"Customer {self.customer_id}: {self.name}"
