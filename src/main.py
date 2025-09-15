import random


class RockPaperScissors:
    """Main class for Rock Paper Scissors game."""
    def __init__(self, name: str):
        self.list_game = ["rock", "paper", "scissors"]
        self.name = name.lower().strip()
        print(f' === Hello {self.name}, Wellcome to this game. ===')

    def get_player_choice(self):
        user_choice = input(f'which one you select? {self.list_game} :').lower()
        if user_choice in self.list_game :
            print("Your choice: ", user_choice)
            return user_choice
        print(f"Invlaid choice, You must select from {self.list_game}")
        return self.get_player_choice()

    def get_pc_choice(self):
        """Get computer choice randomly from choices: rock, paper, scissors"""
        pc_choice = random.choice(self.list_game)
        print("Computer choice: ", pc_choice)
        return pc_choice
    
    def winner(self, user_choice: str, pc_choice: str) -> str:
        """Decide the winner of the game based on user and computer choices

        :param user_choice: The choice of the user
        :param pc_choice: The choice of the computer
        :return: The result of the game
        """
        with_combinations = [("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")]
        compare = (user_choice, pc_choice)
        if user_choice == pc_choice :
                return "its is Tie"
        elif compare == with_combinations[0] or compare == with_combinations[1] or compare == with_combinations[2] :
            return f' Congratulations!!! {self.name} is winner '
            
        return f'Oh no, Computer is weinner'
            
    def play(self):
        """Play the game
        - Get user choice.
        - Get computer choice.
        - Decide the winner.
        - Print the result.
        """
        user_choice = self.get_player_choice()
        pc_choice = self.get_pc_choice()
        print(self.winner(user_choice, pc_choice))
        

        
if __name__ == "__main__":
    name = input("What's your name: ")
    while True:
        if not name.isalpha():
            print("Invalid input, please enter a valid name (letters only).")
            continue
        
        game = RockPaperScissors(name)
        game.play()

        continue_game = input("Do you want to play again? (Enter any key to play again, enter q/Q to exit!) ")
        if continue_game.lower() == 'q':
            print("Goodbye, Thank you for playing.")
            break
