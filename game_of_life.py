import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROWS, COLS = 20, 20
STEPS = 10


def step(grid):
    new_grid = np.zeros((ROWS, COLS), dtype=int)
    for r in range(ROWS):
        for c in range(COLS):
            neighbors = int(
                grid[(r-1) % ROWS][(c-1) % COLS] + grid[(r-1) % ROWS][c] + grid[(r-1) % ROWS][(c+1) % COLS] +
                grid[r][(c-1) % COLS]                                     + grid[r][(c+1) % COLS] +
                grid[(r+1) % ROWS][(c-1) % COLS] + grid[(r+1) % ROWS][c] + grid[(r+1) % ROWS][(c+1) % COLS]
            )
            if grid[r][c] == 1:
                new_grid[r][c] = 1 if neighbors in (2, 3) else 0
            else:
                new_grid[r][c] = 1 if neighbors == 3 else 0
    return new_grid


def run(initial_grid, name):
    grid = initial_grid.copy()
    counts = []
    print(f"\n=== {name} ===")
    for s in range(STEPS):
        alive = int(grid.sum())
        counts.append(alive)
        print(f"  Шаг {s+1:2d}: живых клеток = {alive}")
        grid = step(grid)
    return counts


# --- Конфигурация 1: Глайдер ---
glider = np.zeros((ROWS, COLS), dtype=int)
glider[1][2] = 1
glider[2][3] = 1
glider[3][1] = glider[3][2] = glider[3][3] = 1

# --- Конфигурация 2: Блинкер (пульсар 1×3) ---
blinker = np.zeros((ROWS, COLS), dtype=int)
blinker[10][9] = blinker[10][10] = blinker[10][11] = 1

# --- Конфигурация 3: Случайная ---
np.random.seed(42)
random_grid = (np.random.rand(ROWS, COLS) < 0.3).astype(int)

# --- Запуск ---
counts_glider  = run(glider,       "Глайдер")
counts_blinker = run(blinker,      "Блинкер")
counts_random  = run(random_grid,  "Случайная конфигурация")

# --- График ---
fig, ax = plt.subplots(figsize=(10, 5))
steps_x = list(range(1, STEPS + 1))
ax.plot(steps_x, counts_glider,  marker='o', label='Глайдер')
ax.plot(steps_x, counts_blinker, marker='s', label='Блинкер')
ax.plot(steps_x, counts_random,  marker='^', label='Случайная')
ax.set_xlabel('Шаг эволюции')
ax.set_ylabel('Число живых клеток')
ax.set_title("Динамика живых клеток — Игра «Жизнь» Конвея")
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.savefig('chart.png', dpi=150)
print("\nГрафик сохранён в chart.png")
