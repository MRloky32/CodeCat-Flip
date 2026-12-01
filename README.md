# CodeCat Flip

A 2D rhythm platformer starring CodeCat. You can only move on the beat: step, flip gravity or wait.

Up and Down point where CodeCat should be: they flip gravity when CodeCat is on the other surface and wait when it is already there. This came from the digital playtest. Miss 5 beats in a row and the level restarts.

Two levels, played back to back: **Tutorial**, the digital version of the paper prototype from Activity 02 (Video Game Design S03, CUCEI), and **Off-Beat**, a longer level added for Activity 05 that reuses the same mechanic with a new twist (two patrols with one safe window, and a wait-under-pressure stretch). Both teach and test through level design only, with no text on screen while you play. See `docs/RA05-design-rationale.md` for what changed between activities and why.

**Play it:** https://mrloky32.github.io/CodeCat-Flip/ · **itch.io:** https://mrloky32.itch.io/codecat-flip

## What's new (Pitch Day build)

- **CodeCat's hand-drawn expressions.** CodeCat's screen now uses 13 hand-drawn faces instead of line art drawn in code: calm, blinking, curious during the count-in, happy on a good hit, excited on a perfect, smug on a long perfect streak, nervous when the sync bar is low, shocked on a miss, spinning-dizzy when it dies, a wink for the star and pure joy at the goal. The results screen shows CodeCat reacting to your grade.
- **The restart rule is taught when it matters.** Playtesters read the sync bar as a life bar that drains on its own. The bar is now labelled SYNC, each lost pip shows "MISS", a one-time banner states the rule during your first count-in, and running out of sync explains itself ("5 misses in a row: back to the start").
- **Assist mode**, for players new to rhythm games, which was the other playtest finding: a wider timing window (±200 ms instead of ±135 ms) and 8 misses in a row instead of 5. Toggle it on the title screen (T or the button) or in the pause menu. Assisted runs are marked "ASSIST RUN" and never overwrite a best score. After three restarts in one run, the game suggests it once.
- **Combos.** A combo counter appears above the beat track after four hits in a row; the results screen shows your best combo.

## Controls

| Action | Keyboard | Gamepad |
|---|---|---|
| Move left / right | ← → or A D | D-pad left / right |
| Go to the ceiling (or wait if already there) | ↑ or W | D-pad up |
| Go to the floor (or wait if already there) | ↓ or S | D-pad down |
| Flip gravity (toggle) | Space | A |
| Wait one beat | | B |
| Pause | Esc | Start |
| Restart | R | |
| Assist mode on/off (title screen) | T | |

On a phone, on-screen buttons appear after the first tap.

## How to run it

No build step and nothing to install.

1. Download or clone this repository.
2. Open `index.html` in Chrome.

If your browser blocks local files, serve the folder instead, for example with `python3 -m http.server` and then open http://localhost:8000.

## Where to change things

| What | Where |
|---|---|
| The levels | `level.js` — `window.LEVELS` is a list of `{ id, name, map }`; add an entry to add a level, the game plays them in order |
| Tempo, timing windows, move and fall speed, camera, Assist mode values, smug-streak length | the **TUNING** block at the top of `game.js` |
| CodeCat's expressions | `assets/faces.png` (a 4-column atlas; the order is the `FACES` list in `game.js`) |
| Art | `assets/` |

On the title screen, Left/Right (keyboard, gamepad D-pad or the on-screen arrows) picks which level to start from. Clearing a level offers "Next level" automatically.

### Checking a level is solvable before you ship it

`tools/level-solver.py` is a small, dependency-free reimplementation of the
movement/enemy rules in `game.js` (not a copy-paste, a from-scratch model of
the same behaviour). It brute-forces whether some sequence of one
action-per-beat gets CodeCat from `S` to `F` without dying, and flags the
"adjacent opposite-surface spikes" mistake directly (a floor spike right next
to a ceiling spike, with no column to flip in between, is physically
impossible to cross — this bit me once putting together the Off-Beat level).

```
python3 tools/level-solver.py level.js
```

### Level map symbols

```
#  floor / ceiling tile      B  wall block
^  spike on the floor        v  spike on the ceiling
o  coin                      *  optional star
<  enemy moving left         >  enemy moving right
S  start                     F  goal flag
.  empty
```

Example of a live change: move the star one square to the right by moving `*` in `level.js`, or make the level faster by changing `BPM` at the top of `game.js`. Save and reload the page.

## Files

```
index.html     page and styles
level.js       the levels, each as a text map
game.js        game logic, rendering and procedural music (Web Audio)
assets/        CodeCat sprite, expression atlas (faces.png) and title cover
tools/         level-solver.py, the solvability checker used while designing levels
docs/          design rationale for each activity, including before/after metrics
```

## Credits

- Game design, level design and cover art: Louis Adrian García Núñez
- CodeCat character and expressions: a shared design by Louis Adrian García Núñez and Ricardo Ulises Dávila Sánchez
- Code written with an AI assistant (Claude) from my design decisions, as allowed by the activity. The design rationale in `docs/` lists what I asked for and what I decided for each activity.
- Fonts: Pixelify Sans and Tiny5 (Google Fonts)

This project was developed for Jose Luis David Bonilla Carranza's video game design class (Video Game Design S03, CUCEI, Universidad de Guadalajara).
