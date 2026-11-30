"""Wizard de evaluación: contexto IA, pasos 1-2, 3-4, 5-6 y equipo."""

import reflex as rx

from ..components import (
    card,
    dictamen_badge,
    eyebrow,
    foda_badge,
    icon_tile,
    importance_badge,
    level_select,
    page_heading,
    page_shell,
    score_color,
    table_card,
    tip,
)
from ..core.constants import COMPLIANCE_LEVELS, IMPORTANCE_LEVELS, AlcanceAplicado, Foda, Rol
from ..state.evaluation_state import FILTERS, UPLOAD_ID, EvaluationState as S
from ..state.models import (
    DimensionCount,
    EvidenceRow,
    FactorRow,
    ParticipantRow,
    PlanRow,
    SubfactorCard,
    SummaryRow,
)

UPLOAD_ACCEPT = {
    "application/zip": [".zip"],
    "application/pdf": [".pdf"],
    "text/markdown": [".md", ".markdown"],
    "text/csv": [".csv"],
    "text/plain": [".txt", ".rst"],
}


# --- Utilidades visuales ----------------------------------------------------

def _ring(pct, label: rx.Component, size: int = 56, thickness: int = 6,
          track: str = "var(--g-surface-high)", color: str = "var(--g-primary-c)",
          inner: str = "var(--g-card)") -> rx.Component:
    """Anillo de progreso circular (conic-gradient) con contenido centrado."""
    return rx.box(
        rx.box(label, class_name="g-ring-inner", width=f"{size - 2 * thickness}px",
               height=f"{size - 2 * thickness}px", background=inner),
        class_name="g-ring",
        width=f"{size}px",
        height=f"{size}px",
        background=f"conic-gradient({color} calc({pct} * 1%), {track} 0)",
    )


def _bar(pct, width: str = "100%") -> rx.Component:
    return rx.box(
        rx.box(height="100%", width=f"{pct}%", background="var(--g-primary-c)", border_radius="9999px",
               transition="width 240ms cubic-bezier(0.2, 0, 0, 1)"),
        height="6px",
        width=width,
        border_radius="9999px",
        background="var(--g-surface-high)",
        overflow="hidden",
    )


def _dim_color(dimension: rx.Var[str]) -> rx.Var[str]:
    return rx.match(
        dimension,
        ("Tecnológica", "var(--g-primary-c)"),
        ("Organizacional", "var(--g-secondary)"),
        ("Económica", "var(--g-success)"),
        "var(--g-outline)",
    )


def _dim_icon(dimension: rx.Var[str]) -> rx.Component:
    return rx.match(
        dimension,
        ("Tecnológica", rx.icon("cpu", size=18)),
        ("Organizacional", rx.icon("building-2", size=18)),
        ("Económica", rx.icon("trending-up", size=18)),
        rx.icon("layers", size=18),
    )


def _side_item(icon: rx.Component, label, count, active, on_click) -> rx.Component:
    return rx.el.button(
        rx.hstack(icon, rx.text(label, as_="span"), spacing="2", align="center"),
        *([rx.text(count, as_="span", class_name="g-side-count")] if count is not None else []),
        class_name="g-side-item",
        custom_attrs={"data-active": active},
        on_click=on_click,
        type="button",
    )


def _sidebar(*children: rx.Component) -> rx.Component:
    return rx.vstack(*children, spacing="5", flex="0 0 260px", min_width="240px", width="100%",
                     max_width=["100%", "100%", "100%", "280px"])


# --- Cabecera ---------------------------------------------------------------

def _header() -> rx.Component:
    return rx.flex(
        rx.hstack(
            rx.link(
                rx.icon("arrow-left", size=18),
                href="/",
                class_name="g-btn-secondary",
                display="inline-flex",
                align_items="center",
                justify_content="center",
                width="40px",
                height="40px",
                border="1px solid var(--g-outline-variant)",
                border_radius="10px",
                background="var(--g-card)",
                color="var(--g-on-surface)",
                flex_shrink="0",
            ),
            rx.vstack(
                eyebrow("Evaluación FLOSS"),
                rx.heading(S.nombre_software, " ", S.version, as_="h1", class_name="g-headline"),
                rx.text(S.organizacion, class_name="g-body-sm"),
                spacing="0",
            ),
            spacing="4",
            align="center",
        ),
        rx.hstack(
            rx.box(rx.icon("cpu", size=14), S.modo_label, class_name="g-pill g-pill-neutral"),
            rx.box(rx.box(class_name="g-dot"), S.estado_label, class_name="g-pill g-pill-neutral"),
            dictamen_badge(S.dictamen),
            rx.box(rx.icon("user", size=14), "Rol: ", S.my_role, class_name="g-pill g-pill-neutral"),
            spacing="2",
            wrap="wrap",
            align="center",
        ),
        align="center",
        justify="between",
        wrap="wrap",
        gap="4",
        width="100%",
    )


