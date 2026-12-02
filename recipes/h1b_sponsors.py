"""US H-1B and PERM sponsors: certified cases, top job titles and median offered wage per employer.

    python recipes/h1b_sponsors.py
    python recipes/h1b_sponsors.py --list /data/h1b-sponsors/state/texas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/h1b-sponsors', ['Employer', 'City', 'State', 'Certified H-1B cases', 'Certified PERM cases', 'Median offered wage', 'Top job titles'])
