"""The menu that runs the cinema's program 
allows users to view available movies, register as a customer and buy a ticket,
only ends once 'exit' is entered"""

from customer import Customer
from cinema import Cinema

cinema = Cinema()
cinema.load_movies("movies.txt")

while True:
    print("Welcome to Xanthe's Cinema!")
    print("1. Show Movies")
    print("2. Add Customer")
    print("3. Buy Ticket")

    answer = input("Please enter your choice (1-3) or enter 'exit' to quit: ")

    if answer == "1":
        cinema.show_movies()
        
    elif answer == "2":
        name = input("Enter your name: ")
        try:
            age = int(input("Enter your age: "))
        
            if age <= 0:
                print("Please enter a real age")
                continue
            elif age > 120:
                print("Please enter your real age")
                continue
            elif age >= 65:
                customer_type = "Senior" 

            else:
                discount_eligibility = input("Are you a Student or Veteran? " 
                                            "If yes, enter which one. "
                                            "If not, enter 'No': ")
                
                if discount_eligibility.lower() == "student":
                    customer_type = "Student"
                elif discount_eligibility.lower() == "veteran":
                    customer_type = "Veteran"
                else:
                    customer_type = "No Discount"

        except ValueError:
            print("Invalid input. Please enter a valid age.")
            continue

        customer = Customer(name, age, customer_type)
        cinema.customer_list(customer)
        print(f"Customer {name} registered successfully!")

    elif answer == "3":
        title = input("Enter the movie you want a ticket for: ")
        customer_name = input("Enter your name: ")
        seat = input("Enter the seat number you want to book: ")
        ticket = cinema.sell_ticket(title, customer_name, seat)

        if ticket:
            print(f"Ticket sold successfully! Ticket details:\n{ticket}")
        else:
            print("Ticket sale failed. Movie and/or customer was not found")

    elif answer.lower() == "exit":
        print("Have an amazing day! Goodbye!")
        break

    else:
        print("Please chose options: 1, 2, 3, or exit")
