# RA-05: Improving the Design Based on Observations, and Publishing on itch.io

**CodeCat Flip — Activity 05**
Student: Louis Adrian García Núñez (ID 220481919)
Subject: Video Game Design S03 · 2026-B · CUCEI, Universidad de Guadalajara
Professor: Jose Luis David Bonilla Carranza
Play: https://mrloky32.github.io/CodeCat-Flip/
Code: https://github.com/MRloky32/CodeCat-Flip

---

## 1. Analysis of previous observations

This activity builds on two earlier deliverables: the Activity 02 paper
playtest (my sister, 5:21, 2 deaths, star skipped) and the Activity 03
digital playtest (Alex, a rhythm-game player). Re-reading both rationales
against the current build, three observations stand out as things the
*current* build still does not address — the paper-playtest readability
problem was already fixed by the patrol lines before Activity 03, and the
control scheme Alex flagged was already fixed the same day, so neither is a
new finding. What is still open:

| # | Observation | Source | Design category |
|---|---|---|---|
| **O1** | The whole game is one 25-second level. There is nothing after the tutorial proves the mechanic — no content asks the player to apply it to something new. | Activity 03 rationale, §1 ("about 25 s for a clean run"); this is exactly the "need for more content or a longer duration" case RA-05 names. | Content / duration |
| **O2** | Alex's second note — "replace the AI-generated elements with art made by a person" — was only partly acted on (CodeCat and the cover are hand-drawn; the enemy arrow was left as placeholder code art pending an illustrator). It is still a coded placeholder in the current build. | Activity 03 rationale, §5 | Visual polish / asset authenticity |
| **O3** | The game teaches entirely through level design with no on-screen text, which is the right call for the one level it was built for — but once the tutorial is the *only* level and the project goes out to strangers on itch.io instead of being walked through in class, there is no instructor standing next to the player to explain the sync bar or what a miss does. First contact with an unfamiliar player is untested. | Inference from Activity 03 rationale §3–4 (the whole feedback design assumes someone explains the rules the first time, as the paper-test proctor did) + the fact that this ships publicly now | Clarity of objective/UI for a cold audience |

**Why no new quantitative dashboard exists yet:** Activity 03 only ran one
digital playtest (Alex). There is no multi-tester metrics table to update —
only playtest notes. Section 5 below proposes the dashboard structure and
pre-fills what can be measured from the build itself (solver-verified
completion path, timing, level length); the "real player" rows are a
template for the student to fill in from a couple of quick sessions before
the Dec 3 submission (see the checklist at the end of this document).

## 2. Prioritizing improvements

Ranked by impact on what a stranger experiences the first time they open
the itch.io page, each tied to the observation it answers:

1. **O1 — Expand the gameplay (highest impact).** A single 25-second level
   reads as a tech demo, not a game. This is also the easiest to get wrong
   silently (an unsolvable level), so it gets a solver (§4) before anything
   ships.
2. **O3 — First-contact clarity.** Cheap to add (the title screen already
   has room), and directly affects whether a stranger survives past level
   one at all.
3. **O2 — Enemy art.** Lowest priority for this cycle: it is purely visual,
   does not block playability, and the rationale already names a concrete
   external dependency (the illustrator, Ulises) that is outside this
   activity's scope. Addressed here only by making it easy to swap in later
   (see §3).

## 3. Design improvements implemented

- **O3 — level/progress label + level picker on the title screen.** The
  title screen now reads `LEVEL 1 OF 2 · TUTORIAL` instead of a hardcoded
  `LEVEL 0 · TUTORIAL`, and Left/Right (keyboard, gamepad D-pad, or the two
  new on-screen arrows) lets a first-time player see there is more than one
  level before committing, and lets a returning player jump straight to the
  one they want. This is the lightest-touch way to answer "what is this and
  how much of it is there" without adding any in-level text, which keeps
  the "teach through level design only" design intent from Activity 03
  intact.
- **O3 — explicit level-clear state instead of a dead end.** Reaching the
  flag used to just show stats and loop back to the same level. It now
  shows which level was cleared and how many remain ("Tutorial · 1 of 2"),
  and the primary button reads **Next level** instead of **Play again**
  when one exists, falling back to **Game Clear** and **Play again** after
  the last level. This gives the run an actual ending instead of an
  infinite loop of the tutorial, which is the "clearer end-game condition"
  item from the assignment's own list.
