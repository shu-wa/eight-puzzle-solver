import pyxel
import random
from collections import deque

GRIDSIZE = 3

WINDOW_SIZE = 100
TILESIZE = WINDOW_SIZE // GRIDSIZE
PANELNUMBER = GRIDSIZE * GRIDSIZE - 1

goalstate = list(range(1, GRIDSIZE * GRIDSIZE)) + [0]


def mdist(p1, p2):
    x1, y1 = p1 % GRIDSIZE, p1 // GRIDSIZE
    x2, y2 = p2 % GRIDSIZE, p2 // GRIDSIZE
    return abs(x1 - x2) + abs(y1 - y2)


def nextmoves(stat):
    zeropos = stat.index(0)

    nextstatL = []

    for panel in range(GRIDSIZE * GRIDSIZE):

        if mdist(panel, zeropos) == 1:

            newstat = stat.copy()

            newstat[zeropos] = stat[panel]
            newstat[panel] = 0

            nextstatL.append(newstat)

    return nextstatL


def solver(board):
    if sorted(board) != list(range(GRIDSIZE * GRIDSIZE)) or not solvable(board):
        return None

    print("Auto-solving...")

    q = deque()

    q.append([board])

    visited = {tuple(board)}

    count = 0

    while q:

        path = q.popleft()

        stat = path[-1]

        count += 1

        if stat == goalstate:

            print(
                f"解けました "
                f"(探索状態数:{count}) "
                f"{len(path)-1}手"
            )

            return path[1:]

        for newstat in nextmoves(stat):

            t = tuple(newstat)

            if t not in visited:

                visited.add(t)

                q.append(path + [newstat])

    print("解けません")
    return None


def invnum(board):

    inv = 0

    for i in range(len(board)):

        if board[i] == 0:
            continue

        for j in range(i):

            if board[j] != 0 and board[j] > board[i]:
                inv += 1

    return inv


def solvable(board):

    inv = invnum(board)

    if GRIDSIZE % 2 == 1:
        return inv % 2 == 0

    blank_row = GRIDSIZE - (board.index(0) // GRIDSIZE)

    return (inv + blank_row) % 2 == 1


class App:

    def __init__(self):

        pyxel.init(
            WINDOW_SIZE,
            WINDOW_SIZE + 10,
            title="N Puzzle"
        )

        pyxel.mouse(True)

        self.goal = goalstate

        self.solution = None
        self.anim_index = 0

        self.new_game()

        pyxel.run(self.update, self.draw)

    def new_game(self):

        while True:

            self.bord = self.goal[:]

            random.shuffle(self.bord)

            if (
                solvable(self.bord)
                and self.bord != self.goal
            ):
                break

        self.steps = 0
        self.solution = None
        self.anim_index = 0

        print(self.bord)

    def movetile(self, tx, ty, pos):

        qtile = self.bord.index(0)

        qx = qtile % GRIDSIZE
        qy = qtile // GRIDSIZE

        dist = abs(tx - qx) + abs(ty - qy)

        if dist == 1:

            self.bord[qtile] = self.bord[pos]
            self.bord[pos] = 0

            self.steps += 1

    def update(self):

        if pyxel.btnp(pyxel.KEY_R):
            self.new_game()

        if pyxel.btnp(pyxel.KEY_S):

            self.solution = solver(self.bord)

            self.anim_index = 0

        if self.solution:

            if pyxel.frame_count % 15 == 0:

                if self.anim_index < len(self.solution):

                    self.bord = self.solution[
                        self.anim_index
                    ]

                    self.anim_index += 1
                    self.steps += 1

                else:

                    self.solution = None

            return

        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):

            mx = pyxel.mouse_x
            my = pyxel.mouse_y

            tx = mx // TILESIZE
            ty = my // TILESIZE

            if (
                0 <= tx < GRIDSIZE
                and
                0 <= ty < GRIDSIZE
            ):

                pos = ty * GRIDSIZE + tx

                self.movetile(tx, ty, pos)

    def draw(self):

        pyxel.cls(0)

        for i, n in enumerate(self.bord):

            if n == 0:
                continue

            x = (i % GRIDSIZE) * TILESIZE
            y = (i // GRIDSIZE) * TILESIZE

            pyxel.rect(
                x,
                y,
                TILESIZE - 1,
                TILESIZE - 1,
                9
            )

            pyxel.rectb(
                x,
                y,
                TILESIZE - 1,
                TILESIZE - 1,
                7
            )

            pyxel.text(
                x + TILESIZE // 2 - 4,
                y + TILESIZE // 2 - 3,
                str(n),
                1
            )

        pyxel.text(
            2,
            WINDOW_SIZE + 2,
            f"Steps:{self.steps}",
            11
        )

        if self.bord == self.goal:

            pyxel.text(
                55,
                WINDOW_SIZE + 2,
                "SUCCESS!",
                10
            )


if __name__ == "__main__":
    App()