def _task_panel() -> rx.Component:
    return rx.cond(
        S.task_log.length() > 0,
        card(
            rx.hstack(
                rx.cond(S.busy, rx.spinner(size="2"),
                        rx.icon("circle-check", color="var(--g-success)", flex_shrink="0")),
                rx.vstack(rx.foreach(S.task_log, lambda m: rx.text(m, class_name="g-body")), spacing="1"),
                align="start",
                spacing="0",
                class_name="g-gap-3",
            ),
            width="100%",
            padding="16px 20px",
            compact=True,
        ),
    )


def _ai_notice() -> rx.Component:
    return rx.cond(
        S.ai_notice != "",
        rx.callout(S.ai_notice, icon="info", color_scheme="amber", size="1", width="100%"),
    )


# --- Contexto (ingesta + IA) ------------------------------------------------

def _context_tab() -> rx.Component:
    return rx.vstack(
        page_heading(
            "Preparación · opcional",
            "Contexto técnico",
            "Aporte el repositorio y/o documentación del software. GUIOSAD realiza un análisis "
            "estático (licencias, configuración, estructura) y, si Google AI está disponible, "
            "pre-evalúa los subfactores de los factores relevantes con citas verificables. "
            "Sin artefactos o si la IA falla, la evaluación continúa en modo manual sin perder datos.",
        ),
        rx.cond(
            ~S.ai_configured,
            rx.callout("GEMINI_API_KEY no configurada: solo se ejecutará el análisis estático.",
                       icon="triangle-alert", color_scheme="amber", size="1", width="100%"),
        ),
        rx.flex(
            rx.cond(
                S.can_edit_decisor,
                card(
                    rx.vstack(
                        rx.hstack(
                            icon_tile("scan-search", size=40),
                            rx.vstack(
                                rx.text("Artefactos del proyecto", class_name="g-title-lg"),
                                rx.text("Repositorio y documentos para el análisis asistido",
                                        class_name="g-body-sm"),
                                spacing="0",
                            ),
                            spacing="3",
                            align="center",
                        ),
                        rx.vstack(
                            rx.text("Repositorio GitHub/GitLab", class_name="g-label", as_="label"),
                            rx.input(
                                value=S.repo_url_input,
                                on_change=S.set_repo_url_input,
                                placeholder="https://github.com/org/proyecto",
                                width="100%",
                                size="3",
                            ),
                            spacing="1",
                            width="100%",
                            class_name="g-field",
                        ),
                        rx.vstack(
                            rx.text("Documentos (ZIP, PDF, MD, CSV, TXT)", class_name="g-label"),
                            rx.upload(
                                rx.vstack(
                                    icon_tile("upload", size=40, background="var(--g-card)"),
                                    rx.text("Arrastre archivos aquí o haga clic para seleccionarlos",
                                            class_name="g-label"),
                                    rx.text("Hasta 200 MB por archivo", class_name="g-body-sm"),
                                    align="center",
                                    spacing="2",
                                ),
                                id=UPLOAD_ID,
                                accept=UPLOAD_ACCEPT,
                                max_size=200 * 1024 * 1024,
                                multiple=True,
                                class_name="g-dropzone",
                                padding="24px",
                                width="100%",
                                on_drop=S.handle_upload(rx.upload_files(upload_id=UPLOAD_ID)),
                            ),
                            spacing="1",
                            width="100%",
                        ),
                        rx.hstack(
                            rx.foreach(
                                S.pending_uploads,
                                lambda name: rx.box(
                                    rx.icon("file-text", size=14),
                                    name,
                                    rx.icon("x", size=14, cursor="pointer", on_click=S.remove_upload(name)),
                                    class_name="g-pill g-pill-neutral",
                                ),
                            ),
                            wrap="wrap",
                        ),
                        rx.hstack(
                            rx.button(
                                rx.icon("scan-search", size=16),
                                "Analizar y pre-evaluar",
                                on_click=S.start_ingest,
                                loading=S.busy,
                                size="3",
                                class_name="g-btn-primary",
                            ),
                            rx.cond(
                                S.chunk_count > 0,
                                rx.button(
                                    rx.icon("refresh-cw", size=16),
                                    rx.cond(S.embedded_count < S.chunk_count, "Reanudar embeddings y pre-evaluar",
                                            "Re-ejecutar pre-evaluación IA"),
                                    on_click=S.rerun_prefill,
                                    size="3",
                                    class_name="g-btn-secondary",
                                    disabled=S.busy | ~S.ai_configured,
                                ),
                            ),
                            wrap="wrap",
                        ),
                        spacing="4",
                        width="100%",
                    ),
                    flex="1 1 480px",
                ),
            ),
            rx.vstack(
                _task_panel(),
                _ai_notice(),
                rx.cond(
                    S.static_report.length() > 0,
                    card(
                        rx.vstack(
                            rx.hstack(icon_tile("file-search", size=32, icon_size=16),
                                      rx.text("Análisis estático", class_name="g-title-md"),
                                      align="center", spacing="2"),
                            rx.foreach(S.static_report, lambda line: rx.text(line, class_name="g-body")),
                            rx.text(S.embedded_count.to_string() + " de " + S.chunk_count.to_string()
                                    + " fragmentos con embedding para RAG", class_name="g-body-sm"),
                            spacing="2",
                        ),
                        width="100%",
                    ),
                ),
                tip("Modo híbrido",
                    "La IA solo propone puntajes con evidencia citada; usted conserva la decisión final "
                    "en cada subfactor."),
                spacing="3",
                flex="1 1 320px",
            ),
            gap="5",
            wrap="wrap",
            align="start",
            width="100%",
        ),
        width="100%",
        spacing="5",
    )


