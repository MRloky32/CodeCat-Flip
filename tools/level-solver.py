#!/usr/bin/env python3
"""Reachability/solvability checker for CodeCat Flip level maps.
Mirrors the pure logic in game.js (solid, eBlocked, eStep, fallFrom, doAction)
so a level map can be validated before it ships: is there a sequence of one
action per beat (left/right/flip/wait) from S to F that never dies, assuming
perfect timing (every beat is hit) and the deterministic enemy patrol?
"""
import sys
from collections import deque

def parse(level_rows):
    assert len(level_rows) == 6
    cols = len(level_rows[0])
    assert all(len(r) == cols for r in level_rows), "rows must be equal length"
    walls = set()
    spikes = set()
    coins = []
    star = None
    enemy_start = []
    start = (0, 1)
    goal = cols - 1
    for i, row in enumerate(level_rows):
        r = 5 - i
        for x, ch in enumerate(row):
            if ch == 'B':
                walls.add((x, r))
            elif ch in '^v':
                spikes.add((x, r))
            elif ch == 'o':
                coins.append((x, r))
            elif ch == '*':
                star = (x, r)
            elif ch in '<>':
                enemy_start.append((x, r, -1 if ch == '<' else 1))
            elif ch == 'S':
                start = (x, r)
            elif ch == 'F':
                goal = x
    return dict(cols=cols, walls=walls, spikes=spikes, coins=coins, star=star,
                enemy_start=enemy_start, start=start, goal=goal)

def solid(lv, x, r):
    return r <= 0 or r >= 5 or x < 0 or x >= lv['cols'] or (x, r) in lv['walls']

def e_blocked(lv, x, r):
    return x < 0 or x >= lv['goal'] or (x, r) in lv['walls'] or (x, r) in lv['spikes']

def e_step(lv, e):
    x, r, d = e
    nx = x + d
    if e_blocked(lv, nx, r):
        d = -d
        nx = x + d
        if e_blocked(lv, nx, r):
            nx = x
    return (nx, r, d)

def fall_from(lv, x, r, g):
    while not solid(lv, x, r + g):
        r += g
        if (x, r) in lv['spikes']:
            return r, True
    return r, False

def do_action(lv, p, a):
    x, r, g = p
    if a in ('left', 'right'):
        dx = 1 if a == 'right' else -1
        nx = x + dx
        if solid(lv, nx, r):
            return (x, r, g), False  # bump, no move
        if (nx, r) in lv['spikes']:
            return (nx, r, g), True  # dead
        fr, dead = fall_from(lv, nx, r, g)
        return (nx, fr, g), dead
    if a == 'flip':
        fr, dead = fall_from(lv, x, r, -g)
        return (x, fr, -g), dead
    return (x, r, g), False  # wait

def enemies_at_step(lv, n):
    """enemy tuple-state after n ticks from ENEMY_START (no deaths/pauses)."""
    es = [(x, r, d) for x, r, d in lv['enemy_start']]
    out = [tuple(es)]
    cur = es
    for _ in range(n):
        cur = [e_step(lv, e) for e in cur]
        out.append(tuple(cur))
    return out

def solve(lv, horizon=400):
    start = lv['start']
    p0 = (start[0], start[1], -1)  # g=-1 means standing on the floor
    enemy_frames = enemies_at_step(lv, horizon)
    seen = set()
    # state: (step, x, r, g)
    q = deque()
    q.append((0, p0, (p0,)))
    seen.add((0,) + p0)
    parent = {}
    while q:
        step, p, path = q.popleft()
        x, r, g = p
        if x >= lv['goal']:
            return path
        if step >= horizon:
            continue
        enemies_prev = enemy_frames[step] if step < len(enemy_frames) else enemy_frames[-1]
        enemies = enemy_frames[step + 1] if step + 1 < len(enemy_frames) else enemy_frames[-1]
        for a in ('left', 'right', 'flip', 'wait'):
            np_, dead = do_action(lv, p, a)
            if dead:
                continue
            nx, nr, ng = np_
            # enemy collision check: same-cell, or a swap (player and enemy cross each other)
            hit = False
            for (ex, er, ed), (pex, per, ped) in zip(enemies, enemies_prev):
                if nx == ex and nr == er:
                    hit = True; break
                if x == ex and r == er and nx == pex and nr == per:
                    hit = True; break
            if hit:
                continue
            key = (step + 1, nx, nr, ng)
            if key in seen:
                continue
            seen.add(key)
            q.append((step + 1, (nx, nr, ng), path + (a,)))
    return None

def fmt_path(path):
    acts = path[1]
    return acts

def check_level(name, rows, horizon=400):
    lv = parse(rows)
    sol = solve(lv, horizon)
    cols = lv['cols']
    if sol is None:
        print(f"[FAIL] {name}: NO SOLUTION FOUND within {horizon} beats (cols={cols})")
        return False
    print(f"[OK]   {name}: solvable in {len(sol) - 1} beats (cols={cols}, goal={lv['goal']})")
    return True

if __name__ == '__main__':
    import importlib.util
    path = sys.argv[1]
    with open(path) as f:
        src = f.read()
    # crude extraction: find each JS array of quoted strings
    import re
    levels = re.findall(r"map:\s*\[(.*?)\]", src, re.S)
    if not levels:
        levels = re.findall(r"LEVEL_MAP\s*=\s*\[(.*?)\]", src, re.S)
    names = re.findall(r"name:\s*['\"]([^'\"]+)['\"]", src)
    ok = True
    for i, block in enumerate(levels):
        rows = re.findall(r'"([^"]*)"', block)
        name = names[i] if i < len(names) else f"level{i}"
        ok = check_level(name, rows) and ok
    sys.exit(0 if ok else 1)
