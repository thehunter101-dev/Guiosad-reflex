"""Estructura general con el sistema visual GUIOS: cabecera, contenedores y shells."""

import reflex as rx

from ..core.catalog import get_catalog
from ..state.auth_state import AuthState

APP_TITLE = "GUIOSAD"
APP_SUBTITLE = "Evaluación de software open source asistida por IA · metodología GUIOS"
APP_TAGLINE = "FLOSS Decision Intelligence"


# --- Primitivas -------------------------------------------------------------

def eyebrow(text, muted: bool = False, **props) -> rx.Component:
    return rx.text(text, class_name="g-eyebrow-muted" if muted else "g-eyebrow", as_="span", **props)


def card(*children: rx.Component, padded: bool = True, float_: bool = False,
         compact: bool = False, **props) -> rx.Component:
    cls = "g-card-float" if float_ else "g-card"
    if padded:
        cls += " g-card-pad"
    if compact:
        cls += " g-gap-3"
    extra = props.pop("class_name", "")
    return rx.box(*children, class_name=f"{cls} {extra}".strip(), **props)


def icon_tile(icon: str, size: int = 40, icon_size: int = 20, **props) -> rx.Component:
    return rx.box(rx.icon(icon, size=icon_size), class_name="g-icon-tile", width=f"{size}px",
                  height=f"{size}px", **props)


def tip(title: str, text: str, icon: str = "sparkles") -> rx.Component:
    return rx.vstack(
        icon_tile(icon, size=28, icon_size=16, background="var(--g-card)",
                  border="1px solid var(--g-outline-variant)"),
        rx.text(title, class_name="g-label"),
        rx.text(text, class_name="g-body-sm"),
        spacing="0",
        class_name="g-tip g-gap-3",
        width="100%",
    )


def brand_lockup(on_navy: bool = False) -> rx.Component:
    return rx.hstack(
        rx.box(
            rx.icon("layers", size=22 if on_navy else 20),
            class_name="g-navy-tile" if on_navy else "",
            width="44px" if on_navy else "40px",
            height="44px" if on_navy else "40px",
            border_radius="10px",
            display="flex",
            align_items="center",
            justify_content="center",
            flex_shrink="0",
            background=None if on_navy else "var(--g-primary-c)",
            color="var(--g-on-navy)" if on_navy else "#fff",
        ),
        rx.vstack(
            rx.text(APP_TITLE, class_name="g-title-lg", letter_spacing="-0.25px",
                    color="var(--g-on-navy)" if on_navy else None),
            rx.text(APP_TAGLINE, class_name="g-body-sm",
                    color="var(--g-on-navy-muted)" if on_navy else None),
            spacing="0",
        ),
        spacing="3" if on_navy else "2",
        align="center",
    )


# --- Cabecera ---------------------------------------------------------------

def _nav_link(label: str, href: str, icon: str) -> rx.Component:
    return rx.link(rx.icon(icon, size=16), label, href=href, class_name="g-nav-link")


def _user_menu() -> rx.Component:
    return rx.menu.root(
        rx.menu.trigger(
            rx.el.button(
                rx.vstack(
                    rx.text(AuthState.user_name, class_name="g-label"),
                    rx.text(AuthState.user_rol, class_name="g-body-sm", text_transform="capitalize"),
                    spacing="0",
                    align="end",
                    display=["none", "none", "flex"],
                ),
                rx.box(AuthState.user_initials, class_name="g-avatar"),
                class_name="g-user-trigger",
                type="button",
            )
        ),
        rx.menu.content(
            rx.box(
                rx.text(AuthState.user_email, size="1"),
                rx.text("Rol: ", AuthState.user_rol, size="1", color_scheme="gray"),
                padding_x="8px",
                padding_y="4px",
            ),
            rx.menu.separator(),
            rx.menu.item(rx.icon("log-out", size=14), "Cerrar sesión", on_click=AuthState.logout),
        ),
    )


def header() -> rx.Component:
    return rx.flex(
        rx.link(brand_lockup(), href="/", underline="none"),
        rx.hstack(
            _nav_link("Evaluaciones", "/", "clipboard-list"),
            rx.cond(
                AuthState.is_admin,
                rx.fragment(
                    _nav_link("Calibración", "/calibracion", "library"),
                    _nav_link("Catálogo", "/catalogo", "list-tree"),
                    _nav_link("Usuarios", "/usuarios", "users"),
                ),
            ),
            spacing="1",
            align="center",
            wrap="wrap",
        ),
        rx.hstack(
            rx.color_mode.button(variant="ghost", color_scheme="gray"),
            _user_menu(),
            spacing="4",
            align="center",
        ),
        align="center",
        justify="between",
        wrap="wrap",
        gap="4",
        width="100%",
        class_name="g-appbar",
    )


# --- Encabezados y contenedores --------------------------------------------