# --- Pasos 1 y 2 ------------------------------------------------------------

def _scope_control(row: FactorRow) -> rx.Component:
    return rx.cond(
        row.alcance_editable & S.can_edit_decisor,
        rx.box(
            level_select(
                [AlcanceAplicado.INTERNO.value, AlcanceAplicado.EXTERNO.value],
                value=row.alcance,
                on_change=lambda v: S.set_alcance(row.ef_id, v),
                size="1",
            ),
            width="110px",
        ),
        rx.hstack(
            rx.box(class_name="g-dot", background=rx.cond(row.alcance == "Externo", "var(--g-primary-c)",
                                                          "var(--g-secondary)")),
            rx.text(row.alcance, class_name="g-eyebrow-muted", text_transform="none", letter_spacing="0",
                    font_size="13px"),
            spacing="1",
            align="center",
        ),
    )


def _factor_card(row: FactorRow) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.hstack(
                    rx.box(class_name="g-dot", background=_dim_color(row.dimension)),
                    rx.text(row.dimension, class_name="g-eyebrow-muted"),
                    spacing="1",
                    align="center",
                ),
                _scope_control(row),
                justify="between",
                align="center",
                width="100%",
            ),
            rx.text(row.nombre, class_name="g-title-md"),
            rx.hstack(
                rx.text("Imp. sugerida (IS)", class_name="g-body-sm"),
                importance_badge(row.is_label),
                justify="between",
                align="center",
                width="100%",
            ),
            spacing="2",
            width="100%",
        ),
        rx.vstack(
            rx.text("Importancia para su organización (ID)", class_name="g-body-sm"),
            level_select(
                IMPORTANCE_LEVELS,
                value=row.decisor_label,
                on_change=lambda v: S.set_decisor(row.ef_id, v),
                disabled=~S.can_edit_decisor,
            ),
            rx.hstack(
                rx.text("Imp. relativa (IR)", class_name="g-body-sm"),
                rx.hstack(
                    importance_badge(row.ir_label),
                    rx.cond(~row.relevante, rx.badge("Excluido", color_scheme="gray", variant="outline")),
                    spacing="1",
                ),
                justify="between",
                align="center",
                width="100%",
            ),
            spacing="2",
            width="100%",
            padding_top="12px",
            border_top="1px solid var(--g-outline-variant)",
        ),
        class_name="g-factor",
        custom_attrs={
            "data-highlight": row.ir_label == IMPORTANCE_LEVELS[-1],
            "data-muted": ~row.relevante,
        },
    )


def _dim_item(d: DimensionCount) -> rx.Component:
    return _side_item(_dim_icon(d.nombre), d.nombre, d.count, S.factor_dim == d.nombre,
                      S.set_factor_dim(d.nombre))


def _relevance_tab() -> rx.Component:
    return rx.flex(
        _sidebar(
            rx.vstack(
                eyebrow("Categorías", muted=True, padding_x="8px"),
                _side_item(rx.icon("layers", size=18), "Todos los factores", S.factors.length(),
                           S.factor_dim == "", S.set_factor_dim("")),
                rx.foreach(S.dimension_counts, _dim_item),
                spacing="1",
                width="100%",
            ),
            tip("Consejo de evaluación",
                "Solo el factor Soporte permite elegir alcance Interno (equipo propio) o Externo "
                "(comunidad/proveedores). Los factores con IR «Irrelevante» se excluyen del análisis."),
        ),
        rx.vstack(
            page_heading(
                "Pasos 1 y 2",
                "Selecciona y prioriza tus factores",
                "Asigne la importancia que cada factor tiene para su organización (ID). La importancia "
                "relativa se obtiene con la matriz cartesiana IR = M(ID, IS), donde IS es la importancia "
                "sugerida calibrada con la literatura.",
                rx.vstack(
                    rx.text(
                        rx.text.span(S.relevantes.to_string(), class_name="g-label"),
                        " de ", S.factors.length().to_string(), " relevantes",
                        class_name="g-body-sm g-num",
                    ),
                    _bar(S.relevant_pct, width="160px"),
                    spacing="1",
                    align="end",
                ),
            ),
            rx.grid(
                rx.foreach(S.visible_factors, _factor_card),
                columns=rx.breakpoints(initial="1", sm="2", xl="3"),
                gap="4",
                width="100%",
                align_items="stretch",
            ),
            spacing="5",
            flex="1 1 600px",
            min_width="0",
        ),
        gap="6",
        wrap="wrap",
        align="start",
        width="100%",
    )


