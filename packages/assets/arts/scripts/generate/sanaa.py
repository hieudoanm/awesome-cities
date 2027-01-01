"""Bespoke landmark portraits for Sana'a (corpus duplicate key 'sanaa') —
the corpus carries this city twice; this re-exports the sana-a art.
"""

from generate.sana_a import (
    draw_al_saleh_mosque,
    draw_althawra_stadium,
    draw_bab_al_yemen,
    draw_dar_al_hajar,
    draw_great_mosque_sanaa,
)

CITY_ID = "sanaa"

LANDMARKS = [
    ("bab-al-yemen-gate", draw_bab_al_yemen, 20),
    ("great-mosque-of-sanaa", draw_great_mosque_sanaa, 56),
    ("dar-al-hajar-palace", draw_dar_al_hajar, 94),
    ("al-saleh-mosque", draw_al_saleh_mosque, 130),
    ("althawra-stadium-sanaa", draw_althawra_stadium, 162),
]
