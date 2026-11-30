"""Página de transición de carga para creaciones rápidas con LocalStorage."""

import reflex as rx

from ..components import page_shell
from ..state.dashboard_state import DashboardState


def loading_page() -> rx.Component:
    return rx.box(
        page_shell(
            rx.center(
                rx.vstack(
                    rx.spinner(size="3"),
                    rx.heading("Guardando y preparando evaluación...", size="5"),
                    rx.text("Sincronizando datos con la base de datos central.", color_scheme="gray", size="2"),
                    spacing="4",
                    align="center",
                ),
                width="100%",
                padding_y="120px",
            ),
        ),
        on_mount=DashboardState.commit_pending_eval,
    )
