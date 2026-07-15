"""
Modelos del asistente de diagnóstico SGSI.

Este módulo permite crear evaluaciones organizacionales, almacenar preguntas
y registrar respuestas para generar recomendaciones y reportes posteriores.
"""

from django.conf import settings
from django.db import models

from organizations.models import Organization


class Assessment(models.Model):
    """Diagnóstico realizado a una organización."""

    STATUS_CHOICES = [
        ("draft", "Borrador"),
        ("in_progress", "En progreso"),
        ("completed", "Completado"),
    ]

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="assessments",
        verbose_name="organización",
    )
    title = models.CharField(
        max_length=180,
        default="Diagnóstico inicial del SGSI",
        verbose_name="título",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft",
        verbose_name="estado",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assessments_created",
        verbose_name="creado por",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="fecha de creación",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="última actualización",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "diagnóstico"
        verbose_name_plural = "diagnósticos"

    def __str__(self) -> str:
        return f"{self.organization.name} - {self.title}"


class Question(models.Model):
    """Pregunta reutilizable dentro del diagnóstico."""

    SECTION_CHOICES = [
        ("context", "Contexto organizacional"),
        ("assets", "Gestión de activos"),
        ("access", "Control de acceso"),
        ("backup", "Copias de seguridad"),
        ("people", "Personal y capacitación"),
        ("incidents", "Gestión de incidentes"),
        ("continuity", "Continuidad del negocio"),
    ]

    RESPONSE_TYPE_CHOICES = [
        ("yes_no_partial", "Sí / No / Parcialmente"),
        ("text", "Texto"),
        ("number", "Número"),
    ]

    code = models.CharField(
        max_length=30,
        unique=True,
        verbose_name="código",
    )
    section = models.CharField(
        max_length=30,
        choices=SECTION_CHOICES,
        verbose_name="sección",
    )
    text = models.TextField(
        verbose_name="pregunta",
    )
    response_type = models.CharField(
        max_length=30,
        choices=RESPONSE_TYPE_CHOICES,
        default="yes_no_partial",
        verbose_name="tipo de respuesta",
    )
    weight = models.PositiveSmallIntegerField(
        default=1,
        verbose_name="peso",
        help_text="Valor utilizado para el cálculo del nivel de madurez.",
    )
    order = models.PositiveIntegerField(
        default=1,
        verbose_name="orden",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="activa",
    )

    class Meta:
        ordering = ["section", "order"]
        verbose_name = "pregunta"
        verbose_name_plural = "preguntas"

    def __str__(self) -> str:
        return f"{self.code} - {self.text[:70]}"


class Answer(models.Model):
    """Respuesta registrada para una pregunta de un diagnóstico."""

    VALUE_CHOICES = [
        ("yes", "Sí"),
        ("partial", "Parcialmente"),
        ("no", "No"),
        ("unknown", "No sabe"),
    ]

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="answers",
        verbose_name="diagnóstico",
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.PROTECT,
        related_name="answers",
        verbose_name="pregunta",
    )
    value = models.CharField(
        max_length=20,
        choices=VALUE_CHOICES,
        blank=True,
        verbose_name="respuesta",
    )
    text_value = models.TextField(
        blank=True,
        verbose_name="respuesta abierta",
    )
    comment = models.TextField(
        blank=True,
        verbose_name="comentario",
    )
    evidence = models.FileField(
        upload_to="assessment_evidence/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="evidencia",
    )
    answered_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assessment_answers",
        verbose_name="respondido por",
    )
    answered_at = models.DateTimeField(
        auto_now=True,
        verbose_name="fecha de respuesta",
    )

    class Meta:
        verbose_name = "respuesta"
        verbose_name_plural = "respuestas"
        constraints = [
            models.UniqueConstraint(
                fields=["assessment", "question"],
                name="unique_answer_per_assessment_question",
            )
        ]

    def __str__(self) -> str:
        return f"{self.assessment} - {self.question.code}"