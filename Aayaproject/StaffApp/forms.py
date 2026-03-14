from django import forms
from .models import MusicalModel

class MusicalForm(forms.ModelForm):
    class Meta:
        model = MusicalModel
        fields = '__all__'