# --- Pasos 3 y 4 (vista continua + HITL) -----------------------------------

def _evidence(e: EvidenceRow) -> rx.Component:
    return rx.vstack(
        rx.text(rx.code(e.archivo), " · ", e.ubicacion, class_name="g-body-sm"),
        rx.box(
            rx.text(e.fragmento, size="1", white_space="pre-wrap", font_family="var(--code-font-family)"),
            padding="10px 12px",
            background="var(--g-surface-low)",
            border="1px solid var(--g-outline-variant)",
            border_radius="10px",
            width="100%",
            overflow_x="auto",
        ),
        spacing="1",
        width="100%",
    )


def _ai_panel(card_: SubfactorCard) -> rx.Component:
    return rx.cond(
        card_.score_ia > 0,
        rx.vstack(
            rx.hstack(
                rx.badge(rx.icon("sparkles", size=12), "IA: ", card_.score_ia_label,
                         color_scheme=score_color(card_.score_ia), variant="soft", radius="full"),
                rx.badge("Confianza ", card_.confianza_pct, radius="full",
                         color_scheme=rx.cond(card_.baja_confianza, "orange", "gray"), variant="outline"),
                rx.cond(card_.revision_prioritaria,
                        rx.badge(rx.icon("flag", size=12), "Revisión prioritaria", color_scheme="orange",
                                 radius="full")),
                wrap="wrap",
                spacing="0",
                class_name="g-gap-3",
            ),
            rx.accordion.root(
                rx.accordion.item(
                    header=rx.text("Ver justificación y evidencia (", card_.evidencias.length().to_string(), ")",
                                   class_name="g-label", color="var(--g-primary-c)"),
                    content=rx.vstack(
                        rx.text(card_.justificacion, class_name="g-body-sm"),
                        rx.foreach(card_.evidencias, _evidence),
                        spacing="2",
                        width="100%",
                    ),
                    value="ev",
                ),
                collapsible=True,
                type="single",
                variant="ghost",
                width="100%",
            ),
            spacing="2",
            width="100%",
        ),
    )


def _subfactor_row(card_: SubfactorCard) -> rx.Component:
    return rx.fragment(
        rx.cond(
            card_.show_header,
            rx.flex(
                rx.hstack(
                    icon_tile("layers", size=32, icon_size=16),
                    rx.vstack(
                        rx.text(card_.factor, class_name="g-title-md"),
                        rx.text(card_.dimension, class_name="g-eyebrow-muted"),
                        spacing="0",
                    ),
                    spacing="3",
                    align="center",
                ),
                rx.hstack(
                    rx.text("PM", class_name="g-eyebrow-muted"),
                    rx.text(card_.factor_pm, class_name="g-title-md g-num"),
                    spacing="2",
                    align="center",
                ),
                justify="between",
                align="center",
                width="100%",
                class_name="g-group-head",
            ),
        ),
        rx.flex(
            rx.vstack(
                rx.hstack(
                    rx.text(card_.codigo, class_name="g-eyebrow-muted g-num"),
                    rx.cond(card_.validado, rx.badge(rx.icon("user-check", size=12), "Validado",
                                                     color_scheme="green", size="1", radius="full")),
                    spacing="2",
                    align="center",
                ),
                rx.text(card_.afirmacion, class_name="g-body", font_size="15px", line_height="22px"),
                rx.cond(card_.guia != "", rx.text(card_.guia, class_name="g-body-sm")),
                _ai_panel(card_),
                spacing="2",
                flex="1 1 360px",
                min_width="0",
            ),
            rx.vstack(
                rx.text("Valoración", class_name="g-eyebrow-muted"),
                rx.select(
                    COMPLIANCE_LEVELS,
                    value=card_.score_label,
                    placeholder="Sin evaluar",
                    on_change=lambda v: S.set_score(card_.es_id, v),
                    disabled=~S.can_edit_scores,
                    width="100%",
                ),
                rx.text_area(
                    default_value=card_.observacion,
                    placeholder="Observación (opcional)",
                    on_blur=lambda v: S.set_observation(card_.es_id, v),
                    disabled=~S.can_edit_scores,
                    rows="2",
                    width="100%",
                ),
                spacing="2",
                flex="0 1 280px",
                min_width="220px",
                class_name="g-field",
            ),
            gap="5",
            wrap="wrap",
            width="100%",
            class_name="g-row",
            key=card_.es_id,
        ),
    )


