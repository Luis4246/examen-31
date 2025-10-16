from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ["nombre","telefono","fecha","hora","personas","estado","mesa","observacion"]
        widgets = {
            "fecha": forms.DateInput(attrs={"type":"date"}),
            "hora": forms.TimeInput(attrs={"type":"time"}),
            "observacion": forms.Textarea(attrs={"rows":3}),
        }
