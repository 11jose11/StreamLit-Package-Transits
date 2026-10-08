from muhurta_i18n import (
    empty_search_message,
    format_local_window,
    month_label,
    unique_choice_labels,
    window_option_label,
)


def test_format_local_window_shows_city_date() -> None:
    label = format_local_window(
        "2026-10-14T06:00:00Z",
        "2026-10-14T07:30:00Z",
        "Europe/Madrid",
    )
    assert label == "2026-10-14 08:00–09:30 (Europe/Madrid)"


def test_format_local_window_keeps_raw_text_when_unreadable() -> None:
    assert format_local_window("", "", "Europe/Madrid") == "— (Europe/Madrid)"
    broken = format_local_window("not-a-date", "also-bad", "Not/AZone")
    assert "not-a-date" in broken
    assert "also-bad" in broken


def test_window_option_includes_rank_and_date() -> None:
    label = window_option_label(
        2,
        "2026-10-14T08:00:00+02:00",
        "2026-10-14T09:00:00+02:00",
        "Europe/Madrid",
    )
    assert label == "#2 · 2026-10-14 08:00–09:00"


def test_month_label_follows_language() -> None:
    assert month_label("es", "October") == "octubre"
    assert month_label("en", "October") == "October"


def test_unique_choice_labels_split_duplicate_cities() -> None:
    labels = unique_choice_labels(
        [
            {"label": "Madrid", "country": "Spain"},
            {"label": "Madrid", "country": "Spain"},
            {"label": "Lisbon", "country": "Portugal"},
        ],
        "label",
        "city",
    )
    assert len(labels) == len(set(labels))
    assert labels[2] == "Lisbon"


def test_empty_search_message_names_the_hard_filter() -> None:
    text = empty_search_message(
        "en",
        {"samples": 100, "hard_filtered": 90, "lagna_evaluations": 10},
        15,
    )
    assert "8th house" in text
    duration = empty_search_message(
        "es",
        {"samples": 40, "hard_filtered": 4, "lagna_evaluations": 12},
        15,
    )
    assert "15" in duration