def _progress_pill() -> rx.Component:
    label = S.scored_count.to_string() + " de " + S.total_count.to_string() + " evaluados"
    return rx.cond(
        (S.total_count > 0) & (S.scored_count == S.total_count),
        rx.box(rx.icon("check", size=16), label, class_name="g-pill g-pill-success g-num"),
        rx.box(rx.icon("clock", size=16), label, class_name="g-pill g-pill-neutral g-num"),
    )


def _filter_item(f: str) -> rx.Component:
    icon = {"Todos": "list", "Baja confianza IA": "sparkles"}.get(f, "circle-dashed")
    return _side_item(rx.icon(icon, size=18), f, None, S.filtro == f, S.set_filtro(f))


def _weighting_tab() -> rx.Component:
    return rx.vstack(
        page_heading(
            "Pasos 3 y 4",
            "Evalúa los subfactores",
            "Valore el cumplimiento de cada subfactor de los factores relevantes. Cada cambio se guarda "
            "automáticamente. Las propuestas de la IA muestran su confianza y el fragmento exacto citado; "
            "usted decide el puntaje final.",
            _progress_pill(),
        ),
        rx.cond(
            S.total_count > 0,
            rx.flex(
                _sidebar(
                    card(
                        rx.hstack(
                            rx.vstack(
                                eyebrow("Progreso", muted=True),
                                rx.hstack(
                                    rx.text(S.scored_count.to_string(), class_name="g-headline g-num"),
                                    rx.text("/", S.total_count.to_string(), class_name="g-body-sm g-num"),
                                    spacing="1",
                                    align="baseline",
                                ),
                                spacing="1",
                            ),
                            _ring(S.progress_pct,
                                  rx.text(S.progress_pct.to_string() + "%", class_name="g-eyebrow-muted g-num",
                                          color="var(--g-on-surface)", letter_spacing="0")),
                            justify="between",
                            align="center",
                            width="100%",
                        ),
                        width="100%",
                    ),
                    rx.vstack(
                        eyebrow("Filtrar criterios", muted=True, padding_x="8px"),
                        *[_filter_item(f) for f in FILTERS],
                        spacing="1",
                        width="100%",
                    ),
                    rx.cond(
                        S.can_edit_scores & (S.modo == "hibrido_ia"),
                        rx.button(rx.icon("check-check", size=16), "Validar propuestas con evidencia",
                                  size="1", width="100%", class_name="g-btn-secondary",
                                  on_click=S.accept_all_ai),
                    ),
                    tip("Consejo de evaluación",
                        "Use «Desconozco» solo cuando no exista evidencia; esos criterios quedan marcados "
                        "como pendientes de revisión."),
                ),
                rx.box(
                    rx.flex(
                        rx.text("Criterio de evaluación", class_name="g-eyebrow-muted"),
                        rx.text("Valoración", class_name="g-eyebrow-muted", display=["none", "none", "block"]),
                        justify="between",
                        class_name="g-panel-head",
                    ),
                    rx.foreach(S.visible_subfactors, _subfactor_row),
                    rx.cond(
                        S.visible_subfactors.length() == 0,
                        rx.box(rx.text("No hay subfactores para este filtro.", class_name="g-body-sm"),
                               padding="24px"),
                    ),
                    class_name="g-panel",
                    flex="1 1 600px",
                    min_width="0",
                ),
                column_gap="48px",
                row_gap="24px",
                wrap="wrap",
                align="start",
                width="100%",
            ),
            rx.callout("No hay factores relevantes. Ajuste la importancia del decisor en los pasos 1 y 2.",
                       icon="info", width="100%"),
        ),
        width="100%",
        spacing="6",
    )


# --- Pasos 5 y 6 ------------------------------------------------------------

def _summary_row(row: SummaryRow) -> rx.Component:
    return rx.table.row(
        rx.table.row_header_cell(
            rx.vstack(rx.text(row.nombre, class_name="g-title-md"),
                      rx.text(row.dimension, class_name="g-body-sm"), spacing="0")
        ),
        rx.table.cell(importance_badge(row.ir_label)),
        rx.table.cell(rx.text(row.pm, class_name="g-label g-num")),
        rx.table.cell(rx.text(row.alcance, class_name="g-body")),
        rx.table.cell(
            rx.match(
                row.status,
                ("evaluated", foda_badge(row.foda)),
                ("pending", rx.badge("Pendiente", color_scheme="amber", variant="soft")),
                rx.badge("Excluido", color_scheme="gray", variant="outline"),
            )
        ),
        opacity=rx.cond(row.status == "irrelevant", "0.55", "1"),
        align="center",
    )


