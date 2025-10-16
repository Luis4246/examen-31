from django.contrib import admin
from .models import Mesa, Reserva

@admin.register(Mesa)
class MesaAdmin(admin.ModelAdmin):
    list_display = ("numero", "capacidad")
    search_fields = ("numero",)
    list_per_page = 20

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ("id", "fecha", "hora", "nombre", "telefono", "cantidad_personas", "estado", "mesa")
    list_filter = ("estado", "fecha", "mesa")
    search_fields = ("nombre", "telefono")
    date_hierarchy = "fecha"
    list_per_page = 20