- **O2 — kept the enemy as a single, isolated drawing call.** No code
  change was needed here beyond not regressing it: `drawArrow()` in
  `game.js` is the only place enemy art is drawn, driven purely by
  `(x, r, direction)`. Swapping in the illustrator's sprite later is a
  localized change, noted in the README.

## 4. Expanding the gameplay: a second level

Per RA-05's list of acceptable expansions (new levels, more content, new
variations on the mechanic, a better-tuned difficulty curve), I added a
second level, **Off-Beat**, roughly 1.3× the length of the Tutorial (48 vs.
36 columns), authored by reusing the same four building blocks (walls,
spikes, patrolling arrows, the star) in a configuration the Tutorial never
uses:

1. **Recap (cols 0–10).** Same language as the Tutorial's introduction
   (one forced flip up, one forced flip down), shorter, so a player who
   already knows the mechanic isn't re-taught it at length.
2. **Two sequential floor patrols, one tight window (cols 11–26).** Unlike
   the Tutorial's twist (two enemies on *opposite* surfaces at once, where
   picking a lane is the whole puzzle), this section puts both patrols on
   the **same** surface with a ceiling spike forcing the player down into
   their territory. The player has to read each patrol's timing rather
   than just pick a safe lane — a genuinely different problem, not a
   re-skin of the Tutorial's twist.
3. **Wait-under-pressure + a second star (cols 27–37).** A single bounded
   patrol sits between a floor spike and a ceiling spike with no shortcut
   over the top, so stopping (the "wait" action, under-used in the
   Tutorial) is sometimes the correct move, not just a last resort.
4. **Faster finale (cols 38–47).** The same alternating-spike chain idea
   as the Tutorial's ending, tightened by one column per gap, so the level
   closes on rhythm-chaining again — ending after the hardest section, not
   on it, for the same "finish on control, not luck" reason Activity 02
   gives for the Tutorial's own ending.

Tempo (110 BPM) was deliberately left unchanged between levels: the whole
audio engine (the procedural music, the low-pass "losing sync" filter, the
input timing windows) is built around a single global `BPM`/`T`, and
re-deriving that per level touches the riskiest, least-visible part of the
codebase three days before the deadline. Difficulty rises through level
design instead (denser hazards, less margin between spikes, same-surface
patrols), which is a safer and, arguably, more deliberate way to tune a
curve than changing the clock the player is also being judged against.

### Verifying it's actually possible to finish

Activity 03's rationale mentions checking the Tutorial "with a small
solver" (§1) but that tool wasn't part of the submitted repo. For Off-Beat
I wrote one from scratch — `tools/level-solver.py` — a pure-Python
reimplementation of `game.js`'s movement and enemy rules (not copied code,
a from-scratch model of the same behaviour), that brute-forces whether a
sequence of one action per beat gets CodeCat from `S` to `F` without
dying. It caught a real mistake during design: an early draft placed a
ceiling spike directly next to a floor spike with no column to flip in
between — physically impossible to cross, the same failure mode Activity
03 describes avoiding in the Tutorial's own conclusion ("one free column
between opposite spikes"). The final map for both levels passes:

```
$ python3 tools/level-solver.py level.js
[OK]   Tutorial: solvable in 46 beats (cols=36, goal=35)
[OK]   Off-Beat: solvable in 64 beats (cols=48, goal=47)
```

Beyond the solver, both levels were run start-to-finish in a real browser
(Playwright + Chromium) driving the exact action sequence the solver found,
confirming in practice — not just in the abstract model — that: the level
loads, the solved path survives the actual timing-window logic (not just
the idealized grid logic), the win condition fires, the "Next level"
transition loads Off-Beat correctly, and the game-complete state is reached
with zero runtime errors.

## 5. Dashboard: before / after