_FODA_STYLE = {
    Foda.FORTALEZA.value: ("g-foda-f", "check", "var(--g-success)"),
    Foda.OPORTUNIDAD.value: ("g-foda-o", "trending-up", "var(--g-primary-c)"),
    Foda.DEBILIDAD.value: ("g-foda-d", "triangle-alert", "var(--g-on-warning-c)"),
    Foda.AMENAZA.value: ("g-foda-a", "circle-alert", "var(--g-error)"),
}


def _foda_quadrant(tipo: str) -> rx.Component:
    cls, icon, color = _FODA_STYLE[tipo]
    titles = {Foda.FORTALEZA.value: "Fortalezas", Foda.OPORTUNIDAD.value: "Oportunidades",
              Foda.DEBILIDAD.value: "Debilidades", Foda.AMENAZA.value: "Amenazas"}
    return rx.box(
        rx.hstack(
            rx.hstack(
                rx.box(rx.icon(icon, size=16), class_name="g-foda-icon", color=color,
                       border=f"1px solid color-mix(in srgb, {color} 20%, transparent)"),
                rx.text(titles[tipo], class_name="g-title-md"),
                spacing="2",
                align="center",
            ),
            rx.foreach(S.foda_counts, lambda c: rx.cond(
                c.foda == tipo, rx.text(c.count.to_string(), class_name="g-label g-num",
                                        color="var(--g-on-variant)"))),
            justify="between",
            align="center",
            width="100%",
        ),
        rx.vstack(
            rx.foreach(
                S.summary,
                lambda r: rx.cond(
                    (r.status == "evaluated") & (r.foda == tipo),
                    rx.text("• ", r.nombre, rx.text.span(" · PM ", r.pm, class_name="g-num", opacity="0.75"),
                            class_name="g-body-sm"),
                ),
            ),
            spacing="2",
            width="100%",
        ),
        class_name=f"g-foda {cls}",
    )


def _metric_card(label: str, icon: str, value: rx.Component, foot: rx.Component) -> rx.Component:
    return card(
        rx.hstack(
            rx.text(label, class_name="g-body-sm"),
            icon_tile(icon, size=32, icon_size=16),
            justify="between",
            align="start",
            width="100%",
        ),
        value,
        foot,
        width="100%",
        compact=True,
    )


def _plan_row(p: PlanRow) -> rx.Component:
    return rx.table.row(
        rx.table.cell(rx.text(p.factor, class_name="g-title-md")),
        rx.table.cell(foda_badge(p.tipo_foda)),
        rx.table.cell(rx.text(p.accion, class_name="g-body")),
        rx.table.cell(rx.badge(p.prioridad, color_scheme=rx.match(p.prioridad, ("Alta", "red"), ("Media", "amber"),
                                                                    "gray"))),
        align="center",
    )


def _verdict_card() -> rx.Component:
    letter = rx.cond(S.dictamen != "", S.dictamen,
                     rx.cond(S.dictamen_provisional != "", S.dictamen_provisional, "—"))
    return rx.flex(
        rx.vstack(
            rx.box(
                rx.icon("sparkles", size=14),
                rx.cond(S.dictamen != "", "Dictamen tipo " + S.dictamen + " · " + S.dictamen_codigo,
                        "Dictamen pendiente"),
                class_name="g-pill",
                background="rgba(255,255,255,0.1)",
                border="1px solid rgba(255,255,255,0.15)",
                color="var(--g-on-navy-muted)",
                text_transform="uppercase",
                font_size="11px",
                letter_spacing="0.75px",
                white_space="normal",
                text_align="center",
            ),
            rx.vstack(
                _ring(S.progress_pct,
                      rx.text(letter, class_name="g-display", color="var(--g-on-navy)"),
                      size=128, thickness=8, track="rgba(255,255,255,0.14)", color="#628AFF",
                      inner="var(--g-brand-navy)"),
                rx.text("Avance de ponderación: ", S.progress_pct.to_string(), "%",
                        class_name="g-eyebrow-muted", color="var(--g-on-navy-muted)", letter_spacing="0",
                        text_transform="none"),
                spacing="2",
                align="center",
            ),
            rx.cond(
                S.dictamen != "",
                rx.text(S.dictamen_texto, class_name="g-body-sm", color="var(--g-on-navy-muted)"),
                rx.vstack(
                    rx.text(S.pendientes.to_string() + " factor(es) relevante(s) pendientes de evaluar.",
                            class_name="g-title-md", color="var(--g-on-navy)"),
                    rx.cond(S.dictamen_provisional != "",
                            rx.text("Dictamen provisional: Tipo ", S.dictamen_provisional, ".",
                                    class_name="g-body-sm", color="var(--g-on-navy-muted)")),
                    spacing="1",
                    align="center",
                ),
            ),
            spacing="4",
            align="center",
            text_align="center",
            width="100%",
        ),
        rx.vstack(
            rx.cond(
                (S.dictamen != "") & (S.my_role == Rol.DECISOR.value),
                rx.button(rx.icon("sparkles", size=16), "Generar dictamen ejecutivo",
                          on_click=S.generate_executive_verdict, loading=S.busy, size="3", width="100%",
                          class_name="g-btn-primary"),
            ),
            rx.cond(
                (S.dictamen != "") & S.can_edit_decisor,
                rx.button(rx.icon("lock", size=16), "Finalizar evaluación", on_click=S.finalize, size="3",
                          width="100%", class_name="g-btn-light"),
            ),
            rx.cond(
                S.is_final & (S.my_role == Rol.DECISOR.value),
                rx.button(rx.icon("lock-open", size=16), "Reabrir", on_click=S.reopen, size="3", width="100%",
                          class_name="g-btn-on-navy"),
            ),
            spacing="2",
            width="100%",
        ),
        rx.hstack(
            rx.icon("shield-check", size=14),
            rx.text("Informe generado con metodología GUIOS", font_size="11px"),
            spacing="0",
            align="center",
            justify="center",
            color="var(--g-on-navy-muted)",
            width="100%",
            class_name="g-gap-3",
        ),
        direction="column",
        justify="between",
        gap="5",
        padding="32px",
        border_radius="24px",
        box_shadow="var(--g-shadow-float)",
        class_name="g-navy",
        flex="1 1 300px",
        min_width="280px",
    )


