import tkinter as tk
import random

WORDS = [
    "apple","justice","ocean","freedom","school","music","fire","mirror","family",
    "power","history","money","dream","border","truth","nation","culture","identity",
    "labor","future","memory","science","language","movement","law","art","space",
    "technology","community","river","mountain","storm","shadow","light","voice",
    "signal","machine","forest","planet","energy","network","time","order","chaos"
]

class ImposterGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Imposter Game")

        self.players = []
        self.buttons = []
        self.revealed = set()

        self.build_menu()

    def build_menu(self):
        tk.Label(self.root, text="Number of Players (2–15)").pack()
        self.player_count = tk.Spinbox(self.root, from_=2, to=15, width=5)
        self.player_count.pack()

        tk.Label(self.root, text="Imposters").pack()
        self.imposter_mode = tk.IntVar(value=1)
        tk.Radiobutton(self.root, text="1 Imposter", variable=self.imposter_mode, value=1).pack()
        tk.Radiobutton(self.root, text="2 Imposters", variable=self.imposter_mode, value=2).pack()

        tk.Button(self.root, text="Start Game", command=self.start_game).pack(pady=10)

        self.game_frame = tk.Frame(self.root)
        self.game_frame.pack()

        self.reveal_btn = tk.Button(
            self.root, text="Reveal Imposters", command=self.reveal_imposters, state="disabled"
        )
        self.reveal_btn.pack(pady=10)

    def start_game(self):
        for widget in self.game_frame.winfo_children():
            widget.destroy()

        self.buttons.clear()
        self.revealed.clear()

        n = int(self.player_count.get())
        imposters = self.imposter_mode.get()

        word = random.choice(WORDS)
        imposter_word = random.choice([w for w in WORDS if w != word])

        roles = ["Innocent"] * n
        for i in random.sample(range(n), imposters):
            roles[i] = "Imposter"

        self.players = []
        for i in range(n):
            if roles[i] == "Imposter":
                self.players.append((roles[i], imposter_word))
            else:
                self.players.append((roles[i], word))

        for i in range(n):
            btn = tk.Button(
                self.game_frame,
                text=f"Player {i+1}",
                width=15,
                height=3,
                command=lambda i=i: self.open_box(i)
            )
            btn.grid(row=i//5, column=i%5, padx=5, pady=5)
            self.buttons.append(btn)

        self.reveal_btn.config(state="disabled")

    def open_box(self, i):
        if i in self.revealed:
            return

        role, word = self.players[i]
        self.buttons[i].config(
            text=f"{role}\nWord: {word}",
            state="disabled"
        )
        self.revealed.add(i)

        if len(self.revealed) == len(self.players):
            self.reveal_btn.config(state="normal")

    def reveal_imposters(self):
        for i, (role, _) in enumerate(self.players):
            if role == "Imposter":
                self.buttons[i].config(bg="red")

root = tk.Tk()
app = ImposterGame(root)
root.mainloop()
