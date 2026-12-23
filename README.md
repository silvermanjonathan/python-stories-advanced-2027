# python-stories-advanced-2027

Three paths of Python stories for students who know loops, lists, functions and dictionaries: Objects, Motion and Puzzles. Each story builds one program a step at a
time. Every step fixes a problem and leads to the next one. Mini lessons follow each story.

## The website

https://silvermanjonathan.github.io/python-stories-advanced-2027/advanced_stories_hub.html

There is no `index.html`, so the bare site address shows nothing. Use the link above.
Do Objects before Motion. Puzzles can go at any time. Pinball with objects is still being made, so its place in Motion says Coming soon.

## What is here

| Place | What it holds |
|---|---|
| `advanced_stories_hub.html` | Course home. |
| `objects_*.html`, `motion_*.html`, `puzzles_*.html` | One page for each story: what to teach first, the story, the new ideas, the program, and changes to try. |
| `stories/` | The stories that stop at each question and wait for an answer. |
| `videos/` | The same stories as silent videos. The five from student projects are videos only, with no program to download. |
| `programs/` | Each finished program, and the program after each step. |
| `build/` | What writes the pages. |

## Changing the pages

The words are in `build/advanced.py` (Pinball's are in `build/beginner.py`). Change them there, not in the `.html` files, then run:

```
python3 build/build.py
python3 build/validate.py
```

`validate.py` needs pygame. It checks every link, runs every finished program, and runs every change on the
"Change the program" lists.