def _verdict_tab() -> rx.Component:
    return rx.vstack(
        page_heading(
            "Pasos 5 y 6",
            "Recomendación de adopción",
            "Con PM ≥ 3.0 un factor interno es Fortaleza (si no, Debilidad) y uno externo es Oportunidad "
            "(si no, Amenaza). El dictamen base A/B/C se calcula de forma determinista; la IA solo redacta "
            "la justificación y el plan de mitigación.",
        ),
        rx.flex(
            rx.vstack(
                _metric_card(
                    "Factores relevantes", "bar-chart-3",
                    rx.text(S.relevantes.to_string(), class_name="g-headline g-num", font_size="32px",
                            line_height="40px"),
                    rx.text("de ", S.factors.length().to_string(), " factores del catálogo",
                            class_name="g-body-sm"),
                ),
                _metric_card(
                    "Avance de ponderación", "gauge",
                    rx.text(S.progress_pct.to_string() + "%", class_name="g-headline g-num",
                            color="var(--g-primary-c)"),
                    rx.vstack(
                        _bar(S.progress_pct),
                        rx.text(S.scored_count.to_string() + " de " + S.total_count.to_string()
                                + " subfactores", class_name="g-body-sm"),
                        spacing="2",
                        width="100%",
                    ),
                ),
                _metric_card(
                    "Pendientes de evaluar", "hourglass",
                    rx.text(S.pendientes.to_string(), class_name="g-headline g-num"),
                    rx.text("factores relevantes sin PM", class_name="g-body-sm"),
                ),
                spacing="4",
                flex="1 1 220px",
                min_width="220px",
                max_width=["100%", "100%", "100%", "280px"],
            ),
            rx.vstack(
                rx.hstack(
                    rx.vstack(eyebrow("Matriz estratégica", muted=True),
                              rx.text("Análisis FODA", class_name="g-title-lg"), spacing="1"),
                    justify="between",
                    align="end",
                    width="100%",
                ),
                rx.grid(
                    *[_foda_quadrant(t) for t in _FODA_STYLE],
                    columns=rx.breakpoints(initial="1", sm="2"),
                    spacing="4",
                    width="100%",
                    flex="1",
                ),
                spacing="4",
                flex="2 1 420px",
                min_width="0",
            ),
            _verdict_card(),
            column_gap="38px",
            row_gap="14px",
            wrap="wrap",
            align="stretch",
            width="100%",
        ),
        _task_panel(),
        rx.vstack(
            rx.vstack(eyebrow("Detalle", muted=True),
                      rx.text("Resultado por factor", class_name="g-title-lg"), spacing="1"),
            table_card(
                rx.table.root(
                    rx.table.header(rx.table.row(*[rx.table.column_header_cell(h) for h in
                                                   ("Factor", "IR", "PM", "Alcance", "FODA")])),
                    rx.table.body(rx.foreach(S.summary, _summary_row)),
                    width="100%",
                )
            ),
            spacing="3",
            width="100%",
        ),
        rx.cond(
            S.resumen_ejecutivo != "",
            card(
                rx.vstack(
                    rx.flex(
                        rx.hstack(icon_tile("sparkles", size=36, icon_size=18),
                                  rx.text("Dictamen ejecutivo", class_name="g-title-lg"),
                                  spacing="3", align="center"),
                        rx.text(S.modelo_utilizado, " · ", S.fecha_recomendacion, class_name="g-body-sm"),
                        justify="between",
                        align="center",
                        wrap="wrap",
                        gap="2",
                        width="100%",
                    ),
                    rx.box(rx.markdown(S.resumen_ejecutivo), class_name="g-body", width="100%"),
                    rx.cond(
                        S.plan_accion.length() > 0,
                        rx.vstack(
                            rx.text("Plan de acción FODA", class_name="g-title-md"),
                            table_card(
                                rx.table.root(
                                    rx.table.header(rx.table.row(*[rx.table.column_header_cell(h) for h in
                                                                   ("Factor", "Tipo", "Acción", "Prioridad")])),
                                    rx.table.body(rx.foreach(S.plan_accion, _plan_row)),
                                    width="100%",
                                )
                            ),
                            width="100%",
                        ),
                    ),
                    spacing="4",
                    width="100%",
                ),
                width="100%",
            ),
        ),
        width="100%",
        spacing="7",  # más separación entre las secciones del paso 5 y 6
    )


