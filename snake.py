#!/usr/bin/env python3
import curses
import random
import time

WIDTH = 40
HEIGHT = 20

def draw_border(win):
    win.border('|', '|', '-', '-', '+', '+', '+', '+')

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(0)

    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)   # snake
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)     # food
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # score
    curses.init_pair(4, curses.COLOR_CYAN, curses.COLOR_BLACK)    # border

    sh, sw = stdscr.getmaxyx()
    win = curses.newwin(HEIGHT + 2, WIDTH + 2, (sh - HEIGHT - 2) // 2, (sw - WIDTH - 2) // 2)
    win.keypad(True)
    win.nodelay(True)

    snake = [(HEIGHT // 2, WIDTH // 2), (HEIGHT // 2, WIDTH // 2 - 1), (HEIGHT // 2, WIDTH // 2 - 2)]
    direction = (0, 1)
    food = (random.randint(1, HEIGHT), random.randint(1, WIDTH))
    score = 0
    speed = 0.15

    while True:
        win.erase()
        win.attron(curses.color_pair(4))
        draw_border(win)
        win.attroff(curses.color_pair(4))

        # Score
        win.attron(curses.color_pair(3))
        win.addstr(0, 2, f" Score: {score} ")
        win.attroff(curses.color_pair(3))

        # Food
        win.attron(curses.color_pair(2) | curses.A_BOLD)
        win.addch(food[0], food[1], '@')
        win.attroff(curses.color_pair(2) | curses.A_BOLD)

        # Snake
        for i, (r, c) in enumerate(snake):
            win.attron(curses.color_pair(1))
            win.addch(r, c, 'O' if i == 0 else 'o')
            win.attroff(curses.color_pair(1))

        win.refresh()

        # Input (check multiple times during sleep for responsiveness)
        start = time.time()
        key = -1
        while time.time() - start < speed:
            k = win.getch()
            if k != -1:
                key = k
            time.sleep(0.02)

        if key in (curses.KEY_UP, ord('w'), ord('z')) and direction != (1, 0):
            direction = (-1, 0)
        elif key in (curses.KEY_DOWN, ord('s')) and direction != (-1, 0):
            direction = (1, 0)
        elif key in (curses.KEY_LEFT, ord('a'), ord('q')) and direction != (0, 1):
            direction = (0, -1)
        elif key in (curses.KEY_RIGHT, ord('d')) and direction != (0, -1):
            direction = (0, 1)
        elif key == ord('p'):
            win.addstr(HEIGHT // 2, WIDTH // 2 - 4, " PAUSE ")
            win.refresh()
            while win.getch() != ord('p'):
                time.sleep(0.1)

        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

        # Wall collision
        if not (1 <= head[0] <= HEIGHT and 1 <= head[1] <= WIDTH):
            break

        # Self collision
        if head in snake:
            break

        snake.insert(0, head)

        if head == food:
            score += 10
            food = (random.randint(1, HEIGHT), random.randint(1, WIDTH))
            while food in snake:
                food = (random.randint(1, HEIGHT), random.randint(1, WIDTH))
            speed = max(0.05, speed - 0.005)
        else:
            snake.pop()

    # Game over screen
    win.erase()
    win.attron(curses.color_pair(4))
    draw_border(win)
    win.attroff(curses.color_pair(4))

    msg1 = "GAME OVER"
    msg2 = f"Score final : {score}"
    msg3 = "Appuyez sur une touche pour quitter"
    win.attron(curses.A_BOLD | curses.color_pair(2))
    win.addstr(HEIGHT // 2 - 1, (WIDTH - len(msg1)) // 2 + 1, msg1)
    win.attroff(curses.A_BOLD | curses.color_pair(2))
    win.attron(curses.color_pair(3))
    win.addstr(HEIGHT // 2 + 1, (WIDTH - len(msg2)) // 2 + 1, msg2)
    win.attroff(curses.color_pair(3))
    win.addstr(HEIGHT // 2 + 3, (WIDTH - len(msg3)) // 2 + 1, msg3)
    win.nodelay(False)
    win.refresh()
    win.getch()

if __name__ == "__main__":
    curses.wrapper(main)

