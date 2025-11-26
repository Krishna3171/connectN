import tkinter as tk
from tkinter import simpledialog
from engine.connectN_engine import ConnectNEngine

CELL = 80
ROWS, COLS = 6, 7


class ConnectNGUI:
    def __init__(self):
        root = tk.Tk()
        root.withdraw()

        self.N = simpledialog.askinteger(
            "Choose N", "Enter N (4 or 5):", minvalue=4, maxvalue=5
        )

        self.depth = simpledialog.askinteger(
            "Choose AI depth", "Enter AI depth (6–10 recommended):",
            minvalue=1, maxvalue=20
        )

        self.human_player = simpledialog.askinteger(
            "Choose Side",
            "Play as:\n1 = Player 1 (Red)\n2 = Player 2 (Yellow)",
            minvalue=1, maxvalue=2
        )

        root.deiconify()

        self.engine = ConnectNEngine(self.N)
        self.root = root
        self.root.title(f"Connect-{self.N}")

        self.canvas = tk.Canvas(self.root, width=COLS*CELL, height=ROWS*CELL, bg="blue")
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.human_move)

        self.draw()

        # if human selected player 2, AI moves first
        if self.human_player == 2:
            self.root.after(300, self.ai_move)

        self.root.mainloop()

    def draw(self):
        self.canvas.delete("all")
        p1 = self.engine.board.p1
        p2 = self.engine.board.p2

        for c in range(COLS):
            for r in range(ROWS):
                x1 = c * CELL
                y1 = (ROWS-1-r) * CELL
                x2 = x1 + CELL
                y2 = y1 + CELL

                bit = r + c*7

                if (p1 >> bit) & 1:
                    color = "red"
                elif (p2 >> bit) & 1:
                    color = "yellow"
                else:
                    color = "white"

                self.canvas.create_oval(x1+5, y1+5, x2-5, y2-5, fill=color)

    def human_move(self, event):
        if self.engine.current_player() != self.human_player:
            return

        col = event.x // CELL
        if col not in self.engine.legal_moves():
            return

        self.engine.make_move(col)
        self.draw()
        self.root.after(200, self.ai_move)

    def ai_move(self):
        if self.engine.current_player() == self.human_player:
            return

        self.engine.ai_move(self.depth)
        self.draw()
