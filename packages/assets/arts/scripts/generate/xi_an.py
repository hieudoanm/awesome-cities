"""Bespoke landmark portraits for Xi'an (corpus duplicate key 'xi-an') —
the corpus carries this city twice; this re-exports the xian art.
"""

from generate.xian import (
    draw_bell_tower_of_xi_an,
    draw_big_wild_goose_pagoda,
    draw_drum_tower_of_xi_an,
    draw_small_wild_goose_pagoda,
    draw_xi_an_city_wall_gate,
)

BESPOKE = {
    "xi-an": [
        ("big-wild-goose-pagoda", draw_big_wild_goose_pagoda, 20),
        ("xi-an-city-wall-gate", draw_xi_an_city_wall_gate, 56),
        ("bell-tower-of-xi-an", draw_bell_tower_of_xi_an, 94),
        ("drum-tower-of-xi-an", draw_drum_tower_of_xi_an, 130),
        ("small-wild-goose-pagoda", draw_small_wild_goose_pagoda, 162),
    ]
}
