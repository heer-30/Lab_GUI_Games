import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.configure(bg="#f0f0f0")
        self.reset_scores()
        self.current_player = "X"
        self.board = [" " for _ in range(9)]
        self.buttons = []
        self.create_board()

    def create_board(self):
        self.frame = tk.Frame(self.root, bg="#f0f0f0")
        self.frame.pack()

        for i in range(3):
            for j in range(3):
                btn = tk.Button(self.frame, text=" ", font=('Arial', 20, 'bold'), height=2, width=5, bg="#ffffff", fg="#000000",
                                command=lambda row=i, col=j: self.make_move(row, col))
                btn.grid(row=i, column=j, padx=5, pady=5)
                self.buttons.append(btn)

        self.info_label = tk.Label(self.root, text=f"Player {self.current_player}'s turn", font=('Arial', 14, 'bold'), bg="#f0f0f0")
        self.info_label.pack(pady=10)
        
        self.score_label = tk.Label(self.root, text=self.get_score_text(), font=('Arial', 12, 'bold'), bg="#f0f0f0")
        self.score_label.pack(pady=5)

        self.restart_button = tk.Button(self.root, text="Restart Game", font=('Arial', 12, 'bold'), bg="#ff3333", fg="white", command=self.restart_game)
        self.restart_button.pack(pady=5)

    def make_move(self, row, col):
        index = row * 3 + col
        if self.board[index] == " ":
            self.board[index] = self.current_player
            self.buttons[index].config(text=self.current_player)
            
            if self.check_winner(self.current_player):
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
                self.update_score(self.current_player)
                self.reset_board()
                return

            if " " not in self.board:
                messagebox.showinfo("Game Over", "It's a draw!")
                self.update_score("draw")
                self.reset_board()
                return

            self.current_player = "O" if self.current_player == "X" else "X"
            self.info_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self, player):
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        return any(all(self.board[pos] == player for pos in combo) for combo in win_combinations)
    
    def update_score(self, result):
        if result == "X":
            self.x_wins += 1
        elif result == "O":
            self.o_wins += 1
        else:
            self.draws += 1

        self.score_label.config(text=self.get_score_text())

    def reset_board(self):
        self.board = [" " for _ in range(9)]
        for btn in self.buttons:
            btn.config(text=" ")
        self.current_player = "X"
        self.info_label.config(text=f"Player {self.current_player}'s turn")
    
    def restart_game(self):
        self.reset_scores()
        self.reset_board()
        self.score_label.config(text=self.get_score_text())
    
    def reset_scores(self):
        self.x_wins = 0
        self.o_wins = 0
        self.draws = 0
    
    def get_score_text(self):
        return f"Score: X wins: {self.x_wins} | O wins: {self.o_wins} | Draws: {self.draws}"

if __name__ == "__main__":
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()