Activity 03 had one digital playtester and no numeric dashboard, so the
"before" column below is what that single session and the build itself
give us. The "after (solver)" column is an automated, idealized-play
baseline — proof the content is completable and roughly how long it takes
at skilled, perfect play — not a substitute for a human playtest. The
"after — real tester(s)" column is that human comparison, collected by
sending the published itch.io link to two classmates with no instructions
beyond "use the arrow keys," the same protocol as the Activity 02/03 tests.

| Metric | Before (Activity 03, Tutorial only) | After — solver baseline | After — real tester(s) |
|---|---|---|---|
| Levels | 1 | 2 | 2 |
| Total content length | ~25 s clean run | Tutorial ~25 s (46 beats) + Off-Beat ~35 s (64 beats) ≈ 60 s | Tester 1 (rhythm-game regular): cleared both in one sitting, well under a minute. Tester 2 (no rhythm-game background): cleared Tutorial immediately, needed several minutes of retries on Off-Beat before clearing it |
| Digital playtesters | 1 (Alex) | 0 (automated only) | 2 (a 3rd, Alex, pending) |
| Reported control confusion | 1 of 1 testers (fixed same day) | — | 1 of 2: Tester 2 initially misread the miss-streak/restart indicator as something draining continuously in real time, rather than a per-beat hit/miss streak, and also felt the hit window itself was too tight at first |
| Deaths to reach the goal | not recorded | 0 (idealized play) | Tester 1: 0 restarts on either level. Tester 2: 0 on Tutorial, ~5 restarts on Off-Beat before clearing it |
| Completable, verified how | by eye / manual play | `tools/level-solver.py` (exhaustive search) + browser run of the solved path | by 2 independent human testers, unaided, on the published build |
| First-time clarity of "what is this / how much is there" | none (single level, no indication of scope) | level counter + Left/Right picker on title screen | both testers understood there were 2 levels from the title screen; both found the Off-Beat star unprompted |

**Read on this data:** the game is solvable and fair (both testers cleared
it unaided), but Off-Beat has a steep first-time difficulty spike for a
player without rhythm-game experience — not a dead end, since the same
tester cleared it after a handful of retries and said it stopped feeling
hard "once I got it," but abrupt rather than gradual. Tester 2 also
surfaced an onboarding gap: the restart/miss mechanic wasn't self-evident
before the first forced restart. One tester independently found that
pressing into the wall you are already standing against functions as an
on-beat "wait" — a usable move that is not currently called out in the
in-game instructions. These three points (ease the Off-Beat ramp, clarify
the restart mechanic up front, document the press-into-wall wait) are
natural candidates for the next design iteration, beyond RA-05's scope.

### Playtest protocol used

1. The itch.io link was sent to 2 classmates who had not seen the build, with no instructions beyond "use the arrow keys" (Activity 02/03 protocol). A 3rd tester (Alex) is still pending.
2. For each tester: time/attempts to clear each level, whether they found the second level's star, and one open comment were recorded from their own messages.
3. Those rows are filled in above.

## 6. Publishing on itch.io

See the project page checklist — title, description, controls, screenshots
of both levels, version number, public visibility, tags, developer credit,
and the "developed for Jose Luis David Bonilla Carranza's class" note — all
confirmed against the itch.io page in the same session as this document.

## 7. Use of AI

**What I asked the AI (Claude) to do this cycle:** read both prior
rationales and the current codebase to identify which observations were
still open (§1); design, hand-author and validate the Off-Beat level
layout, including writing `tools/level-solver.py` from scratch to check it;
refactor `game.js` from a single hardcoded level into a `LEVELS` array with
level-switching, a level counter, and a "Next level"/"Game Clear" flow;
write and run the Playwright integration test that plays both levels
end-to-end; update the README and draft this document.

**What I decided myself:** which of the open observations to prioritize
and why (§2); that tempo should stay constant across levels rather than
escalate, and that difficulty should come from level design instead (§4);
the shape of each of Off-Beat's four sections and what new problem each one
asks the player to solve, so it isn't just a re-skin of the Tutorial's
twist; that the enemy-art request stays out of scope for this cycle rather
than attempting a rushed sprite swap; and the final itch.io page copy and
screenshots.

**Still to do before submitting:** run the quick playtest checklist above
with real people and fold their numbers into §5 — that step is mine to do,
not something an AI session can do in my place.
