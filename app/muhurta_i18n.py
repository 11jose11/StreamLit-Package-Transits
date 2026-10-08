from __future__ import annotations

STRINGS = {
    "en": {
        "page_title": "Muhūrta Intelligence",
        "subtitle": "Find the strongest astrological windows for an important activity.",
        "language": "Language",
        "purpose": "Muhūrta type",
        "custom_purpose": "Custom purpose",
        "natal_nakshatra": "Natal Moon Nakṣatra (Tārābala)",
        "city": "City",
        "search_city": "Search city",
        "month": "Month",
        "year": "Year",
        "hours_range": "Practical hours (local time)",
        "hours_range_help": "Only search these hours. 6–18 means 06:00 to 18:59.",
        "hours_range_caption": "Searching {start:02d}:00 to {end:02d}:59",
        "preferred_hours": "Preferred hours inside the range (0–23)",
        "days_range": "Days of the month",
        "days_range_help": "Only search these days of the selected month.",
        "days_range_caption": "Searching days {start}–{end} of {month}",
        "generate": "Find Muhūrtas",
        "interpret": "Explain selected window with Gemini",
        "view_data": "Astrological Data",
        "why_best": "Why this window",
        "strengths": "Strengths",
        "warnings": "Warnings",
        "hard_failures": "Hard failures",
        "score": "Score",
        "status": "Status",
        "advanced": "Advanced Settings",
        "step1": "STEP 1 — Search one month",
        "step2": "STEP 2 — Select a window and explain",
        "no_gemini_yet": "Select a candidate, then explain with Gemini.",
        "ready": "Top Muhūrtas ready. Ranking is deterministic. Gemini does not calculate.",
        "preparing": "Building the month profile and scanning windows...",
        "rank": "Rank",
        "window": "Time window",
        "lmt": "LMT",
        "lagna": "Lagna",
        "chandra_lagna": "Chandra Lagna",
        "hora": "Horā",
        "karaka": "Primary Kāraka",
        "tara": "Tārā",
        "sources": "Sources",
        "cautions": "Cautions",
        "recommendation": "Recommended exact window",
        "none": "none",
        "location_needed": "Search and select a city so latitude, longitude, and timezone are set.",
        "select_candidate": "Selected window",
        "go": "Go",
        "panchanga": "Pañcāṅga",
        "tithi": "Tithi",
        "vara": "Vāra",
        "nakshatra": "Nakṣatra",
        "karana": "Karaṇa",
        "yoga": "Yoga",
        "pada": "Pāda",
        "panchanga_notes": "Pañcāṅga notes",
        "planetary_notes": "Planetary notes",
        "natal_notes": "Natal compatibility",
        "flags": "Flags",
        "no_windows": "No Muhūrta windows in this search.",
        "empty_hard_filtered": (
            "Almost every sample was removed before a chart was scored. "
            "Typical removals: an occupied 8th house, avoided Tārā (1, 3, 5, 7), "
            "Janma Nakṣatra, Viṣṭi, Vyatipāta, and Vaidhṛti. Widen the days or the hours."
        ),
        "empty_duration": (
            "Charts were scored, then every window shorter than {minutes} minutes was dropped. "
            "Lower the minimum duration, or widen the hours."
        ),
        "empty_generic": (
            "Nothing in this day and hour range survived ranking. "
            "Widen the days or the practical hours."
        ),
        "scan_stats": (
            "Samples {samples} · hard-filtered {hard_filtered} · "
            "Lagna evaluations {lagna_evaluations} · RAG embeddings {embedding_calls}"
        ),
    },
    "es": {
        "page_title": "Muhūrta Intelligence",
        "subtitle": "Encuentra las ventanas astrológicas más sólidas para una actividad importante.",
        "language": "Idioma",
        "purpose": "Tipo de Muhūrta",
        "custom_purpose": "Propósito personalizado",
        "natal_nakshatra": "Nakṣatra lunar natal (Tārābala)",
        "city": "Ciudad",
        "search_city": "Buscar ciudad",
        "month": "Mes",
        "year": "Año",
        "hours_range": "Horario práctico (hora local)",
        "hours_range_help": "Solo busca entre estas horas. 6–18 significa de 06:00 a 18:59.",
        "hours_range_caption": "Buscar de {start:02d}:00 a {end:02d}:59",
        "preferred_hours": "Horas preferidas dentro del rango (0–23)",
        "days_range": "Días del mes",
        "days_range_help": "Solo busca estos días del mes seleccionado.",
        "days_range_caption": "Buscar los días {start}–{end} de {month}",
        "generate": "Buscar Muhūrtas",
        "interpret": "Explicar la ventana seleccionada con Gemini",
        "view_data": "Datos astrológicos",
        "why_best": "Por qué esta ventana",
        "strengths": "Fortalezas",
        "warnings": "Advertencias",
        "hard_failures": "Fallos estructurales",
        "score": "Puntuación",
        "status": "Estado",
        "advanced": "Ajustes avanzados",
        "step1": "PASO 1 — Buscar un mes",
        "step2": "PASO 2 — Selecciona una ventana y explica",
        "no_gemini_yet": "Selecciona un candidato y luego explica con Gemini.",
        "ready": "Muhūrtas listas. El ranking es determinista. Gemini no calcula.",
        "preparing": "Armando el perfil del mes y recorriendo ventanas...",
        "rank": "Rango",
        "window": "Ventana horaria",
        "lmt": "LMT",
        "lagna": "Lagna",
        "chandra_lagna": "Chandra Lagna",
        "hora": "Horā",
        "karaka": "Kāraka principal",
        "tara": "Tārā",
        "sources": "Fuentes",
        "cautions": "Precauciones",
        "recommendation": "Ventana exacta recomendada",
        "none": "ninguno",
        "location_needed": "Busca y selecciona una ciudad para fijar latitud, longitud y zona horaria.",
        "select_candidate": "Ventana seleccionada",
        "go": "Buscar",
        "panchanga": "Pañcāṅga",
        "tithi": "Tithi",
        "vara": "Vāra",
        "nakshatra": "Nakṣatra",
        "karana": "Karaṇa",
        "yoga": "Yoga",
        "pada": "Pāda",
        "panchanga_notes": "Notas de Pañcāṅga",
        "planetary_notes": "Notas planetarias",
        "natal_notes": "Compatibilidad natal",
        "flags": "Marcas",
        "no_windows": "No hay ventanas de Muhūrta en esta búsqueda.",
        "empty_hard_filtered": (
            "Casi todas las muestras se eliminaron antes de valorar la carta. "
            "Suelen caer por casa 8 ocupada, Tārā evitada (1, 3, 5, 7), "
            "Nakṣatra Janma, Viṣṭi, Vyatipāta y Vaidhṛti. Amplía los días o las horas."
        ),
        "empty_duration": (
            "Se valoraron cartas y luego se descartó toda ventana de menos de {minutes} minutos. "
            "Baja la duración mínima o amplía las horas."
        ),
        "empty_generic": (
            "Nada en este rango de días y horas sobrevivió al ranking. "
            "Amplía los días o el horario práctico."
        ),
        "scan_stats": (
            "Muestras {samples} · filtradas {hard_filtered} · "
            "evaluaciones de Lagna {lagna_evaluations} · embeddings RAG {embedding_calls}"
        ),
    },
}


