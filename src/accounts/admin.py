"""
Configuración administrativa de usuarios.

El panel de Django servirá inicialmente para gestionar usuarios mientras
construimos las interfaces móviles y el control de acceso por roles.
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Administración del usuario personalizado."""

    pass