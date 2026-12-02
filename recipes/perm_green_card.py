"""Employers that sponsored PERM green cards, with their H-1B cases and wages.

    python recipes/perm_green_card.py
    python recipes/perm_green_card.py --list /data/h1b-sponsors/tier/perm-green-card-sponsors/texas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/h1b-sponsors/tier/perm-green-card-sponsors', ['Employer', 'City', 'State', 'Certified H-1B cases', 'Certified PERM cases', 'Median offered wage', 'Top job titles'])
