import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    COLOR_BG = "#E8ECF1"
    COLOR_PANEL = "#FFFFFF"
    COLOR_TEXT = "#1A1D23"
    COLOR_MUTED = "#6B7280"
    COLOR_X = "#2563EB"
    COLOR_O = "#DC2626"
    COLOR_CELL = "#FFFFFF"
    COLOR_CELL_BORDER = "#C5CCD6"
    COLOR_HOVER = "#F3F6FA"
    FONT_UI = ("Segoe UI", 13)
    FONT_SCORE = ("Segoe UI Semibold", 18)
    FONT_LABEL = ("Segoe UI", 11)
    FONT_CELL = ("Segoe UI Semibold", 48)

    def __init__(self, root):
        self.root = root
        self.root.title("틱택토 - 사람 vs 무적 AI")
        self.root.configure(bg=self.COLOR_BG)
        self.root.resizable(False, False)

        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.player = 'X'  # 사람은 X, 컴퓨터는 O
        self.scores = {'X': 0, 'O': 0, 'draw': 0}

        self.create_scoreboard()
        self.create_board()

    def create_scoreboard(self):
        frame = tk.Frame(self.root, bg=self.COLOR_PANEL, padx=20, pady=16)
        frame.grid(row=0, column=0, sticky="ew", padx=16, pady=(16, 8))

        title = tk.Label(
            frame, text="사람  VS  컴퓨터",
            font=self.FONT_SCORE, fg=self.COLOR_TEXT, bg=self.COLOR_PANEL,
        )
        title.pack()

        score_row = tk.Frame(frame, bg=self.COLOR_PANEL)
        score_row.pack(pady=(10, 0))

        # 사람 (X)
        human_box = tk.Frame(score_row, bg=self.COLOR_PANEL)
        human_box.pack(side="left", padx=18)
        tk.Label(
            human_box, text="사람 (X)", font=self.FONT_LABEL,
            fg=self.COLOR_X, bg=self.COLOR_PANEL,
        ).pack()
        self.human_score_label = tk.Label(
            human_box, text="0", font=("Segoe UI Semibold", 28),
            fg=self.COLOR_X, bg=self.COLOR_PANEL,
        )
        self.human_score_label.pack()

        # 무승부
        draw_box = tk.Frame(score_row, bg=self.COLOR_PANEL)
        draw_box.pack(side="left", padx=18)
        tk.Label(
            draw_box, text="무승부", font=self.FONT_LABEL,
            fg=self.COLOR_MUTED, bg=self.COLOR_PANEL,
        ).pack()
        self.draw_score_label = tk.Label(
            draw_box, text="0", font=("Segoe UI Semibold", 28),
            fg=self.COLOR_MUTED, bg=self.COLOR_PANEL,
        )
        self.draw_score_label.pack()

        # 컴퓨터 (O)
        cpu_box = tk.Frame(score_row, bg=self.COLOR_PANEL)
        cpu_box.pack(side="left", padx=18)
        tk.Label(
            cpu_box, text="컴퓨터 (O)", font=self.FONT_LABEL,
            fg=self.COLOR_O, bg=self.COLOR_PANEL,
        ).pack()
        self.cpu_score_label = tk.Label(
            cpu_box, text="0", font=("Segoe UI Semibold", 28),
            fg=self.COLOR_O, bg=self.COLOR_PANEL,
        )
        self.cpu_score_label.pack()

    def create_board(self):
        board_frame = tk.Frame(self.root, bg=self.COLOR_BG)
        board_frame.grid(row=1, column=0, padx=16, pady=(8, 16))

        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    board_frame, text='',
                    width=4, height=1,
                    font=self.FONT_CELL,
                    bg=self.COLOR_CELL,
                    fg=self.COLOR_TEXT,
                    activebackground=self.COLOR_HOVER,
                    relief="flat",
                    bd=0,
                    highlightthickness=1,
                    highlightbackground=self.COLOR_CELL_BORDER,
                    highlightcolor=self.COLOR_CELL_BORDER,
                    cursor="hand2",
                    command=lambda row=r, col=c: self.on_click(row, col),
                )
                btn.grid(row=r, column=c, padx=4, pady=4, ipadx=18, ipady=18)
                btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=self.COLOR_HOVER))
                btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=self.COLOR_CELL))
                self.buttons[r][c] = btn

    def mark_cell(self, row, col, mark):
        self.board[row][col] = mark
        color = self.COLOR_X if mark == 'X' else self.COLOR_O
        self.buttons[row][col].configure(text=mark, fg=color)

    def update_scoreboard(self):
        self.human_score_label.configure(text=str(self.scores['X']))
        self.cpu_score_label.configure(text=str(self.scores['O']))
        self.draw_score_label.configure(text=str(self.scores['draw']))

    def end_round(self, result):
        if result == 'X':
            self.scores['X'] += 1
            message = "사람(X)이 이겼습니다!"
        elif result == 'O':
            self.scores['O'] += 1
            message = "컴퓨터(O)가 이겼습니다!"
        else:
            self.scores['draw'] += 1
            message = "비겼습니다!"
        self.update_scoreboard()
        messagebox.showinfo("게임 종료", message)
        self.reset_game()

    def on_click(self, row, col):
        if self.board[row][col] or self.check_winner() or self.is_full():
            return
        self.mark_cell(row, col, self.player)
        if self.check_winner():
            self.end_round('X')
            return
        if self.is_full():
            self.end_round('draw')
            return
        self.root.after(300, self.computer_move)

    def computer_move(self):
        if self.check_winner() or self.is_full():
            return
        move = self.find_best_move()
        if move:
            r, c = move
            self.mark_cell(r, c, 'O')
        if self.check_winner():
            self.end_round('O')
            return
        if self.is_full():
            self.end_round('draw')
            return

    def get_winner(self):
        b = self.board
        lines = (
            [b[0][0], b[0][1], b[0][2]],
            [b[1][0], b[1][1], b[1][2]],
            [b[2][0], b[2][1], b[2][2]],
            [b[0][0], b[1][0], b[2][0]],
            [b[0][1], b[1][1], b[2][1]],
            [b[0][2], b[1][2], b[2][2]],
            [b[0][0], b[1][1], b[2][2]],
            [b[0][2], b[1][1], b[2][0]],
        )
        for line in lines:
            if line[0] and line[0] == line[1] == line[2]:
                return line[0]
        return None

    def check_winner(self):
        return self.get_winner() is not None

    def is_full(self):
        return all(self.board[r][c] for r in range(3) for c in range(3))

    def reset_game(self):
        self.board = [['' for _ in range(3)] for _ in range(3)]
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].configure(text='', fg=self.COLOR_TEXT)

    def evaluate(self, depth):
        winner = self.get_winner()
        if winner == 'O':
            return 10 - depth
        if winner == 'X':
            return depth - 10
        return 0

    def minimax(self, depth, is_maximizing):
        score = self.evaluate(depth)
        if score != 0 or self.is_full():
            return score

        if is_maximizing:
            best = -float('inf')
            for r in range(3):
                for c in range(3):
                    if not self.board[r][c]:
                        self.board[r][c] = 'O'
                        best = max(best, self.minimax(depth + 1, False))
                        self.board[r][c] = ''
            return best

        best = float('inf')
        for r in range(3):
            for c in range(3):
                if not self.board[r][c]:
                    self.board[r][c] = 'X'
                    best = min(best, self.minimax(depth + 1, True))
                    self.board[r][c] = ''
        return best

    def find_best_move(self):
        best_score = -float('inf')
        best_move = None
        for r in range(3):
            for c in range(3):
                if not self.board[r][c]:
                    self.board[r][c] = 'O'
                    score = self.minimax(0, False)
                    self.board[r][c] = ''
                    if score > best_score:
                        best_score = score
                        best_move = (r, c)
        return best_move

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
