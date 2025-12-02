from django.db import models

# Modelo Party para representar las fiestas
class Party(models.Model):
    name = models.CharField(max_length=100)   # Nombre de la fiesta
    attendants = models.IntegerField()        # Nº de asistentes

    def __str__(self):
        return f"{self.name} ({self.attendants} attendants)"


class Animatronic(models.Model):
    # Enunciado: name, máximo 50 caracteres, obligatorio
    name = models.CharField(max_length=50)

    # Enunciado: animal: select con opciones Bear, Chicken, Bunny, Fox
    # Validación: máx 2 chars → usamos códigos de 2 letras
    ANIMAL_CHOICES = [
        ('BE', 'Bear'),
        ('CH', 'Chicken'),
        ('BU', 'Bunny'),
        ('FO', 'Fox'),
    ]
    animal = models.CharField(max_length=2, choices=ANIMAL_CHOICES)

    # build_date: tipo fecha, widget de calendario (se controla en el formulario)
    build_date = models.DateField()

    # decommissioned: booleano, obligatorio
    decommissioned = models.BooleanField()

    # parties: no obligatorio
    parties = models.ManyToManyField(Party, blank=True, related_name='animatronics')

    def __str__(self):
        return self.name
