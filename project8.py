from tkinter import *
import random

window = Tk()
window.title("Space Invaders")
window.geometry("600x500")
window.resizable(False, False)

canvas = Canvas(window, width=600, height=500, bg="black")
canvas.pack()

score = 0
lives = 3
level = 1
game_over = False

# Player
player = canvas.create_oval(
    275, 430, 325, 470,
    fill="lime"
)

bullets = []
enemies = []

# Score and lives
score_label = canvas.create_text(
    70, 20, text="Score: 0",
    fill="white", font=("Arial", 14)
)

lives_label = canvas.create_text(
    520, 20, text="Lives: 3",
    fill="white", font=("Arial", 14)
)

level_label = canvas.create_text(
    300, 20, text="Level: 1",
    fill="white", font=("Arial", 14)
)

# Create enemies
def create_enemies():
    for i in range(5 + level):
        x = random.randint(20, 550)
        y = random.randint(60, 150)

        enemy = canvas.create_oval(
            x, y, x + 25, y + 25,
            fill="red"
        )

        enemies.append(enemy)

# Move player left
def move_left(event):
    if not game_over:
        canvas.move(player, -20, 0)

        x1, y1, x2, y2 = canvas.coords(player)

        if x1 < 0:
            canvas.move(player, round(-x1), 0)

# Move player right
def move_right(event):
    if not game_over:
        canvas.move(player, 20, 0)

        x1, y1, x2, y2 = canvas.coords(player)

        if x2 > 600:
            canvas.move(player, round(600 - x2), 0)

# Shoot bullets
def shoot(event):
    if not game_over:
        x1, y1, x2, y2 = canvas.coords(player)

        bullet = canvas.create_rectangle(
            round((x1 + x2) / 2) - 3,
            y1 - 10,
            round((x1 + x2) / 2) + 3,
            y1,
            fill="yellow"
        )

        bullets.append(bullet)

# Update bullets
def update_bullets():
    global score, level

    for bullet in bullets[:]:
        canvas.move(bullet, 0, -10)

        bx1, by1, bx2, by2 = canvas.coords(bullet)

        if by2 < 0:
            canvas.delete(bullet)
            bullets.remove(bullet)
            continue

        for enemy in enemies[:]:
            ex1, ey1, ex2, ey2 = canvas.coords(enemy)

            if bx2 >= ex1 and bx1 <= ex2 and by2 >= ey1 and by1 <= ey2:
                canvas.delete(enemy)
                canvas.delete(bullet)

                enemies.remove(enemy)
                bullets.remove(bullet)

                score += 1

                canvas.itemconfig(
                    score_label, text="Score: " + str(score)
                )

                if score % 5 == 0:
                    level += 1
                    canvas.itemconfig(
                        level_label, text="Level: " + str(level)
                    )

                break

# Update enemies
def update_enemies():
    global lives

    for enemy in enemies[:]:
        canvas.move(enemy, 0, 1 + level)

        x1, y1, x2, y2 = canvas.coords(enemy)

        if y2 >= 430:
            canvas.delete(enemy)
            enemies.remove(enemy)

            lives -= 1

            canvas.itemconfig(
                lives_label, text="Lives: " + str(lives)
            )

            if lives <= 0:
                end_game()
                return

    if len(enemies) == 0:
        create_enemies()

# Game over
def end_game():
    global game_over
    game_over = True

    canvas.create_text(
        300, 230,
        text="GAME OVER",
        fill="red",
        font=("Arial", 35, "bold")
    )

    canvas.create_text(
        300, 280,
        text="Final Score: " + str(score),
        fill="white",
        font=("Arial", 18)
    )

# Game loop
def game_loop():
    if not game_over:
        update_bullets()
        update_enemies()

        if not game_over:
            window.after(30, game_loop)

# Controls
window.bind("<Left>", move_left)
window.bind("<Right>", move_right)
window.bind("a", move_left)
window.bind("d", move_right)
window.bind("<space>", shoot)

# Start game
create_enemies()
game_loop()

window.mainloop()