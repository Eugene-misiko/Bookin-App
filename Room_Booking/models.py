from django.db import models
from cloudinary.models import CloudinaryField
# Create your models here.

class Room(models.Model):
    ROOM_TYPES = [
        ('suite', 'Suite'),
        ('standard', 'Standard Room'),
        ('deluxe', 'Deluxe Room')
    ]
    CURRENCY_TYPES = [
        ('USD', 'USD'),
        ('USD', 'EUR'),
    ]
    name = models.CharField(max_length=100, blank=True, default='')
    type = models.CharField(max_length=100, choices=ROOM_TYPES)
    pricePerNight = models.IntegerField(default=150)
    currency = models.CharField(default='USD', max_length=10, choices=CURRENCY_TYPES)
    maxOccupancy = models.IntegerField(default=1)
    description = models.TextField(max_length=1000)

    def __str__(self):
        return f'{self.name} ({self.type})'
    

class RoomImage(models.Model):
    image = CloudinaryField('image')
    caption = models.CharField(max_length=25, blank=True, null=True)
    room = models.ForeignKey(Room, related_name='images', on_delete=models.CASCADE)

    def __str__(self):
        return f'Image for {self.room.name} - {self.caption or 'No caption'}'


class OccupiedDate(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='occupiedDates')
    date = models.DateField()

