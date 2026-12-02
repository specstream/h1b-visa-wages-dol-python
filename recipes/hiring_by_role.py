"""Employers hiring a role, from their H-1B and PERM filings, by occupation, state and city.

    python recipes/hiring_by_role.py
    python recipes/hiring_by_role.py --list /data/hiring/occupation/15-2051-data-scientists/new-york
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/hiring', ['Employer', 'City', 'State', 'Certified H-1B cases', 'Certified PERM cases', 'Median offered wage', 'Top job titles'])
