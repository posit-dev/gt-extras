import warnings

import pytest

from gt_extras import _utils_color
from gt_extras._utils_color import (
    _get_discrete_colors_from_palette,
    _get_palette,
)


@pytest.fixture
def fake_html_color(monkeypatch):
    monkeypatch.setattr(
        _utils_color,
        "_html_color",
        lambda colors: [f"html:{color}" for color in colors],
    )


def test_get_palette_none_uses_default(monkeypatch, fake_html_color):
    monkeypatch.setattr(
        _utils_color, "DEFAULT_PALETTE", ["#111111", "#222222"]
    )

    assert _get_palette(None) == ["html:#111111", "html:#222222"]


def test_get_palette_list_passes_through(fake_html_color):
    assert _get_palette(["red", "blue"]) == ["html:red", "html:blue"]


def test_get_palette_named_palette(monkeypatch, fake_html_color):
    monkeypatch.setattr(
        _utils_color, "ALL_PALETTES", {"custom": ["#111111", "#222222"]}
    )

    assert _get_palette("custom") == ["html:#111111", "html:#222222"]


def test_get_palette_unknown_string_is_single_color(
    monkeypatch, fake_html_color
):
    monkeypatch.setattr(_utils_color, "ALL_PALETTES", {})

    assert _get_palette("red") == ["html:red"]


class FakeGradientPalette:
    result = []
    last_colors = None
    last_vals = None

    def __init__(self, colors):
        FakeGradientPalette.last_colors = colors

    def __call__(self, vals):
        FakeGradientPalette.last_vals = vals
        return list(FakeGradientPalette.result)


@pytest.fixture
def fake_discrete_dependencies(monkeypatch, fake_html_color):
    monkeypatch.setattr(
        _utils_color,
        "_get_domain_factor",
        lambda df, vals: ("domain", df, vals),
    )
    monkeypatch.setattr(
        _utils_color,
        "_rescale_factor",
        lambda df, vals, domain, palette: [0.0, 1.0],
    )
    monkeypatch.setattr(
        _utils_color, "GradientPalette", FakeGradientPalette
    )


def test_get_discrete_colors_from_palette(fake_discrete_dependencies):
    FakeGradientPalette.result = ["#111111", "#222222"]

    with warnings.catch_warnings():
        warnings.simplefilter("error")
        result = _get_discrete_colors_from_palette(
            palette=["red", "blue"],
            data=["a", "b"],
            data_table=object(),
        )

    assert result == ["#111111", "#222222"]
    assert FakeGradientPalette.last_colors == ["html:red", "html:blue"]
    assert FakeGradientPalette.last_vals == [0.0, 1.0]


def test_get_discrete_colors_none_becomes_transparent(
    fake_discrete_dependencies,
):
    FakeGradientPalette.result = ["#111111", None]

    with pytest.warns(UserWarning, match="transparent"):
        result = _get_discrete_colors_from_palette(
            palette=["red"],
            data=["a", "b"],
            data_table=object(),
        )

    assert result == ["#111111", "transparent"]
