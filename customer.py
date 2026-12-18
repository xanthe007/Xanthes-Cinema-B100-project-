class Customer:
    """A customer with their name, age, type and tickets.""" 
    
    def __init__(self, name, age, customer_type):
        """Sets up a customer with an empty ticket list"""
        self.name = name
        self.age = age
        self.customer_type = customer_type
        self.tickets_owned = []

    def __str__(self):
        """Returns the customer's details"""
        return (f"Name: {self.name}, "
                f"Age: {self.age}, "
                f"Customer Type: {self.customer_type}, "
                f"Tickets Owned: {len(self.tickets_owned)}")

    def age_group(self):
        """Returns Senior, Adult, Teenager, or Child from their age"""
        if self.age >= 65:
            return "Senior"
        elif self.age >= 18:
            return "Adult"
        elif self.age < 13:
            return "Child"
        else:
            return "Teenager"

    def discount_eligibility(self):
        """Returns True if the customer's type is eligible for a discount"""
        if self.customer_type in ["Student", "Senior", "Veteran"]:  
            return True
        else:
            return False

    def add_ticket(self, ticket):
        """Adds a ticket to the customer's list"""
        self.tickets_owned.append(ticket)

    def count_tickets(self):
        """Returns how many tickets the customer owns"""
        return len(self.tickets_owned)


if __name__ == "__main__":
    customer1 = Customer("Alice", 67, "Senior")
    print(customer1)
    print("Age Group: ", customer1.age_group())
    print("Discount Eligibility: ", customer1.discount_eligibility())
    customer1.add_ticket("Test ticket")
    print ("Tickets Owned: ", customer1.tickets_owned)
    print("Tickets Owned: ", customer1.count_tickets())
    
    
    