MONTHS_ES = {
    "January": "enero",
    "February": "febrero",
    "March": "marzo",
    "April": "abril",
    "May": "mayo",
    "June": "junio",
    "July": "julio",
    "August": "agosto",
    "September": "septiembre",
    "October": "octubre",
    "November": "noviembre",
    "December": "diciembre",
}


def month_label(language: str, english_name: str) -> str:
    if str(language).startswith("es"):
        return MONTHS_ES.get(english_name, english_name)
    return english_name


def unique_choice_labels(items: list[dict], *keys: str) -> list[str]:
    """Labels safe for a Streamlit selectbox. Duplicate city names stay distinct."""
    raw: list[str] = []
    for item in items:
        label = ""
        for key in keys:
            label = str(item.get(key) or "").strip()
            if label:
                break
        raw.append(label or "—")
    totals: dict[str, int] = {}
    for label in raw:
        totals[label] = totals.get(label, 0) + 1
    seen: dict[str, int] = {}
    labels: list[str] = []
    for item, label in zip(items, raw, strict=True):
        if totals[label] == 1:
            labels.append(label)
            continue
        seen[label] = seen.get(label, 0) + 1
        extra = (
            str(item.get("secondary_text") or "").strip()
            or str(item.get("country") or "").strip()
            or str(item.get("timezone") or "").strip()
        )
        if extra and extra not in label:
            labels.append(f"{label} · {extra}")
        else:
            labels.append(f"{label} ({seen[label]})")
    return _disambiguate(labels)