# --- Equipo -----------------------------------------------------------------

def _participant(p: ParticipantRow) -> rx.Component:
    return rx.table.row(
        rx.table.cell(rx.text(p.nombre, class_name="g-title-md")),
        rx.table.cell(rx.text(p.email, class_name="g-body")),
        rx.table.cell(rx.badge(p.rol, radius="full", variant="soft")),
        align="center",
    )


def _team_tab() -> rx.Component:
    return rx.vstack(
        page_heading(
            "Colaboración",
            "Equipo de evaluación",
            "Invite a otros usuarios registrados. Los decisores editan todo el flujo; los evaluadores "
            "solo puntúan subfactores y registran observaciones.",
        ),
        rx.cond(
            S.my_role == Rol.DECISOR.value,
            card(
                rx.form(
                    rx.flex(
                        rx.input(name="email", type="email", placeholder="correo@organizacion.org", required=True,
                                 size="3", flex="1 1 240px", class_name="g-field"),
                        rx.select([Rol.EVALUADOR.value, Rol.DECISOR.value], name="rol",
                                  default_value=Rol.EVALUADOR.value, size="3"),
                        rx.button(rx.icon("user-plus", size=16), "Invitar", type="submit", size="3",
                                  class_name="g-btn-primary"),
                        gap="3",
                        wrap="wrap",
                        width="100%",
                    ),
                    on_submit=S.invite,
                    reset_on_submit=True,
                    width="100%",
                ),
                width="100%",
            ),
        ),
        table_card(
            rx.table.root(
                rx.table.header(rx.table.row(*[rx.table.column_header_cell(h) for h in ("Nombre", "Correo", "Rol")])),
                rx.table.body(rx.foreach(S.participants, _participant)),
                width="100%",
            )
        ),
        width="100%",
        spacing="5",
    )


# (clave, marcador del paso, antetítulo, etiqueta, vista)
TABS = [
    ("contexto", rx.icon("scan-search", size=14), "Preparación", "Contexto IA", _context_tab),
    ("relevancia", "1", "Pasos 1 y 2", "Selección de factores", _relevance_tab),
    ("ponderacion", "2", "Pasos 3 y 4", "Evaluación", _weighting_tab),
    ("dictamen", "3", "Pasos 5 y 6", "Recomendación", _verdict_tab),
    ("equipo", rx.icon("users", size=14), "Colaboración", "Equipo", _team_tab),
]


def _step_trigger(key: str, marker, kicker: str, label: str) -> rx.Component:
    return rx.tabs.trigger(
        rx.hstack(
            rx.box(marker, class_name="g-step-num"),
            rx.vstack(
                rx.text(kicker, class_name="g-step-kicker", as_="span"),
                rx.text(label, class_name="g-step-label", as_="span"),
                spacing="0",
                align="start",
            ),
            spacing="2",
            align="center",
        ),
        value=key,
        class_name="g-step",
    )


def _stepper() -> rx.Component:
    items: list[rx.Component] = []
    for i, (key, marker, kicker, label, _) in enumerate(TABS):
        if i:
            items.append(rx.box(class_name="g-step-sep", display=["none", "none", "block"]))
        items.append(_step_trigger(key, marker, kicker, label))
    return rx.tabs.list(*items, class_name="g-stepper", aria_label="Pasos de evaluación")


def evaluation_page() -> rx.Component:
    return page_shell(
        rx.cond(
            S.not_found,
            rx.callout("Evaluación no encontrada o sin acceso.", icon="triangle-alert", color_scheme="red"),
            rx.vstack(
                _header(),
                rx.tabs.root(
                    _stepper(),
                    *[rx.tabs.content(view(), value=key, padding_top="28px") for key, *_, view in TABS],
                    default_value="relevancia",
                    width="100%",
                ),
                width="100%",
                spacing="5",
            ),
        )
    )
