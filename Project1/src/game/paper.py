import tkinter as tk
import random

choices = ["ค้อน", "กรรไกร", "กระดาษ"]

def start_game():

    root = tk.Toplevel()
    root.title("✌️ Rock Paper Scissors")
    root.geometry("500x400")
    root.configure(bg="#1e1e2e")

    title = tk.Label(
        root,
        text="✌️ ROCK PAPER SCISSORS",
        font=("Segoe UI", 20, "bold"),
        bg="#1e1e2e",
        fg="white"
    )
    title.pack(pady=20)

    result_label = tk.Label(
        root,
        text="เลือกอาวุธของคุณ",
        font=("Segoe UI", 14),
        bg="#1e1e2e",
        fg="white"
    )
    result_label.pack(pady=20)

    def play(player):

        computer = random.choice(choices)

        if player == computer:
            result = "🤝 เสมอ!"
        elif (
            (player == "ค้อน" and computer == "กรรไกร") or
            (player == "กรรไกร" and computer == "กระดาษ") or
            (player == "กระดาษ" and computer == "ค้อน")
        ):
            result = "🎉 คุณชนะ!"
        else:
            result = "🤖 คอมชนะ!"

        result_label.config(
            text=f"""
คุณเลือก : {player}
คอมเลือก : {computer}

{result}
"""
        )

    frame = tk.Frame(root, bg="#1e1e2e")
    frame.pack()

    tk.Button(
        frame,
        text="🪨",
        font=("Segoe UI Emoji", 30),
        width=4,
        command=lambda: play("ค้อน")
    ).grid(row=0, column=0, padx=10)

    tk.Button(
        frame,
        text="✂️",
        font=("Segoe UI Emoji", 30),
        width=4,
        command=lambda: play("กรรไกร")
    ).grid(row=0, column=1, padx=10)

    tk.Button(
        frame,
        text="📄",
        font=("Segoe UI Emoji", 30),
        width=4,
        command=lambda: play("กระดาษ")
    ).grid(row=0, column=2, padx=10)