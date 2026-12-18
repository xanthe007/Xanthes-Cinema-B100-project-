# Xanthe's Cinema ~ B100-project

## Purpose
This program helps Xanthe's Cinema to keep track of all the movies, registered customers, and tickets linked to the cinema. It allows users to view what movies are currently available, register as a customer, and buy tickets. The program stores a list of the current movies being shown in a text file that the program loads when the user asks to see the available movies.

## How to install and run
1. Install Python 3 from python.org
2. Download this repository
3. Open a terminal with this project. Make sure 'movies.txt' is in the same folder as 'main.py' as the program needs it to function correctly.
4. Run the program with 'python3 main.py'
5. Follow the menu on screen and type 'exit' to quit

## Example useage
'''
Welcome to Xanthe's Cinema!
1. Show Movies
2. Add Customer
3. Buy Ticket
Please enter your choice (1-3) or enter 'exit' to quit: 2
Enter your name: Xanthe
Enter your age: 19
Are you a Student or Veteran? If yes, enter which one. If not, enter 'No': No
Customer Xanthe registered successfully!
Welcome to Xanthe's Cinema!
1. Show Movies
2. Add Customer
3. Buy Ticket
Please enter your choice (1-3) or enter 'exit' to quit: 3
Enter the movie you want a ticket for: Terrifier 3
Enter your name: Xanthe
Enter the seat number you want to book: E14
Ticket sold successfully! Ticket details:
Movie: Terrifier 3, Customer: Xanthe, Seat Number: E14, Price: EUR 12.90
'''

## Key Features
- Shows available movies from text file
- Registers customers
- Works out whether user is a senior from age
- asks student if they are a student or a veteran to apply a discount
- sells ticket and prints reciept

## Files
- main.py
- movie.py
- ticket.py
- customer.py
- cinema.py
- movies.txt
