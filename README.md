# AI Lab

## What it does

AI Lab shows how classic search algorithms solve puzzles. The [notebook](AI_Mini_Projects.ipynb) contains a word ladder, A* pathfinding, tic-tac-toe, and Sudoku.

The word ladder is also available from the command line. It finds the fewest letter changes needed to turn one word into another. Each step changes exactly one letter. Instead of comparing every pair of words, it groups words by a shared pattern such as `h*t` and uses breadth-first search to find the shortest route.

## How to use it

1. Open a terminal in this repository. You only need Python 3 for the word ladder.
2. Run the built-in demo:

   ```text
   python word_ladder.py
   hit -> lit -> lot -> log -> cog
   Changes: 4
   ```

3. To use your own words, save a UTF-8 text file with one word per line. For example, with `cot`, `dot`, and `dog` on separate lines, run `python word_ladder.py cat dog --words words.txt`. The starting word can be absent from the file; the target and every step after the start must be in it. Use letters a–z only.
4. Run the tests with `python -m unittest -v`.

On Windows, use `py` instead of `python` if needed. To explore the other examples, open the notebook in Jupyter.
