import random
import tkinter as tk

# Initialize scores
cscore = 0
hscore = 0

# Create main window
root = tk.Tk()
root.title("Stone Paper Scissors")
root.geometry("400x400")

# Labels
title = tk.Label(root, text="Stone Paper Scissors", font=("Arial", 18))
title.pack(pady=10)

score_label = tk.Label(root, text="You: 0  Computer: 0", font=("Arial", 14))
score_label.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Game logic
def play(user):
    global cscore, hscore

    com = random.randint(1, 3)

    if user == com:
        result = "Draw 🤝"
    elif (user == 1 and com == 3) or (user == 2 and com == 1) or (user == 3 and com == 2):
        hscore += 1
        result = "You won this round 🎉"
    else:
        cscore += 1
        result = "Computer won this round 🤖"

    # Update UI
    score_label.config(text=f"You: {hscore}  Computer: {cscore}")
    result_label.config(text=result)

    # Check winner
    if cscore == 5:
        result_label.config(text="Computer won the game 😒")
        disable_buttons()
    elif hscore == 5:
        result_label.config(text="Congratulations! You won 🥳")
        disable_buttons()

def disable_buttons():
    stone_btn.config(state="disabled")
    paper_btn.config(state="disabled")
    scissors_btn.config(state="disabled")

# Buttons
stone_btn = tk.Button(root, text="Stone 🪨", width=15, command=lambda: play(1))
stone_btn.pack(pady=5)

paper_btn = tk.Button(root, text="Paper 📄", width=15, command=lambda: play(2))
paper_btn.pack(pady=5)

scissors_btn = tk.Button(root, text="Scissors ✂️", width=15, command=lambda: play(3))
scissors_btn.pack(pady=5)

# Run app
root.mainloop()