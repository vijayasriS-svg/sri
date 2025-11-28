from django import forms
from .models import GatepassRequest

class GatepassForm(forms.ModelForm):
    class Meta:
        model = GatepassRequest
        fields = ['reason']
