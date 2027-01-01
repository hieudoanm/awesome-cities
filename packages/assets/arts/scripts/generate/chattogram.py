"""Bespoke landmark portraits for Chattogram (corpus duplicate key) —
the corpus carries this city twice; this re-exports the chittagong art.
"""

from generate.chittagong import (
    draw_bayazid_shrine,
    draw_court_building,
    draw_ethnological_museum,
    draw_guliakhali_mosque,
    draw_ma_aziz_stadium,
)

CITY_ID = "chattogram"

LANDMARKS = [
    ("chittagong-court-building", draw_court_building, 20),
    ("guliakhali-mosque", draw_guliakhali_mosque, 56),
    ("ethnological-museum-chittagong", draw_ethnological_museum, 94),
    ("ma-aziz-stadium", draw_ma_aziz_stadium, 130),
    ("bayazid-bostami-shrine", draw_bayazid_shrine, 162),
]
