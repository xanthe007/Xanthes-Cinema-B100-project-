from ticket import Ticket
from movie import Movie

class Cinema:
    """The manager that holds all movies, customers, and tickets"""

    def __init__(self):
        """Creates 3 empty lists"""
        self.movies = []
        self.tickets = []
        self.customers = []

    def add_movie(self, movie):
        """Adds a movie to the cinema"""
        self.movies.append(movie)

    def customer_list(self, customer):
        """Registers a customer to the cinema"""
        self.customers.append(customer)

    def find_movie(self, title):
        """Searches for a movie by title, returning None if nothing matches"""
        for movie in self.movies:
            if movie.title.strip().lower() == title.strip().lower():
                return movie
        return None

    def find_customer(self, name):
        """Searches for a customer by name, returning None if nothing matches"""
        for customer in self.customers:
            if customer.name.strip().lower() == name.strip().lower():
                return customer
        return None

    def show_movies(self):
        """Prints all movies, or a message if there are none available"""
        if len(self.movies) <= 0:
            print("No movies are currently available.")
        else:
            for movie in self.movies:
                print(movie)

    def sell_ticket(self, title, customer_name, seat):
        """Creates a ticket and returns None if the movie or customer isn't found"""
        movie = self.find_movie(title)
        customer = self.find_customer(customer_name)
        if movie and customer:
            price = movie.discount(customer.customer_type)
            ticket = Ticket(movie, customer, seat, price)
            self.tickets.append(ticket)
            customer.add_ticket(ticket)
            return ticket
        else:
            return None

    def save_movies(self, file):
        """Writes the movies into a text file"""
        with open(file, 'w') as f:
            for movie in self.movies:
                f.write(f"{movie.title}, "
                        f"{movie.genre}, "
                        f"{movie.runtime}, "
                        f"{movie.ticket_price}\n")

    def load_movies(self, file):
        """Reads movies from the text file and returns an error if it is missing"""
        try:
            with open(file, 'r') as f:
                for line in f:
                    title, genre, runtime, ticket_price = line.strip().split(', ')
                    movie = Movie(title, genre, int(runtime), float(ticket_price))
                    self.add_movie(movie)
        except FileNotFoundError:
            print("File ", file, "not found. No movies are currently loaded.")