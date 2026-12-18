class Movie: 
    """A movie being shown in the cinema with its details"""

    def __init__(self, title, genre, runtime, ticket_price):
        """Sets the movie up with its details."""
        self.title = title
        self.genre = genre
        self.runtime = runtime
        self.ticket_price = ticket_price

    def __str__(self):
        """The movie's data in readable text"""
        return (f"Title: {self.title}, "
                f"Genre: {self.genre}, "
                f"Runtime: {self.runtime} minutes, "
                f"Ticket Price: EUR {self.ticket_price:.2f}")

    def family_friendly(self):
        """Returns the recommended audience age based on the genre"""
        if self.genre in ["Animation", "Adventure", "Musical", "Fantasy"]:
            return "All Ages"
        elif self.genre in ["Action", "Romance", "Comedy", "Thriller"]:
            return "PG 13"
        else:
            return "18+" 

    def discount(self, customer_type):
        """Returns the ticket price after the customer's discount"""
        if customer_type == "Student" or customer_type == "student":
            return self.ticket_price * 0.9
        elif customer_type == "Senior" or customer_type == "senior":
            return self.ticket_price * 0.85
        elif customer_type == "Veteran" or customer_type == "veteran":
            return self.ticket_price * 0.8
        else:
            return self.ticket_price

    def m_length(self):
        """Returns whether the movie is long, short or medium based on the runtime"""
        if self.runtime < 100:
            return "Short"
        elif self.runtime >= 100 and self.runtime <= 130:
            return "Medium"
        else:
            return "Long"


