from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError

class Animatronic(models.Model):
    ANIMAL_CHOICES = [
        ('Be', 'Bear'),
        ('Ch', 'Chicken'),
        ('Bu', 'Bunny'),
        ('Fo', 'Fox'),
    ]

    name = models.CharField(
        max_length=50,
        verbose_name="Name"
    )
    animal = models.CharField(
        max_length=2,
        choices=ANIMAL_CHOICES,
        verbose_name="Animal type"
    )
    build_date = models.CharField(
        max_length=20,
        verbose_name="Build date"
    )
    decommissioned = models.BooleanField(
        verbose_name="Decommissioned"
    )

    def clean(self):
        # Validación personalizada para name
        if not self.name:
            raise ValidationError({"name": "The name of the animatronic is required"})
        if len(self.name) > 50:
            raise ValidationError({"name": "The name of the animatronic must not be more than 50 characters long"})
        # Validación personalizada para build_date
        if not self.build_date:
            raise ValidationError({"build_date": "The build date is required"})
        # Validación de animal 
        if not self.animal:
            raise ValidationError({"animal": "Animal type is required"})
        # Validación decommissioned
        if self.decommissioned is None:
            raise ValidationError({"decommissioned": "Decommissioned field is required"})

    def __str__(self):
        return self.name

class Party(models.Model):
    animatronic = models.ForeignKey(
        Animatronic,
        related_name='parties',
        on_delete=models.CASCADE
    )
    name = models.CharField(
        max_length=100,
        verbose_name="Party Name"
    )
    attendants = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(999)],
        verbose_name="Attendants"
    )

    def clean(self):
        # Validación opcional para el nombre y asistentes
        if self.attendants < 1:
            raise ValidationError({"attendants": "There must be at least 1 attendant"})

    def __str__(self):
        return f"{self.name} ({self.attendants})"
