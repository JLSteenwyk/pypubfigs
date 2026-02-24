import matplotlib.pyplot as plt

from pypubfigs.themes import (
    theme_simple,
    theme_grid,
    theme_big_simple,
    theme_big_grid,
    theme_grey,
    theme_black,
    theme_blue,
    theme_red,
)


def test_theme_constructors_apply_expected_defaults():
    for fn in (
        theme_simple,
        theme_grid,
        theme_big_simple,
        theme_big_grid,
        theme_grey,
        theme_black,
        theme_blue,
        theme_red,
    ):
        out = fn()
        assert out is None
        assert plt.rcParams["axes.spines.top"] is False
        assert plt.rcParams["axes.spines.right"] is False


def test_grid_themes_put_grid_below_data():
    theme_grid()
    assert plt.rcParams["axes.grid"] is True
    assert plt.rcParams["axes.axisbelow"] is True

    theme_big_grid()
    assert plt.rcParams["axes.grid"] is True
    assert plt.rcParams["axes.axisbelow"] is True


def test_dark_themes_set_expected_text_colors():
    theme_black()
    assert plt.rcParams["text.color"] == "white"

    theme_blue()
    assert plt.rcParams["text.color"] == "white"

    theme_red()
    assert plt.rcParams["text.color"] == "white"
