# InternCircle Project 02 - Number Guessing Game & Word Counter

## Requirements
- Python 3.10 or newer
- VS Code, IDLE, or another Python editor
- No third-party packages are required

## Files
- `main.py` - Complete menu-driven Python program
- `sample.txt` - Example text file for the word counter

## Run in VS Code
1. Extract the ZIP file.
2. Open the extracted `InternCircle_Project_02` folder in VS Code.
3. Open `main.py`.
4. Open Terminal > New Terminal.
5. Run:

   ```bash
   python main.py
   ```

   If that command does not work on Windows, try:

   ```bash
   py main.py
   ```

   On macOS/Linux, you may need:

   ```bash
   python3 main.py
   ```

6. Choose 1, 2, or 3 from the menu.

## Word counter
Choose option 2 and press Enter to analyze the included `sample.txt`.
To analyze another file, put it in the project folder and enter its filename, for example `mytext.txt`.

## Scoring rule
The player starts with 100 points. Each incorrect valid guess reduces the score by 10 points. The player has up to 10 valid attempts. Invalid input does not consume an attempt. The best score is kept for the current run of the program.

## Notes
The word counter converts text to lowercase and removes punctuation before counting. Common words such as "the" and "and" may appear near the top because they occur frequently.
