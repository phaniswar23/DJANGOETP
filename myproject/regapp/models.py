from django.db import models


class Workshop(models.Model):
    name = models.CharField(max_length=100)
    venue = models.CharField(max_length=100)
    seats_available = models.IntegerField()

    def __str__(self):
        return self.name


class Participant(models.Model):
    participant_name = models.CharField(max_length=100)
    email = models.EmailField()

    workshop = models.ForeignKey(
        Workshop,
        on_delete=models.CASCADE,
        related_name='participants'
    )

    def __str__(self):
        return self.participant_name