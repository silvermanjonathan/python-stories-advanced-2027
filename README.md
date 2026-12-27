# python-stories-advanced-2027

Three paths of Python stories for students who know loops, lists, functions and dictionaries: Objects, Motion and Puzzles. Each story builds one program a step at a
time. Every step fixes a problem and leads to the next one. Mini lessons follow seven of the twelve stories.

## The website

https://silvermanjonathan.github.io/python-stories-advanced-2027/advanced_stories_hub.html

There is no `index.html`, so the bare site address shows nothing. Use the link above.
Do Objects before Motion. Puzzles can go at any time.

## What is here

| Place | What it holds |
|---|---|
| `advanced_stories_hub.html` | Course home. |
| `objects_*.html`, `motion_*.html`, `puzzles_*.html` | One page for each story: what to teach first, the story, the new ideas, the program, and changes to try. |
| `stories/` | The stories that stop at each question and wait for an answer. The mini lessons open from their own link on the story's page. They have no sound. |
| `videos/` | The same stories as videos, with a voice that reads the words. The mini lessons are not in them. |
| `programs/` | Each finished program, the program after each step, and a starter file with blanks to fill in during the video. |
| `build/` | What writes the pages. |

## Changing the pages

The words are in `build/advanced.py` (Pet's and Pinball's are in `build/beginner.py`). Change them there, not in the `.html` files, then run:

```
python3 build/build.py
python3 build/validate.py
```

The blanks and the step sentences of the starter files are in `build/starters.py`. `build.py` makes each starter file from them and the step files.

`validate.py` needs pygame. It checks every link, runs every finished program, and runs every change on the
"Change the program" lists. It also fills in every starter file and checks that it matches the step files after every step.
