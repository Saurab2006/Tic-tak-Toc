"""
Author: <Saurabh Kumar Yadav>
Student ID: <2592143>"""

import random #bring external functionality into this file and picks number randomly
import os.path #used to check if a leaderboard file exists
import json #used to save/load scores in dictionary format

random.seed() #initializes the random number generator


def draw_board(board):
    # develop code to draw the board
    """
    Displays the current state of the game board on the screen.
    Each row of the board is printed with separators so that
    the board layout is clear and easy to read.
    """
    print()
    for row in board: #loops row by row
        print(" | ".join(row))
        print("---------")
    print()


def welcome(board):
    # prints the welcome message
    # display the board by calling draw_board(board)
    print("Welcome to Noughts and Crosses")
    print("Player = X, Computer = O")
    draw_board(board)


def initialise_board(board):
    # develop code to set all elements of the board to one space ' '
    """
    Resets the game board by setting all cells to a single
    blank space character. This is done at the start of
    every new game.
    """
    for i in range(3):
        for j in range(3): #using nested loops go through ever cells
            board[i][j] = ' ' #set boards to empty spaces
    return board


def get_player_move(board):
    # develop code to ask the user for the cell to put the X in,
    # and return row and col
    """
    Prompts the player to choose a position between 1 and 9.
    The function validates the input, converts it into row
    and column values, and ensures the chosen cell is empty
    before returning the position.
    """
    while True: #infinite loop keep asking until valid output
        move = input("Choose a position (1-9): ")

        if move.isdigit(): #to check if the numbers contain only digit
            pos = int(move) #convert to int
            if pos >= 1 and pos <= 9: # check valid range
                row = (pos - 1) // 3 # calculate row number
                col = (pos - 1) % 3  # calculate column number

                if board[row][col] == ' ': # check if cell is empty
                    return row, col

        print("Invalid move. Try again.")


def choose_computer_move(board):
    # develop code to let the computer chose a cell to put a nought in
    # and return row and col
    """
    Selects a move for the computer by finding all empty
    cells on the board and randomly choosing one of them.
    Returns the selected row and column.
    """
    free_cells = [] #stores all empty positions

    for i in range(3):  # loop through rows
        for j in range(3): # loop through columns
            if board[i][j] == ' ': #check if board is empty
                free_cells.append((i, j)) #stores the position of the empty cell as a tuple

    row, col = random.choice(free_cells) #randomly choose one empty cells
    return row, col


def check_for_win(board, mark):
    # develop code to check if either the player or the computer has won
    # return True if someone won, False otherwise
    """
    Checks whether the given mark (X or O) has won the game.
    The function checks all rows, columns, and both diagonals.
    Returns True if a winning condition is found, otherwise False.
    """
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == mark: #win found in rows
            return True
        if board[0][i] == board[1][i] == board[2][i] == mark: #win found in columns
            return True

    if board[0][0] == board[1][1] == board[2][2] == mark: #win found in main diagnol
        return True

    if board[0][2] == board[1][1] == board[2][0] == mark: #win found in opposite diagnol
        return True

    return False


def check_for_draw(board):
    # develop cope to check if all cells are occupied
    # return True if it is, False otherwise
    """
    Checks whether the game has ended in a draw.
    A draw occurs when all board cells are filled
    and no player has won.
    """
    for row in board:
        if ' ' in row:
            return False
    return True


def play_game(board):
    # develop code to play the game
    """
    Controls the full gameplay loop.
    Handles player moves, computer moves, board updates,
    and checks for win or draw conditions.
    Returns 1 if the player wins, -1 if the computer wins,
    or 0 if the game is a draw.
    """
    initialise_board(board)
    draw_board(board)

    while True:
        # player move
        row, col = get_player_move(board) 
        board[row][col] = 'X'
        draw_board(board)

        if check_for_win(board, 'X'):
            print("You win!")
            return 1

        if check_for_draw(board):
            print("Game drawn.")
            return 0

        # computer move
        row, col = choose_computer_move(board)
        board[row][col] = 'O'
        draw_board(board)

        if check_for_win(board, 'O'):
            print("Computer wins.")
            return -1

        if check_for_draw(board):
            print("Game drawn.")
            return 0


def menu():
    # get user input of either '1', '2', '3' or 'q'
    """
    Displays the main menu and prompts the user to choose
    an option. Returns the selected menu choice.
    """
    while True:
        print("1. Play game")
        print("2. Save score")
        print("3. Show leaderboard")
        print("q. Quit")

        choice = input("Enter choice: ")

        if choice in ['1', '2', '3', 'q']:
            return choice

        print("Invalid choice.")


def load_scores():
    # develop code to load the leaderboard scores
    # from the file 'leaderboard.txt'
    # return the scores in a Python dictionary
    """
    Loads the leaderboard data from the file 'leaderboard.txt'.
    If the file does not exist, an empty dictionary is returned.
    """
    if not os.path.exists("leaderboard.txt"):
        return {}

    file = open("leaderboard.txt", "r")
    leaders = json.load(file) #It reads JSON text from a file and turns it into a Python dictionary
    file.close()

    return leaders


def save_score(score):
    # develop code to ask the player for their name
    # and then save the current score to the file 'leaderboard.txt'
    """
    Prompts the player for their name and saves the current
    score to the leaderboard file in JSON format.
    """
    name = input("Enter your name: ")

    leaders = load_scores()
    leaders[name] = score

    file = open("leaderboard.txt", "w")
    json.dump(leaders, file) #Converts or save the Python dictionary leaders into JSON format
    file.close()


def display_leaderboard(leaders):
    # develop code to display the leaderboard scores
    """
    Displays all player names and their scores from
    the leaderboard dictionary.
    """
    print("\nLeaderboard")
    for name in leaders:
        print(name, ":", leaders[name])