def _disambiguate(labels: list[str]) -> list[str]:
    totals: dict[str, int] = {}
    for label in labels:
        totals[label] = totals.get(label, 0) + 1
    seen: dict[str, int] = {}
    unique: list[str] = []
    for label in labels:
        if totals[label] == 1:
            unique.append(label)
            continue
        seen[label] = seen.get(label, 0) + 1
        unique.append(f"{label} ({seen[label]})")
    return unique


def format_local_window(
    start: str,
    end: str,
    timezone: str,
    *,
    with_zone: bool = True,
) -> str:
    """Show a Muhūrta window on the city clock used by the hour selector.

    A missing or unreadable timestamp falls back to the raw text so one bad
    window cannot stop the rest of the list from rendering.
    """
    try:
        clock = _clock_range(start, end, timezone)
    except (TypeError, ValueError, KeyError, OSError):
        raw_start = str(start).strip() if start else ""
        raw_end = str(end).strip() if end else ""
        if raw_start and raw_end:
            clock = f"{raw_start} → {raw_end}"
        else:
            clock = raw_start or raw_end or "—"
    if with_zone and timezone:
        return f"{clock} ({timezone})"
    return clock


def window_option_label(rank: int, start: str, end: str, timezone: str) -> str:
    return f"#{rank} · {format_local_window(start, end, timezone, with_zone=False)}"


def empty_search_message(language: str, stats: dict, minimum_minutes: int) -> str:
    samples = int(stats.get("samples") or 0)
    hard = int(stats.get("hard_filtered") or 0)
    lagna = int(stats.get("lagna_evaluations") or 0)
    if samples > 0 and hard / samples >= 0.8:
        return t(language, "empty_hard_filtered")
    if lagna > 0:
        return t(language, "empty_duration").format(minutes=int(minimum_minutes))
    return t(language, "empty_generic")


def _clock_range(start: str, end: str, timezone: str) -> str:
    from datetime import datetime
    from zoneinfo import ZoneInfo

    def _parse(value: str) -> datetime:
        text = str(value or "").strip().replace("Z", "+00:00")
        if not text:
            raise ValueError("empty timestamp")
        parsed = datetime.fromisoformat(text)
        if timezone and parsed.tzinfo is not None:
            return parsed.astimezone(ZoneInfo(timezone))
        return parsed

    start_local = _parse(start)
    end_local = _parse(end)
    if start_local.date() == end_local.date():
        return f"{start_local:%Y-%m-%d %H:%M}–{end_local:%H:%M}"
    return f"{start_local:%Y-%m-%d %H:%M} → {end_local:%Y-%m-%d %H:%M}"


def t(language: str, key: str) -> str:
    table = STRINGS["es"] if language.startswith("es") else STRINGS["en"]
    return table.get(key, key)


def tithi_label(panch: dict) -> str:
    name = (panch.get("tithi_name") or "").strip()
    if not name:
        raw = (panch.get("tithi_id") or "").split("_")[-1]
        name = raw.replace("_", " ").title() if raw else "—"
    paksha = (panch.get("paksha") or "").lower()
    if paksha == "shukla":
        return f"Śukla {name}"
    if paksha == "krishna":
        return f"Kṛṣṇa {name}"
    return name or "—"


def panchanga_flags(panch: dict) -> list[str]:
    flags: list[str] = []
    mapping = (
        ("is_amavasya", "Amāvasyā"),
        ("is_krishna_chaturdashi", "Kṛṣṇa Caturdaśī"),
        ("is_rikta", "Riktā"),
        ("is_ashtami", "Aṣṭamī"),
        ("is_visti", "Viṣṭi"),
        ("is_vaidhrti", "Vaidhṛti"),
        ("is_vyatipata", "Vyatipāta"),
    )
    for key, label in mapping:
        if panch.get(key):
            flags.append(label)
    return flags
