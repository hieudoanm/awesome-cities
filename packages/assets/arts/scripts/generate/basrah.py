"""Bespoke landmark portraits for Basra (corpus duplicate key 'basrah') —
the corpus carries this city twice; this re-exports the basra art.
"""

from generate.basra import (
    draw_basra_grand_mosque,
    draw_basra_museum,
    draw_basra_stadium,
    draw_sayyid_ali,
    draw_shatt_bridge,
)

CITY_ID = "basrah"

LANDMARKS = [
    ("basra-grand-mosque", draw_basra_grand_mosque, 20),
    ("basra-museum", draw_basra_museum, 56),
    ("shatt-al-arab-bridge", draw_shatt_bridge, 94),
    ("basra-international-stadium", draw_basra_stadium, 130),
    ("sayyid-ali-mosque", draw_sayyid_ali, 162),
]
