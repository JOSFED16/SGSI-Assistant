"""
Modelos de usuarios para SGSI Assistant.

El usuario personalizado permitirá ampliar posteriormente la autenticación
con organización, cargo, roles, permisos y trazabilidad dentro del SGSI.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Usuario autenticado de la plataforma SGSI Assistant."""

    email = models.EmailField(
        unique=True,
        verbose_name="correo electrónico",
    )

    class Meta:
        verbose_name = "usuario"
        verbose_name_plural = "usuarios"

    def __str__(self) -> str:
        """Representa al usuario mediante su nombre o correo."""
        return self.get_full_name() or self.email or self.username