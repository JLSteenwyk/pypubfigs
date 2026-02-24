import pytest

from pypubfigs.palettes import friendly_pal, friendly_pals


def test_friendly_pal_returns_full_discrete_palette_by_default():
    pal = friendly_pal("bright_seven")
    assert pal == friendly_pals["bright_seven"]
    assert len(pal) == len(friendly_pals["bright_seven"])


def test_friendly_pal_supports_explicit_discrete_size():
    pal = friendly_pal("vibrant_seven", n=3)
    assert pal == friendly_pals["vibrant_seven"][:3]


def test_friendly_pal_continuous_interpolates_to_requested_length():
    pal = friendly_pal("contrast_three", n=50, type="continuous")
    assert len(pal) == 50


def test_friendly_pal_validates_palette_and_size():
    with pytest.raises(ValueError, match="not found"):
        friendly_pal("does_not_exist")

    with pytest.raises(ValueError, match="Requested more colors"):
        friendly_pal("contrast_three", n=4, type="discrete")


def test_new_palettes_are_available_with_expected_sizes():
    assert len(friendly_pal("tableau_ten")) == 10
    assert len(friendly_pal("glasbey_twelve")) == 12
    assert len(friendly_pal("viridis_eight")) == 8
    assert len(friendly_pal("cividis_eight")) == 8
