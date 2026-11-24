"""Login y registro."""

import reflex as rx

from ..components import auth_shell
from ..state.auth_state import AuthState


def _error() -> rx.Component:
    return rx.cond(
        AuthState.auth_error != "",
        rx.callout(AuthState.auth_error, icon="triangle-alert", color_scheme="red", size="1"),
    )


def _field(label: str, name: str, type_: str = "text", **props) -> rx.Component:
    return rx.vstack(
        rx.text(label, class_name="g-label", as_="label"),
        rx.input(name=name, type=type_, width="100%", size="3", **props),
        spacing="1",
        width="100%",
        class_name="g-field",
    )


def _submit(label: str) -> rx.Component:
    return rx.button(
        label,
        rx.icon("arrow-right", size=18),
        type="submit",
        width="100%",
        size="3",
        class_name="g-btn-primary",
    )


def _switch(prompt: str, label: str, href: str) -> rx.Component:
    return rx.text(
        prompt, " ",
        rx.link(label, href=href, class_name="g-link"),
        class_name="g-body-sm",
        text_align="center",
        width="100%",
    )


def login_page() -> rx.Component:
    return auth_shell(
        "Iniciar Sesión",
        "Accede a tu espacio de evaluación FLOSS",
        rx.form(
            rx.vstack(
                _error(),
                _field("Correo electrónico", "email", "email", required=True, auto_complete="email",
                       placeholder="usuario@dominio.com"),
                _field("Contraseña", "password", "password", required=True,
                       auto_complete="current-password", placeholder="Tu contraseña"),
                _submit("Iniciar Sesión"),
                _switch("¿No tienes cuenta?", "Regístrate aquí", "/registro"),
                spacing="5",
                width="100%",
            ),
            on_submit=AuthState.login,
            reset_on_submit=False,
            width="100%",
        ),
    )


def register_page() -> rx.Component:
    return auth_shell(
        "Crear cuenta",
        "El primer usuario registrado será administrador.",
        rx.form(
            rx.vstack(
                _error(),
                _field("Nombre completo", "nombre", required=True, placeholder="Nombre y apellido"),
                _field("Correo electrónico", "email", "email", required=True, placeholder="usuario@dominio.com"),
                _field("Organización", "organizacion", placeholder="Opcional"),
                _field("Contraseña (mín. 8)", "password", "password", required=True,
                       auto_complete="new-password"),
                _field("Confirmar contraseña", "confirm", "password", required=True,
                       auto_complete="new-password"),
                _submit("Registrarse"),
                _switch("¿Ya tienes cuenta?", "Inicia sesión", "/login"),
                spacing="4",
                width="100%",
            ),
            on_submit=AuthState.register,
            reset_on_submit=False,
            width="100%",
        ),
    )
