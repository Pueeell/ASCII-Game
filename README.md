# ASCII Art & Compatibility Engine

An interactive, terminal-based compatibility calculator and retro gaming suite built with pure Python. Features real-time ASCII animations, dynamic mod loading, and an embedded developer studio.

---

## 📁 Project Structure

```text
.
├── main.py                 # Main entry point & menu router
├── zemath.py               # Core compatibility math engine
├── requirements.txt        # Dependency manifest
├── README.md               # Documentation
│
├── core/                   # Core UI & Engine
│   ├── __init__.py
│   ├── screen.py           # Terminal colors, menus, raw input
│   ├── effects.py          # ASCII spinners & pulse animations
│   ├── history.py          # Data management (CRUD operations)
│   └── mods_loader.py      # Dynamic module discovery
│
├── data/                   # Persistent Storage
│   └── compatibility_history.json
│
├── zeroes/                 # Dynamic Mods (Auto-loaded)
│   ├── __init__.py
│   ├── booster.py          # Boosts latest score by +15%
│   ├── analyzer.py         # Deep character breakdown
│   └── visualizer.py       # ASCII bar chart distribution
│
└── more/                   # Additional Games
    ├── synergy/            # Synergy calculator variant
    ├── mario/              # Real-time ASCII platformer
    └── evolution/          # Molecular RNA evolution simulator
```

#🚀 Features
Compatibility Calculator: Input names to calculate match scores using unique character digit-sum algorithms.
Data Management: View, edit scores, delete individual records, or batch-delete multiple records with interactive checkboxes.
Dynamic Mods (zeroes/): Drop any Python script into zeroes/ with a NAME and run() function, and it automatically appears in the Mods menu.
More Games (more/):
Mario: Real-time platformer with gravity, jumping, Goombas, coins, and a flagpole.
Evolution: Molecular RNA evolution game based on the RNA World hypothesis. Adapt to environmental shifts and avoid free radicals.
Dev Studio: Built-in terminal IDE to create, append, or overwrite mods and games directly without leaving the app.

#🎮 Controls
Menus: UP / DOWN arrows to navigate, ENTER to select.
Yes/No Prompts: Press y or n directly.
Real-time Games: ARROWS to move/jump, Q to quit, M to mutate (in Evolution).

#⚙️ Installation & Running
Requires Python 3.6+ on macOS / Linux (relies on Unix termios/tty for raw keyboard input).
# Clone repository
```bash
git clone <your-repo-url>
cd "ASCII Art"
```

# Run the application
```bash
python3 main.py
```
