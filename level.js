// =============================================================================
//  CodeCat Flip — levels
//  Each level is a 6-row text map (ceiling, 4 open rows, floor). Edit a map to
//  change that level, or add another { id, name, map } entry to add a level.
//  The game loads them in order and moves to the next one when you reach F.
// =============================================================================
//
//    #  solid floor / ceiling tile (top and bottom rows)
//    B  wall block (solid, CodeCat cannot walk through it)
//    ^  spike on the floor (pointing up)
//    v  spike on the ceiling (pointing down)
//    o  coin
//    *  optional star (risk / reward)
//    <  enemy arrow that starts moving left
//    >  enemy arrow that starts moving right
//    S  start (CodeCat begins here, standing on the floor)
//    F  goal flag (reaching this column ends the level)
//    .  empty space
//
//  Enemies walk along the floor or ceiling, one square per beat, and turn
//  around when they hit a wall, a spike or the edge of the level.
//
window.LEVELS = [
  {
    id: 'tutorial',
    name: 'Tutorial',
    // Sections (12 columns each):  1 Introduction | 2 Development + Twist | 3 Conclusion
    //                               0         1         2         3
    //                               012345678901234567890123456789012345
    map: [
      "####################################",
      ".....oooB....vv...........<v..o.v.o.",
      ".....B..B...........................",
      ".....B..B...........................",
      "S....B..........^..*<.^.......^.o.^F",
      "####################################",
    ],
  },
  {
    id: 'offbeat',
    name: 'Off-Beat',
    // Sections (12 columns each): 1 Recap | 2 Twist: two patrols, one window | 3 Wait + star | 4 Finale
    // Validated with tools/level-solver.py (solvable, every patrol locally bounded,
    // never two opposite-surface spikes with no free column between them).
    //                               0         1         2         3         4
    //                               01234567890123456789012345678901234567890123456789
    map: [
      "################################################",
      "....o.oo.B.....ov..o.o.......v......v....v...v..",
      "....B....B......................................",
      "....B....B......................................",
      "S...B......^.^>...^.<..^..o^...>*.^...o^o.o^o..F",
      "################################################",
    ],
  },
];
