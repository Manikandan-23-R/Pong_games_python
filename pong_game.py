import tkinter as tk

# --- CONSTANTS ---
WIDTH, HEIGHT = 700, 400
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 80
BALL_SIZE = 15
PADDLE_SPEED = 20
INITIAL_BALL_SPEED = 4

class PongGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Pong")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        # Scores
        self.score_left = 0
        self.score_right = 0
        self.score_display = self.canvas.create_text(WIDTH//2, 30, text="0   0", font=("Consolas", 30), fill="white")

        # Game Elements
        self.paddle_left = self.canvas.create_rectangle(10, HEIGHT//2 - PADDLE_HEIGHT//2, 10 + PADDLE_WIDTH, HEIGHT//2 + PADDLE_HEIGHT//2, fill="white")
        self.paddle_right = self.canvas.create_rectangle(WIDTH - 10 - PADDLE_WIDTH, HEIGHT//2 - PADDLE_HEIGHT//2, WIDTH - 10, HEIGHT//2 + PADDLE_HEIGHT//2, fill="white")
        self.ball = self.canvas.create_oval(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, WIDTH//2 + BALL_SIZE//2, HEIGHT//2 + BALL_SIZE//2, fill="white")

        # Ball Velocity
        self.ball_dx = INITIAL_BALL_SPEED
        self.ball_dy = INITIAL_BALL_SPEED

        # Key Bindings
        self.root.bind("<w>", lambda e: self.move_paddle(self.paddle_left, -PADDLE_SPEED))
        self.root.bind("<s>", lambda e: self.move_paddle(self.paddle_left, PADDLE_SPEED))
        self.root.bind("<Up>", lambda e: self.move_paddle(self.paddle_right, -PADDLE_SPEED))
        self.root.bind("<Down>", lambda e: self.move_paddle(self.paddle_right, PADDLE_SPEED))

        self.play_game()

    def move_paddle(self, paddle, dy):
        pos = self.canvas.coords(paddle)
        if (pos[1] + dy >= 0) and (pos[3] + dy <= HEIGHT):
            self.canvas.move(paddle, 0, dy)

    def reset_ball(self):
        self.canvas.coords(self.ball, WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, WIDTH//2 + BALL_SIZE//2, HEIGHT//2 + BALL_SIZE//2)
        self.ball_dx = -self.ball_dx  # Serve to the winner

    def play_game(self):
        self.canvas.move(self.ball, self.ball_dx, self.ball_dy)
        ball_pos = self.canvas.coords(self.ball)
        p1_pos = self.canvas.coords(self.paddle_left)
        p2_pos = self.canvas.coords(self.paddle_right)

        # Wall bounces (Top / Bottom)
        if ball_pos[1] <= 0 or ball_pos[3] >= HEIGHT:
            self.ball_dy = -self.ball_dy

        # Paddle Collisions
        if (ball_pos[0] <= p1_pos[2] and p1_pos[1] <= ball_pos[3] and p1_pos[3] >= ball_pos[1] and self.ball_dx < 0) or \
           (ball_pos[2] >= p2_pos[0] and p2_pos[1] <= ball_pos[3] and p2_pos[3] >= ball_pos[1] and self.ball_dx > 0):
            self.ball_dx = -self.ball_dx * 1.05  # Get slightly faster

        # Scoring
        if ball_pos[0] <= 0:
            self.score_right += 1
            self.canvas.itemconfig(self.score_display, text=f"{self.score_left}   {self.score_right}")
            self.reset_ball()
        elif ball_pos[2] >= WIDTH:
            self.score_left += 1
            self.canvas.itemconfig(self.score_display, text=f"{self.score_left}   {self.score_right}")
            self.reset_ball()

        self.root.after(16, self.play_game)  # ~60 FPS

if __name__ == "__main__":
    root = tk.Tk()
    PongGame(root)
    root.mainloop()