def page_heading(eyebrow_text, title, description=None, aside: rx.Component | None = None) -> rx.Component:
    """Fila de cabecera de página: antetítulo, título, descripción y acción a la derecha."""
    return rx.flex(
        rx.vstack(
            eyebrow(eyebrow_text),
            rx.heading(title, as_="h1", class_name="g-headline"),
            *([rx.text(description, class_name="g-body-sm")] if description is not None else []),
            spacing="1",
            max_width="760px",
        ),
        *([aside] if aside is not None else []),
        justify="between",
        align="end",
        wrap="wrap",
        gap="4",
        width="100%",
    )


def step_intro(title: str, *paragraphs: str, eyebrow_text: str | None = None) -> rx.Component:
    return rx.vstack(
        *([eyebrow(eyebrow_text)] if eyebrow_text else []),
        rx.heading(title, as_="h2", class_name="g-headline"),
        *[rx.text(p, class_name="g-body-sm", max_width="860px") for p in paragraphs],
        spacing="1",
        padding_bottom="8px",
    )


def table_card(*children: rx.Component) -> rx.Component:
    """Tabla en tarjeta, desplazable en pantallas estrechas."""
    return rx.box(rx.box(*children, overflow_x="auto", width="100%"), class_name="g-panel g-table")


def page_shell(*children: rx.Component) -> rx.Component:
    """Página protegida: solo se muestra con sesión iniciada."""
    return rx.box(
        rx.cond(
            AuthState.is_logged_in,
            rx.fragment(
                header(),
                rx.vstack(*children, spacing="5", class_name="g-main"),
            ),
            rx.center(rx.spinner(size="3"), height="60vh"),
        ),
        min_height="100vh",
        background="var(--g-surface)",
    )


# --- Autenticación (split-screen) ------------------------------------------

def _feature(icon: str, text: str) -> rx.Component:
    return rx.hstack(
        rx.box(rx.icon(icon, size=18), class_name="g-navy-tile", width="36px", height="36px",
               border_radius="8px"),
        rx.text(text, class_name="g-body-sm", color="var(--g-on-navy-muted)"),
        spacing="4",
        align="center",
    )


def _metric(value: str, label: str) -> rx.Component:
    return rx.vstack(
        rx.text(value, class_name="g-metric", color="var(--g-on-navy)"),
        rx.text(label, class_name="g-eyebrow-muted", color="var(--g-on-navy-muted)"),
        spacing="1",
        align="center",
    )


def _brand_panel() -> rx.Component:
    catalog = get_catalog()
    n_factors, n_subs = len(catalog.factors), catalog.subfactor_count
    return rx.flex(
        brand_lockup(on_navy=True),
        rx.vstack(
            rx.vstack(
                rx.heading("Toma decisiones de software libre con confianza", as_="h1",
                           class_name="g-display", color="var(--g-on-navy)"),
                rx.text(
                    f"{APP_TITLE} evalúa, pondera y recomienda soluciones FLOSS adaptadas a tu "
                    "organización, con rigor metodológico e inteligencia artificial integrada.",
                    class_name="g-body", color="var(--g-on-navy-muted)",
                ),
                spacing="4",
            ),
            rx.vstack(
                _feature("layers", f"{n_factors} factores de decisión estructurados por dimensión"),
                _feature("crosshair", f"Evaluación profunda de {n_subs} subfactores con evidencia"),
                _feature("sparkles", "Análisis FODA y dictamen asistidos por inteligencia artificial"),
                _feature("trending-up", "Calibración bibliográfica de la importancia sugerida"),
                spacing="4",
                padding_top="8px",
            ),
            spacing="6",
            margin_y="auto",
            padding_y="24px",
        ),
        rx.grid(
            _metric(str(n_factors), "Factores"),
            _metric(str(n_subs), "Subfactores"),
            _metric("IA", "Integrada"),
            columns="3",
            gap="4",
            padding_top="24px",
            border_top="1px solid rgba(255,255,255,0.15)",
            width="100%",
        ),
        direction="column",
        justify="between",
        gap="48px",
        padding="40px",
        min_height="100vh",
        class_name="g-navy",
        display=["none", "none", "none", "flex"],
        flex="0 0 33.333%",
        max_width="520px",
    )


def auth_shell(title: str, subtitle: str, *children: rx.Component) -> rx.Component:
    return rx.flex(
        _brand_panel(),
        rx.flex(
            rx.vstack(
                rx.box(brand_lockup(), display=["block", "block", "block", "none"]),
                card(
                    rx.vstack(
                        rx.heading(title, as_="h2", class_name="g-headline"),
                        rx.text(subtitle, class_name="g-body-sm"),
                        spacing="1",
                        margin_bottom="24px",
                    ),
                    *children,
                    float_=True,
                    width="100%",
                    padding="32px",
                ),
                rx.hstack(
                    rx.icon("shield-check", size=16),
                    rx.text("Datos procesados de forma segura · Metodología GUIOS", class_name="g-body-sm"),
                    spacing="1",
                    align="center",
                    justify="center",
                    color="var(--g-on-variant)",
                    width="100%",
                ),
                spacing="5",
                width="100%",
                max_width="440px",
                align="center",
            ),
            flex="1",
            align="center",
            justify="center",
            padding=["24px", "24px", "40px"],
            min_height="100vh",
            background="var(--g-surface)",
        ),
        width="100%",
        min_height="100vh",
    )
