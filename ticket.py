class Ticket:
    """A ticket linking a movie, customer and a seat"""

    def __init__(self, movie, customer, seat_number, price):
        """Sets up the ticket"""
        self.movie = movie
        self.customer = customer
        self.seat_number = seat_number
        self.price = price
        self.is_cancelled = False

    def __str__(self):
        """Returns the ticket as a receipt"""
        return (f"Movie: {self.movie.title}, "
                f"Customer: {self.customer.name}, "
                f"Seat Number: {self.seat_number}, "
                f"Price: EUR {self.price:.2f}")

    def get_price(self):
        """returns the price"""
        return self.price

    def cancel_ticket(self):
        """Marks the ticket cancelled and sets the price to 0"""
        self.is_cancelled = True
        self.price = 0

    def is_valid(self):
        """Returns True if the ticket isn't cancelled"""
        if self.is_cancelled == True:
            return False
        else:
            return True