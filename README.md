# 🏓 Ping Pong Game (Pygame)

A classic 2D Ping Pong game built with Python and the **Pygame** library. It features a modern fullscreen experience and dynamic asset scaling tailored to any display resolution.

## 🚀 Features
- **Dual Game Modes:** Play solo against a custom AI bot or challenge a friend in a local 2-player match on a single keyboard.
- **Adaptive Interface:** Paddle sizes, ball dimensions, speeds, and fonts dynamically scale according to your monitor's actual resolution (supports Full HD, 4K, etc.).
- **Dynamic Mask Coloration:** The right paddle is programmatically tinted blue using pixel-perfect silhouette mapping, avoiding the need for duplicate asset files.
- **Responsive Menu:** Seamless transition between the game modes and the main screen.

## 🎮 Controls
- **`1` / `2` keys in the Menu** — Select the game mode (vs Bot / 2 Players).
- **Player 1 (Left, Red):** `W` (Move Up) / `S` (Move Down).
- **Player 2 (Right, Blue):** `Arrow Up` / `Arrow Down`.
- **`ESC` key** — Return to the main menu from a match, or exit the game entirely from the menu.

## 🛠️ Prerequisites & Installation

To run this game from the source code, you need Python 3.x and the Pygame library installed.

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd ping-pong
   ```

2. **Install dependencies:**
   ```bash
   pip install pygame
   ```

## 🚀 How to Play

Run the main script using Python:
```bash
python main.py
```

## 📦 Compilation (Optional)

If you want to compile the game into a standalone executable file (`.exe`), you can use **PyInstaller**:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Build the executable:
   ```bash
   pyinstaller --onefile --noconsole main.py
   ```

3. **Important:** After the build is complete, go to the `dist` folder and move the `main.exe` file back to the root directory (where the `assets` folder is located), or copy the `assets` folder into the `dist` directory. The executable requires the assets folder in the same directory to load the textures correctly.
