"""Administración del asistente de diagnóstico."""

from django.contrib import admin

from .models import Answer, Assessment, Question


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "organization",
        "status",
        "created_by",
        "created_at",
    )
    list_filter = (
        "status",
        "organization",
    )
    search_fields = (
        "title",
        "organization__name",
    )


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "section",
        "text",
        "weight",
        "order",
        "is_active",
    )
    list_filter = (
        "section",
        "is_active",
    )
    search_fields = (
        "code",
        "text",
    )
    ordering = (
        "section",
        "order",
    )


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = (
        "assessment",
        "question",
        "value",
        "answered_by",
        "answered_at",
    )
    list_filter = (
        "value",
        "question__section",
    )
    search_fields = (
        "assessment__organization__name",
        "question__text",
        "comment",
    )