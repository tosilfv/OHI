"""Scene geometry and paths, inherited from approved version 14."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / 'assets'
CAMP_ASSETS = ASSETS / 'scenes' / 'camp'
CHARACTER_ASSETS = ASSETS / 'characters' / 'ohi'
AUDIO_ASSETS = ASSETS / 'audio' / 'camp'

W, H = 824, 464
SEAT_X, SEAT_Y, WALK_Y = 200., 342.5, 365.
SOLE_Y = 438
FIRE_X, FIRE_Y = 690, 668
