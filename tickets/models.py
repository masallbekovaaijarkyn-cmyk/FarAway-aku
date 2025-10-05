from django.db import models

class Ticket(models.Model):
    FLIGHT_CHOICES = [
        ('Прямой', 'Прямой'),
        ('С пересадкой', 'С пересадкой')
    ]

    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    image_url = models.URLField(max_length=1000)
    depart_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    airline = models.CharField(max_length=100, blank=True)
    flight_type = models.CharField(max_length=20, choices=FLIGHT_CHOICES, default='Прямой')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.origin} → {self.destination} | {self.depart_date} | ${self.price}"
