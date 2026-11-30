"""Gestor de usuarios (solo administradores)."""

import reflex as rx

from ..components import page_shell, step_intro, table_card
from ..state.user_state import ROLES, UserState as S
from ..state.models import UserRow


def _toggle(active, on_click) -> rx.Component:
    return rx.switch(checked=active, on_change=lambda _v: on_click)


def _labeled(label: str, control: rx.Component) -> rx.Component:
    return rx.vstack(rx.text(label, size="2", weight="medium"), control, spacing="1", width="100%")


def _form_error() -> rx.Component:
    return rx.cond(S.form_error != "", rx.callout(S.form_error, icon="triangle-alert", color_scheme="red", size="1"))


def _user_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(rx.cond(S.user_edit.id > 0, "Editar usuario", "Nuevo usuario")),
            rx.form(
                rx.vstack(
                    _labeled("Nombre completo", rx.input(name="nombre", default_value=S.user_edit.nombre, required=True)),
                    _labeled("Correo electrónico", rx.input(name="email", type="email", default_value=S.user_edit.email, required=True)),
                    _labeled("Organización", rx.input(name="organizacion", default_value=S.user_edit.organizacion)),
                    _labeled("Rol", rx.select(ROLES, name="rol", default_value=S.user_edit.rol)),
                    _labeled("Contraseña nueva (dejar en blanco para no cambiar)",
                             rx.input(name="password", type="password", placeholder="Mínimo 8 caracteres")),
                    _form_error(),
                    rx.flex(
                        rx.dialog.close(rx.button("Cancelar", variant="soft", color_scheme="gray", type="button")),
                        rx.button("Guardar", type="submit"),
                        spacing="3",
                        justify="end",
                        width="100%",
                    ),
                    spacing="3",
                ),
                on_submit=S.save_user,
                reset_on_submit=False,
                key=S.user_edit.id,
            ),
            max_width="480px",
        ),
        open=S.user_dialog,
        on_open_change=S.set_user_dialog,
    )


def _user_row(u: UserRow) -> rx.Component:
    return rx.table.row(
        rx.table.row_header_cell(u.nombre),
        rx.table.cell(u.email),
        rx.table.cell(u.organizacion),
        rx.table.cell(rx.badge(u.rol, variant="soft")),
        rx.table.cell(u.creado),
        rx.table.cell(_toggle(u.activo, S.toggle_user(u.id))),
        rx.table.cell(
            rx.icon_button(rx.icon("pencil", size=14), size="1", variant="ghost", on_click=S.open_user(u.id))
        ),
        align="center",
    )


def user_management_page() -> rx.Component:
    return page_shell(
        step_intro(
            "Gestión de Usuarios",
            "Administre las cuentas de usuario, sus roles (admin, decisor, evaluador), corrija nombres y correos o restablezca contraseñas.",
            eyebrow_text="Administración",
        ),
        rx.hstack(
            rx.text("Lista de usuarios registrados", class_name="g-title-lg"),
            rx.spacer(),
            rx.button(rx.icon("plus", size=14), "Nuevo usuario", size="2", class_name="g-btn-secondary",
                      on_click=S.open_user(0)),
            width="100%",
        ),
        table_card(
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        *[rx.table.column_header_cell(h) for h in ("Nombre", "Correo", "Organización", "Rol", "Creado", "Activo", "")]
                    )
                ),
                rx.table.body(rx.foreach(S.users, _user_row)),
                width="100%",
                size="1",
            )
        ),
        _user_dialog(),
    )
