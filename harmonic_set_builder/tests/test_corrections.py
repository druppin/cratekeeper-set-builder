"""Regression tests from the DJ's own corrections (made in the Phrases view, exported with
``hsb export-corrections``). Each corrected track records how well the rules matched it
when exported; a rule change must not make any of them worse."""
import json
from pathlib import Path

import pytest

from harmonic_set_builder.analysis.benchmark import correction_agreement

FIXTURES = Path(__file__).parent / "fixtures" / "corrections.json"
TRACKS = json.loads(FIXTURES.read_text(encoding="utf-8")) if FIXTURES.is_file() else {}
TOLERANCE = 0.02  # small float noise; anything more is a real regression


@pytest.mark.skipif(not TRACKS, reason="no corrections exported yet (hsb export-corrections)")
@pytest.mark.parametrize("name", sorted(TRACKS))
def test_rules_do_not_get_worse_on_corrected_tracks(name):
    fx = TRACKS[name]
    labels, boundaries = correction_agreement(fx)
    assert labels >= fx["baseline"]["labels"] - TOLERANCE, f"{name}: bars labeled right fell to {labels:.0%}"
    assert boundaries >= fx["baseline"]["boundaries"] - TOLERANCE, f"{name}: boundaries found fell to {boundaries:.0%}"
