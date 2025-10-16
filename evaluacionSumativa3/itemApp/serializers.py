from rest_framework import serializers
from .models import Reserva, Mesa

class MesaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mesa
        fields = "__all__"

class ReservaSerializer(serializers.ModelSerializer):
    mesa = MesaSerializer(read_only=True)
    mesa_id = serializers.PrimaryKeyRelatedField(source="mesa", queryset=Mesa.objects.all(), write_only=True)

    class Meta:
        model = Reserva
        fields = ["id","nombre","telefono","fecha","hora","personas","estado","mesa","mesa_id","observacion","creado","actualizado"]
