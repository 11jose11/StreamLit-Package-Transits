from __future__ import annotations

import calendar
import json

import streamlit as st

from api_client import get_health, post_json
from config import MUHURTA_TIMEOUT, api_url
from constants import MONTH_NAMES
from state import init_state

st.set_page_config(page_title="Calendario de contenido", layout="wide")
init_state()

health = get_health()
ephemeris_ok = bool(health and health.get("ephemeris_path_set"))

st.title("Calendario mensual de contenido")
st.caption(
    "Eventos generales para Instagram. Ciudad obligatoria. Sin nakṣatra natal. "
    "ChatGPT lee el mes por semanas, con intervalos completos. El CSV sale listo para Metricool."
)
st.caption(api_url())

city_q = st.text_input("Ciudad", value="Madrid")
if st.button("Buscar ciudad"):
    hits = post_json("/v1/muhurta/geocode", {"query": city_q}, timeout=30) or []
    st.session_state.content_geocode = hits

hits = st.session_state.get("content_geocode") or []
if hits:
    labels = [item.get("label") or item.get("city") for item in hits]
    chosen = st.selectbox("Resultado", labels)
    st.session_state.content_location = hits[labels.index(chosen)]

location = st.session_state.get("content_location")
if location:
    st.caption(
        f"{location.get('city')}, {location.get('country')} · "
        f"{location.get('latitude')}, {location.get('longitude')} · {location.get('timezone')}"
    )

col_m, col_y = st.columns(2)
with col_m:
    month_name = st.selectbox("Mes", MONTH_NAMES, index=9)
    month = MONTH_NAMES.index(month_name) + 1
with col_y:
    year = st.number_input("Año", min_value=1900, max_value=2100, value=2026, step=1)

if st.button("Escanear mes", type="primary", disabled=not ephemeris_ok):
    chosen = st.session_state.get("content_location")
    if chosen is None and city_q.strip():
        found = post_json("/v1/muhurta/geocode", {"query": city_q}, timeout=30) or []
        chosen = found[0] if found else None
        st.session_state.content_location = chosen
    if chosen is None:
        st.error("Elige una ciudad antes de escanear.")
    else:
        payload = {
            "year": int(year),
            "month": int(month),
            "language": "es",
            "location": {
                "city": chosen["city"],
                "country": chosen.get("country") or "",
                "latitude": chosen["latitude"],
                "longitude": chosen["longitude"],
                "timezone": chosen["timezone"],
            },
        }
        with st.spinner("Calculando Pañcāṅga, yogas, tránsitos y Ceṣṭā Bala..."):
            fetched = post_json("/v1/content/monthly", payload, timeout=MUHURTA_TIMEOUT)
        if fetched is not None:
            st.session_state.content_result = fetched

result = st.session_state.get("content_result")
if result:
    days = {item["date"]: item for item in result.get("days") or []}
    st.success(f"{result.get('month')} · {((result.get('location') or {}).get('city'))}")
    weeks = calendar.Calendar(firstweekday=0).monthdayscalendar(int(year), int(month))
    header = st.columns(7)
    for index, name in enumerate(["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]):
        header[index].markdown(f"**{name}**")
    colors = {
        "favorable": "🟢",
        "mixed": "🟡",
        "avoid": "🔴",
        "repeat": "🟣",
    }
    for week in weeks:
        cols = st.columns(7)
        for index, day in enumerate(week):
            if day == 0:
                cols[index].write("")
                continue
            key = f"{int(year):04d}-{int(month):02d}-{day:02d}"
            info = days.get(key) or {}
            mark = colors.get(info.get("status") or "mixed", "🟡")
            yogas = ", ".join(item.get("name") or "" for item in (info.get("yogas") or [])[:2])
            cols[index].markdown(f"{mark} **{day}**")
            if yogas:
                cols[index].caption(yogas)

    selected = st.selectbox("Ver día", sorted(days))
    day = days[selected]
    st.subheader(f"{selected} · {day.get('vara_sunrise')} · {day.get('status')}")
    sunrise = str(day.get("sunrise_local") or "—").replace("T", " ")
    st.write("Amanecer:", sunrise)
    for yoga in day.get("yogas") or []:
        st.write(f"- {yoga.get('name')} · {yoga.get('polarity')} · {yoga.get('source')}")
    with st.expander("Intervalos"):
        st.json(day.get("intervals") or [])

    st.divider()
    st.subheader("Eventos del cielo")
    st.json(result.get("sky_events") or [])
    st.subheader("Condiciones planetarias")
    st.json(result.get("planetary_conditions") or [])

    brief = result.get("chatgpt_brief") or {}
    weeks = result.get("chatgpt_weeks") or []
    brief_payload = {
        "chatgpt_prompt": result.get("chatgpt_prompt"),
        **brief,
    }
    st.download_button(
        "Descargar índice del mes para ChatGPT",
        data=json.dumps(brief_payload, ensure_ascii=False, indent=2),
        file_name=f"contenido-{result.get('month')}-indice.json",
        mime="application/json",
    )
    if weeks:
        labels = [
            f"Semana {item.get('week')}: {item.get('start')} → {item.get('end')}"
            for item in weeks
        ]
        chosen_week = st.selectbox("Semana para ChatGPT", labels)
        week = weeks[labels.index(chosen_week)]
        st.download_button(
            "Descargar brief semanal para ChatGPT",
            data=json.dumps(
                {"chatgpt_prompt": result.get("chatgpt_prompt"), **week},
                ensure_ascii=False,
                indent=2,
            ),
            file_name=(
                f"contenido-{result.get('month')}-semana-{week.get('week')}.json"
            ),
            mime="application/json",
        )
    st.download_button(
        "Descargar CSV Metricool",
        data=result.get("metricool_csv") or "",
        file_name=f"metricool-{result.get('month')}.csv",
        mime="text/csv",
    )
    with st.expander("Prompt ChatGPT"):
        st.code(result.get("chatgpt_prompt") or "", language="markdown")
    with st.expander("Huecos Metricool"):
        st.json(result.get("metricool_slots") or [])
