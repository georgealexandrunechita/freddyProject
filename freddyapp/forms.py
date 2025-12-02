from django import forms
from .models import Animatronic

class AnimatronicForm(forms.ModelForm):
    class Meta:
        model = Animatronic
        fields = ['name', 'animal', 'build_date', 'decommissioned', 'parties']

        labels = {
            'name': 'Name',
            'animal': 'Animal type',
            'build_date': 'Build date',
            'decommissioned': 'Decommissioned',
            'parties': 'Parties',
        }

        widgets = {
            # build_date: widget de calendario
            'build_date': forms.DateInput(attrs={'type': 'date'}),
        }

        error_messages = {
            'name': {
                'max_length': 'The name of the animatronic must not be more than 50 characters long',
                'required': 'The name of the animatronic is required',
            },
            'build_date': {
                'required': 'The build date is required',
            },
        }

    # Ajustamos los campos para cumplir validaciones extra
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # name: max 50 ya se cumple por el modelo, pero marcamos required y mensajes en Meta
        self.fields['name'].required = True

        # animal: select con las opciones definidas en el modelo; required = True
        self.fields['animal'].required = True

        # build_date: required True, widget ya definido
        self.fields['build_date'].required = True

        # decommissioned: obligatorio -> required = True
        self.fields['decommissioned'].required = True

        # parties: no obligatorio
        self.fields['parties'].required = False
