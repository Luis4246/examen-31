from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator

class Mesa(models.Model):
    numero = models.PositiveIntegerField(unique=True)
    capacidad = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(15)])

    class Meta:
        ordering = ["numero"]
        verbose_name = "Mesa"
        verbose_name_plural = "Mesas"

    def __str__(self):
        return f"Mesa {self.numero} (cap. {self.capacidad})"

TELEFONO_CHILE = RegexValidator(
    regex=r"^\+?56\d{9}$|^\d{9}$|^\d{8}$",
    message="Ingrese un teléfono válido (8–9 dígitos, opcional +56)."
)

class Reserva(models.Model):
    ESTADOS = [
        ("RESERVADO", "RESERVADO"),
        ("COMPLETADA", "COMPLETADA"),
        ("ANULADA", "ANULADA"),
        ("NO_ASISTEN", "NO ASISTEN"),
    ]
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=16, validators=[TELEFONO_CHILE])
    fecha = models.DateField()
    hora = models.TimeField()
    personas = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(15)])
    estado = models.CharField(max_length=12, choices=ESTADOS, default="RESERVADO")
    mesa = models.ForeignKey(Mesa, on_delete=models.PROTECT, related_name="reservas")
    observacion = models.TextField(blank=True)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-fecha", "-hora"]

    def __str__(self):
        return f"{self.nombre} - {self.fecha} {self.hora} ({self.personas}p) - {self.mesa}"
