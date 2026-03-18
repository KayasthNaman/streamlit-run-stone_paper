# Stone Paper Scissors (Tkinter)

Simple Python desktop game built with Tkinter. Player faces a computer in a best-of-5 match where first to 5 wins.

## File

- `stone_paper.py`: main game script

## Controls

- Stone: rock
- Paper: paper
- Scissors: scissors

Select one button each round.

## Rules

- 1 (Stone) beats 3 (Scissors)
- 2 (Paper) beats 1 (Stone)
- 3 (Scissors) beats 2 (Paper)
- Tie when same choice
- First to 5 points wins, after which buttons are disabled.

## Requirements

- Python 3.8+
- Standard library only (`random`, `tkinter`)

## Run

1. Open terminal/PowerShell
2. Navigate to project folder:

```bash
cd "f:\OneDrive\Desktop\streamlit run stone_paper"
```

3. Run:

```bash
python stone_paper.py
```

4. A window will open and the game begins.

## Notes

- `tkinter` is included with most Python installs; on some platforms it may require additional packages (`python3-tk` / `tkinter`).
- Close the window to exit.
