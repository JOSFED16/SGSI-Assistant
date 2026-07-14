"""
Modelos del contexto organizacional de SGSI Assistant.

Estas entidades representan la estructura básica de una organización y permiten
delimitar posteriormente el alcance del SGSI, sus activos, riesgos y controles.
"""

from django.conf import settings
from django.db import models


class TimeStampedModel(models.Model):
    """
    Modelo abstracto para registrar creación y actualización.

    Al ser abstracto, no genera una tabla independiente en la base de datos.
    Sus campos se incorporan en los modelos que heredan de esta clase.
    """

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="fecha de creación",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="última actualización",
    )

    class Meta:
        abstract = True


class Organization(TimeStampedModel):
    """Empresa o entidad que implementa un SGSI."""

    SIZE_CHOICES = [
        ("micro", "Microempresa"),
        ("small", "Pequeña empresa"),
        ("medium", "Mediana empresa"),
        ("large", "Gran empresa"),
    ]

    name = models.CharField(
        max_length=180,
        verbose_name="nombre o razón social",
    )
    tax_id = models.CharField(
        max_length=40,
        unique=True,
        verbose_name="identificación tributaria",
    )
    economic_sector = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="sector económico",
    )
    economic_activity = models.TextField(
        blank=True,
        verbose_name="actividad económica",
    )
    size = models.CharField(
        max_length=20,
        choices=SIZE_CHOICES,
        blank=True,
        verbose_name="tamaño",
    )
    employee_count = models.PositiveIntegerField(
        default=1,
        verbose_name="número de colaboradores",
    )
    country = models.CharField(
        max_length=80,
        default="Colombia",
        verbose_name="país",
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="ciudad o municipio",
    )
    address = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="dirección",
    )
    phone = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="teléfono",
    )
    email = models.EmailField(
        blank=True,
        verbose_name="correo electrónico",
    )
    mission = models.TextField(
        blank=True,
        verbose_name="misión",
    )
    vision = models.TextField(
        blank=True,
        verbose_name="visión",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="activa",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="organizations_created",
        verbose_name="creada por",
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "organización"
        verbose_name_plural = "organizaciones"

    def __str__(self) -> str:
        return self.name


class Site(TimeStampedModel):
    """Ubicación física u operativa de una organización."""

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="sites",
        verbose_name="organización",
    )
    name = models.CharField(
        max_length=120,
        verbose_name="nombre de la sede",
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="ciudad o municipio",
    )
    address = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="dirección",
    )
    is_main = models.BooleanField(
        default=False,
        verbose_name="sede principal",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="activa",
    )

    class Meta:
        ordering = ["organization", "name"]
        verbose_name = "sede"
        verbose_name_plural = "sedes"
        constraints = [
            models.UniqueConstraint(
                fields=["organization", "name"],
                name="unique_site_name_per_organization",
            )
        ]

    def __str__(self) -> str:
        return f"{self.organization.name} - {self.name}"


class Area(TimeStampedModel):
    """Dependencia o unidad funcional de una organización."""

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="areas",
        verbose_name="organización",
    )
    name = models.CharField(
        max_length=120,
        verbose_name="nombre del área",
    )
    description = models.TextField(
        blank=True,
        verbose_name="descripción",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="activa",
    )

    class Meta:
        ordering = ["organization", "name"]
        verbose_name = "área"
        verbose_name_plural = "áreas"
        constraints = [
            models.UniqueConstraint(
                fields=["organization", "name"],
                name="unique_area_name_per_organization",
            )
        ]

    def __str__(self) -> str:
        return f"{self.organization.name} - {self.name}"


class Process(TimeStampedModel):
    """Proceso organizacional relevante para el alcance del SGSI."""

    PROCESS_TYPES = [
        ("strategic", "Estratégico"),
        ("mission", "Misional"),
        ("support", "Apoyo"),
        ("evaluation", "Evaluación"),
    ]

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="processes",
        verbose_name="organización",
    )
    area = models.ForeignKey(
        Area,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="processes",
        verbose_name="área responsable",
    )
    name = models.CharField(
        max_length=150,
        verbose_name="nombre del proceso",
    )
    process_type = models.CharField(
        max_length=20,
        choices=PROCESS_TYPES,
        default="mission",
        verbose_name="tipo de proceso",
    )
    objective = models.TextField(
        blank=True,
        verbose_name="objetivo del proceso",
    )
    description = models.TextField(
        blank=True,
        verbose_name="descripción",
    )
    is_critical = models.BooleanField(
        default=False,
        verbose_name="proceso crítico",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="activo",
    )

    class Meta:
        ordering = ["organization", "name"]
        verbose_name = "proceso"
        verbose_name_plural = "procesos"
        constraints = [
            models.UniqueConstraint(
                fields=["organization", "name"],
                name="unique_process_name_per_organization",
            )
        ]

    def __str__(self) -> str:
        return f"{self.organization.name} - {self.name}"

# Create your models here.
