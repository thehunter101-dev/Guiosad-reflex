"""Panel principal: «Mis evaluaciones»."""

import reflex as rx

from ..components import card, dictamen_badge, icon_tile, page_heading, page_shell, table_card
from ..state.dashboard_state import DashboardState
from ..state.models import EvaluationCard


def _field(label: str, name: str, placeholder: str = "", **props) -> rx.Component:
    return rx.vstack(
        rx.text(label, class_name="g-label", as_="label"),
        rx.input(name=name, placeholder=placeholder, width="100%", size="3", **props),
        spacing="1",
        width="100%",
        class_name="g-field",
    )


def _create_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(rx.button(rx.icon("plus", size=16), "Nueva evaluación", size="3",
                                    class_name="g-btn-primary")),
        rx.dialog.content(
            rx.dialog.title("Nueva evaluación", class_name="g-title-lg"),
            rx.dialog.description(
                "El repositorio es opcional: sin artefactos la evaluación se realiza en modo manual.",
                size="2",
            ),
            rx.form(
                rx.vstack(
                    rx.input(type="hidden", name="idempotency_key", value=""),
                    _field("Software *", "nombre_software", "p. ej. Moodle", required=True),
                    _field("Versión", "version", "p. ej. 4.4"),
                    _field("Repositorio GitHub/GitLab", "url_repositorio", "https://github.com/org/proyecto"),
                    _field("Organización", "organizacion"),
                    rx.cond(
                        DashboardState.form_error != "",
                        rx.callout(DashboardState.form_error, icon="triangle-alert", color_scheme="red", size="1"),
                    ),
                    rx.flex(
                        rx.dialog.close(rx.button("Cancelar", type="button", size="3", class_name="g-btn-secondary", disabled=DashboardState.busy)),
                        rx.button("Crear", rx.icon("arrow-right", size=16), type="submit", size="3",
                                  class_name="g-btn-primary", loading=DashboardState.busy, disabled=DashboardState.busy),
                        spacing="3",
                        justify="end",
                        width="100%",
                    ),
                    spacing="4",
                    margin_top="16px",
                ),
                on_submit=[
                    rx.call_script("""
                        const inputs = document.querySelectorAll('input[name="idempotency_key"]');
                        const k = inputs[inputs.length - 1];
                        if (k && !k.value) {
                            k.value = crypto.randomUUID ? crypto.randomUUID() : Math.random().toString(36).substring(2);
                        }
                    """),
                    DashboardState.create,
                ],
                reset_on_submit=False,
            ),
        ),
        open=DashboardState.create_open,
        on_open_change=DashboardState.set_create_open,
    )


def _row(e: EvaluationCard) -> rx.Component:
    return rx.table.row(
        rx.table.row_header_cell(
            rx.link(
                rx.hstack(
                    icon_tile("package", size=36, icon_size=18),
                    rx.vstack(
                        rx.text(e.nombre, " ", e.version, class_name="g-title-md"),
                        rx.text(e.organizacion, class_name="g-body-sm"),
                        spacing="0",
                    ),
                    spacing="3",
                    align="center",
                ),
                href="/evaluacion?id=" + e.id.to_string(),
                underline="none",
            )
        ),
        rx.table.cell(rx.badge(e.modo, variant="soft", color_scheme="gray", radius="full")),
        rx.table.cell(rx.hstack(rx.box(class_name="g-dot"), rx.text(e.estado_label, class_name="g-body"),
                                align="center", spacing="2")),
        rx.table.cell(dictamen_badge(e.dictamen)),
        rx.table.cell(rx.text(e.actualizado, class_name="g-body-sm g-num")),
        rx.table.cell(
            rx.cond(
                e.puede_borrar,
                rx.alert_dialog.root(
                    rx.alert_dialog.trigger(
                        rx.icon_button(rx.icon("trash-2", size=14), variant="ghost", color_scheme="red")
                    ),
                    rx.alert_dialog.content(
                        rx.alert_dialog.title("Eliminar evaluación"),
                        rx.alert_dialog.description("Se eliminarán todos sus datos, evidencias y dictámenes."),
                        rx.flex(
                            rx.alert_dialog.cancel(rx.button("Cancelar", variant="soft", color_scheme="gray")),
                            rx.alert_dialog.action(
                                rx.button("Eliminar", color_scheme="red", on_click=DashboardState.delete(e.id))
                            ),
                            spacing="3",
                            justify="end",
                            margin_top="16px",
                        ),
                    ),
                ),
            )
        ),
        align="center",
    )


def dashboard_page() -> rx.Component:
    return page_shell(
        page_heading(
            "Panel de evaluaciones",
            "Mis evaluaciones",
            "Evalúa, pondera y obtén una recomendación de adopción para cada solución FLOSS.",
            _create_dialog(),
        ),
        rx.cond(
            DashboardState.evaluations.length() > 0,
            table_card(
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            *[rx.table.column_header_cell(h) for h in
                              ("Software", "Modo", "Estado", "Dictamen", "Actualizado", "")]
                        )
                    ),
                    rx.table.body(rx.foreach(DashboardState.evaluations, _row)),
                    width="100%",
                    size="3",
                )
            ),
            card(
                rx.vstack(
                    icon_tile("clipboard-list", size=48, icon_size=24),
                    rx.text("Aún no hay evaluaciones", class_name="g-title-lg"),
                    rx.text("Cree una para comenzar el flujo GUIOS de 6 pasos.", class_name="g-body-sm"),
                    align="center",
                    spacing="2",
                    padding_y="32px",
                ),
                width="100%",
            ),
        ),
    )
