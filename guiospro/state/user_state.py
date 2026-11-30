"""Gestor de usuarios (solo administradores)."""

import reflex as rx

from ..core.constants import Rol
from ..models import repository as repo
from ..models.database import Usuario
from ..models.session import session_scope
from ..services.auth import MIN_PASSWORD_LENGTH, hash_password
from .auth_state import AuthState
from .models import UserRow

ROLES = [Rol.ADMIN.value, Rol.DECISOR.value, Rol.EVALUADOR.value]


class UserState(AuthState):
    users: list[UserRow] = []
    user_dialog: bool = False
    user_edit: UserRow = UserRow()
    form_error: str = ""

    @rx.event
    def load(self):
        if not self.is_admin:
            return
        with session_scope() as session:
            self.users = [
                UserRow(
                    id=u.id,
                    nombre=u.nombre_completo,
                    email=u.email,
                    organizacion=u.organizacion or "",
                    rol=u.rol,
                    activo=u.activo,
                    creado=u.creado_en.strftime("%Y-%m-%d %H:%M") if u.creado_en else "",
                )
                for u in repo.list_users(session)
            ]

    @rx.event
    def open_user(self, user_id: int):
        self.form_error = ""
        if user_id > 0:
            with session_scope() as session:
                u = session.get(Usuario, user_id)
                if u:
                    self.user_edit = UserRow(
                        id=u.id,
                        nombre=u.nombre_completo,
                        email=u.email,
                        organizacion=u.organizacion or "",
                        rol=u.rol,
                        activo=u.activo,
                    )
        else:
            self.user_edit = UserRow(id=0, rol=Rol.DECISOR.value, activo=True)
        self.user_dialog = True

    @rx.event
    def set_user_dialog(self, value: bool):
        self.user_dialog = value

    @rx.event
    def toggle_user(self, user_id: int):
        with session_scope() as session:
            u = session.get(Usuario, user_id)
            if u:
                u.activo = not u.activo
        self.load()

    @rx.event
    def save_user(self, form: dict):
        nombre = str(form.get("nombre", "")).strip()
        email = str(form.get("email", "")).strip().lower()
        organizacion = str(form.get("organizacion", "")).strip()
        rol = str(form.get("rol", Rol.DECISOR.value))
        password = str(form.get("password", ""))

        if not nombre or "@" not in email:
            self.form_error = "Ingrese un nombre y un correo válido."
            return

        with session_scope() as session:
            # Validar correo duplicado
            existing = repo.get_user_by_email(session, email)
            if self.user_edit.id > 0:
                u = session.get(Usuario, self.user_edit.id)
                if not u:
                    self.form_error = "Usuario no encontrado."
                    return
                if existing and existing.id != u.id:
                    self.form_error = "Ya existe otro usuario con ese correo."
                    return
                u.nombre_completo = nombre
                u.email = email
                u.organizacion = organizacion or None
                u.rol = rol
                if password:
                    if len(password) < MIN_PASSWORD_LENGTH:
                        self.form_error = f"La contraseña debe tener al menos {MIN_PASSWORD_LENGTH} caracteres."
                        return
                    u.password_hash = hash_password(password)
            else:
                if existing:
                    self.form_error = "Ya existe un usuario con ese correo."
                    return
                if not password or len(password) < MIN_PASSWORD_LENGTH:
                    self.form_error = f"La contraseña es obligatoria y debe tener al menos {MIN_PASSWORD_LENGTH} caracteres."
                    return
                u = Usuario(
                    nombre_completo=nombre,
                    email=email,
                    organizacion=organizacion or None,
                    rol=rol,
                    password_hash=hash_password(password),
                    activo=True,
                )
                session.add(u)

        self.user_dialog = False
        self.load()
        return rx.toast.success("Usuario guardado correctamente.")
