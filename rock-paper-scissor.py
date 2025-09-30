import random

def user_pick():
    print("Choose your move: Rock, Paper, or Scissors")
    selection = input().lower()
    while selection not in ['rock', 'paper', 'scissors']:
        print("Invalid input. Please choose Rock, Paper, or Scissors.")
        selection = input().lower()
    return selection

def cpu_move():
    options = ['rock', 'paper', 'scissors']
    return random.choice(options)

def check_winner(player_move, computer_move):
    if player_move == computer_move:
        return "It's a tie!"
    elif (player_move == 'rock' and computer_move == 'scissors') or \
         (player_move == 'scissors' and computer_move == 'paper') or \
         (player_move == 'paper' and computer_move == 'rock'):
        return "You win!"
    else:
        return "You lose!"

def start_game():
    print("Welcome to the Rock, Paper, Scissors game!")
    
    while True:
        player_move = user_pick()
        computer_move = cpu_move()
        
        print(f"You picked {player_move}, and the computer picked {computer_move}.")
        
        result = check_winner(player_move, computer_move)
        print(result)
        
        print("Do you want to play again? (yes/no)")
        replay = input().lower()
        if replay != 'yes':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    start_game()
