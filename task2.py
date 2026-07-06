import os
import random
import time

def clear_screen():
    """Clears the terminal for a clean UI experience."""
    os.system('cls' if os.name == 'nt' else 'clear')

class TicTacToe:
    def __init__(self):
        # Initialize a blank board (1-9 positions)
        self.board = [" " for _ in range(9)]
        self.human_marker = "X"
        self.ai_marker = "O"
        # Tracks every move made for the post-game replay
        self.move_history = [] 

    def print_board(self, custom_board=None):
        """Renders a clean, stylized board."""
        b = custom_board if custom_board else self.board
        print("\n" + " " * 10 + "╔═══╦═══╦═══╗")
        print(" " * 10 + f"║ {b[0]} ║ {b[1]} ║ {b[2]} ║")
        print(" " * 10 + "╠═══╬═══╬═══╣")
        print(" " * 10 + f"║ {b[3]} ║ {b[4]} ║ {b[5]} ║")
        print(" " * 10 + "╠═══╬═══╬═══╣")
        print(" " * 10 + f"║ {b[6]} ║ {b[7]} ║ {b[8]} ║")
        print(" " * 10 + "╚═══╩═══╩═══╝\n")

    def print_instructions(self):
        """Shows the beginner positional guide."""
        print("Position Guide: Choose a number (1-9) to place your marker:")
        guide_board = [str(i) for i in range(1, 10)]
        self.print_board(guide_board)
        print("-" * 45)

    def is_moves_left(self, board):
        return " " in board

    def check_winner(self, b, marker):
        """Checks rows, columns, and diagonals for a win."""
        win_states = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
            [0, 4, 8], [2, 4, 6]             # Diagonals
        ]
        return any(all(b[cell] == marker for cell in state) for state in win_states)

    def get_available_moves(self, board):
        return [i for i, cell in enumerate(board) if cell == " "]

    def minimax(self, board, depth, is_max):
        """The core AI logic that makes the AI completely unbeatable."""
        # Base Cases: Evaluate terminal states
        if self.check_winner(board, self.ai_marker):
            return 10 - depth
        if self.check_winner(board, self.human_marker):
            return depth - 10
        if not self.is_moves_left(board):
            return 0

        if is_max:
            best = -1000
            for move in self.get_available_moves(board):
                board[move] = self.ai_marker
                best = max(best, self.minimax(board, depth + 1, False))
                board[move] = " "  # Undo move
            return best
        else:
            best = 1000
            for move in self.get_available_moves(board):
                board[move] = self.human_marker
                best = min(best, self.minimax(board, depth + 1, True))
                board[move] = " "  # Undo move
            return best

    def find_best_move(self):
        """Calculates the optimal move using Minimax."""
        best_val = -1000
        best_move = -1

        for move in self.get_available_moves(self.board):
            self.board[move] = self.ai_marker
            move_val = self.minimax(self.board, 0, False)
            self.board[move] = " "  # Undo

            if move_val > best_val:
                best_val = move_val
                best_move = move

        return best_move

    def make_move(self, position, marker):
        self.board[position] = marker
        # Save historical snapshot of the board for the replay feature
        self.move_history.append((marker, list(self.board)))

    def play_replay(self):
        """Animates a step-by-step playback of the completed game."""
        clear_screen()
        print("=== MATCH REPLAY SYSTEM ===")
        temp_board = [" " for _ in range(9)]
        self.print_board(temp_board)
        time.sleep(1)

        for turn, (marker, board_state) in enumerate(self.move_history, 1):
            clear_screen()
            print(f"=== MATCH REPLAY SYSTEM (Turn {turn}: Player {marker}) ===")
            self.print_board(board_state)
            time.sleep(1.2) # Delay to create video playback effect
            
        print("End of Replay. Thanks for watching!")

# --- Game Runner Flow ---
def main():
    clear_screen()
    print("WELCOME TO THE AI TIC-TAC-TOE")
    print("-" * 45)
    
    print("Choose AI Subsystem Personality:")
    print("1: Novice (Makes random errors - Easier)")
    print("2: Grandmaster (Uses Minimax Algorithm - Unbeatable)")
    
    choice = ""
    while choice not in ["1", "2"]:
        choice = input("Enter choice (1 or 2): ").strip()
    
    difficulty = "easy" if choice == "1" else "hard"
    
    game = TicTacToe()
    clear_screen()
    game.print_instructions()

    # Main game loop
    while game.is_moves_left(game.board):
        # --- HUMAN TURN ---
        try:
            move = int(input(" Your move (1-9): ")) - 1
            if move not in range(9) or game.board[move] != " ":
                print("Invalid or taken slot! Try again.")
                continue
        except ValueError:
            print("Please enter a valid number between 1 and 9.")
            continue

        game.make_move(move, game.human_marker)
        clear_screen()
        print("Current Match Status:")
        game.print_board()

        if game.check_winner(game.board, game.human_marker):
            print("Amazing! You defeated the AI!\n")
            break
            
        if not game.is_moves_left(game.board):
            break

        # --- AI TURN ---
        print("AI is calculating its counter-strategy...")
        time.sleep(0.8) # Simulates artificial thinking delay
        
        if difficulty == "easy":
            # Pick a random vacant spot
            ai_move = random.choice(game.get_available_moves(game.board))
        else:
            # Use smart math algorithm
            ai_move = game.find_best_move()

        game.make_move(ai_move, game.ai_marker)
        clear_screen()
        print("Current Match Status:")
        game.print_board()

        if game.check_winner(game.board, game.ai_marker):
            print("Game Over! The AI outsmarted you.\n")
            break

    if not game.check_winner(game.board, game.human_marker) and not game.check_winner(game.board, game.ai_marker):
        print("It's a strategic draw! Excellent defense.\n")

    # Offer Game Playback
    replay_choice = input("Would you like to watch a replay of this match? (y/n): ").strip().lower()
    if replay_choice == 'y':
        game.play_replay()

if __name__ == "__main__":
    main()