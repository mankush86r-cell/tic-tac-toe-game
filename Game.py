## tic-tac-toe game

from cProfile import label
from logging import root
import tkinter as tk
from tkinter import messagebox

def check_winner():
    global winner

    for combo in [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]:
        if (
            buttons[combo[0]]["text"] != "" and
            buttons[combo[0]]["text"] == buttons[combo[1]]["text"] ==
            buttons[combo[2]]["text"]
        ):
            winner = True

            buttons[combo[0]].config(bg="lightgreen")
            buttons[combo[1]].config(bg="lightgreen")
            buttons[combo[2]].config(bg="lightgreen")

            player = buttons[combo[0]]["text"]

            messagebox.showinfo(
                "Tic-Tac-Toe",
                f"Player {player} wins!"
            )

            root.after(100, root.destroy)
            return
            
def on_button_click(index):
    if winner:
        return

    if buttons[index]["text"] == "":
        buttons[index]["text"] = current_player
        check_winner()

        if not winner:
            toggle_player()
        
        
def toggle_player():
    global current_player
    current_player = "X" if current_player == "O" else "O"
    label.config(text=f"Player {current_player}'s turn")
    
root = tk.Tk()
root.title("Tic-tac-toe")

buttons = [tk.Button(root, text="", font=("normal", 20), width=5, height=2, command=lambda i=i: on_button_click(i)) for i in range(9)]

for i, button in enumerate(buttons):
    button.grid(row=i//3, column=i%3)
    
current_player = "X"
winner = False
label = tk.Label(root, text=f"Player {current_player}'s turn", font=("normal", 15))
label.grid(row=3, column=0, columnspan=3)

root.mainloop()