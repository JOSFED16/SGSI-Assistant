"""Administración del contexto organizacional."""

from django.contrib import admin

from .models import Area, Organization, Process, Site


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "tax_id",
        "economic_sector",
        "size",
        "city",
        "is_active",
    )
    search_fields = (
        "name",
        "tax_id",
        "economic_sector",
        "city",
    )
    list_filter = (
        "size",
        "country",
        "is_active",
    )


@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "organization",
        "city",
        "is_main",
        "is_active",
    )
    search_fields = (
        "name",
        "organization__name",
        "city",
    )
    list_filter = (
        "is_main",
        "is_active",
    )


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "organization",
        "is_active",
    )
    search_fields = (
        "name",
        "organization__name",
    )
    list_filter = (
        "organization",
        "is_active",
    )


@admin.register(Process)
class ProcessAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "organization",
        "area",
        "process_type",
        "is_critical",
        "is_active",
    )
    search_fields = (
        "name",
        "organization__name",
        "area__name",
    )
    list_filter = (
        "process_type",
        "is_critical",
        "is_active",
        "organization",
    )
# Register your models here.
