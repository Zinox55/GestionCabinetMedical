from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.db.models import UniqueConstraint
from django.utils import timezone


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    reason = models.TextField()
    prescription = models.FileField(
        upload_to="prescriptions/",
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(
        "AccountApp.Doctor",
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    patient = models.ForeignKey(
        "AccountApp.Patient",
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        super().clean()

        # Un rendez-vous doit être futur à la création ou si sa date est modifiée.
        date_was_changed = self._state.adding
        if not self._state.adding and self.pk:
            old_date = type(self).objects.filter(pk=self.pk).values_list(
                "appointment_date", flat=True
            ).first()
            date_was_changed = old_date != self.appointment_date

        if (
            date_was_changed
            and self.appointment_date
            and self.appointment_date <= timezone.now()
        ):
            raise ValidationError({
                "appointment_date": "La date du rendez-vous doit être ultérieure à maintenant."
            })

    class Meta:
        ordering = ["appointment_date"]
        constraints = [
            UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unique_doctor_appointment_datetime",
            )
        ]

    def __str__(self):
        return f"{self.doctor} - {self.patient} - {self.appointment_date}"
