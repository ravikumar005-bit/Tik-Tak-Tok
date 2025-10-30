# Tic Tac Toe Game in Python (Tkinter UI/UX Design)

import tkinter as tk
from tkinter import messagebox

# --- Game Logic ---
current_player = "X"
buttons = []

def check_winner():
    """Check all winning combinations."""
    for combo in [
        (0,1,2), (3,4,5), (6,7,8),  # rows
        (0,3,6), (1,4,7), (2,5,8),  # columns
        (0,4,8), (2,4,6)             # diagonals
    ]:
        a, b, c = combo
        if (buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"]) and buttons[a]["text"] != "":
            highlight_winner(combo)
            messagebox.showinfo("🏆 Winner!", f"Player {buttons[a]['text']} wins!")
            reset_board()
            return
    if all(btn["text"] != "" for btn in buttons):
        messagebox.showinfo("🤝 Draw", "It's a tie!")
        reset_board()

def highlight_winner(combo):
    """Highlight winning cells."""
    for i in combo:
        buttons[i].config(bg="#00ff99", fg="black")

def make_move(index):
    """Handle button click."""
    global current_player
    if buttons[index]["text"] == "":
        buttons[index]["text"] = current_player
        buttons[index].config(fg="#00ff99" if current_player == "X" else "#ff4d4d")
        check_winner()
        current_player = "O" if current_player == "X" else "X"
        label_turn.config(text=f"Turn: {current_player}")
    else:
        messagebox.showwarning("Invalid Move", "That spot is already taken!")

def reset_board():
    """Reset the game board."""
    global current_player
    current_player = "X"
    label_turn.config(text=f"Turn: {current_player}")
    for btn in buttons:
        btn.config(text="", bg="#2b2b2b", fg="white")

# --- UI Setup ---
root = tk.Tk()
root.title("🎮 Tic Tac Toe")
root.geometry("400x500")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

# Title
title_label = tk.Label(root, text="TIC TAC TOE", font=("Arial", 20, "bold"), bg="#1e1e1e", fg="#00ff99")
title_label.pack(pady=15)

# Turn Indicator
label_turn = tk.Label(root, text=f"Turn: {current_player}", font=("Arial", 14), bg="#1e1e1e", fg="white")
label_turn.pack(pady=10)

# Game Board Frame
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack()

# Create Buttons (Grid 3x3)
for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 24, "bold"), width=5, height=2,
                    bg="#2b2b2b", fg="white", activebackground="#3b3b3b",
                    command=lambda i=i: make_move(i))
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

# Reset Button
reset_btn = tk.Button(root, text="Reset Game", font=("Arial", 12, "bold"), bg="#00ff99", fg="black",
                      command=reset_board)
reset_btn.pack(pady=20)

# Footer
footer = tk.Label(root, text="Made with ❤ in Python", font=("Arial", 10), bg="#1e1e1e", fg="#666")
footer.pack(side="bottom", pady=10)

root.mainloop()