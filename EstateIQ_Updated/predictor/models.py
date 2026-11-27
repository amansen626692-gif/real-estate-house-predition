from django.contrib.auth.models import User
from django.db import models


class Prediction(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    location = models.CharField(max_length=50)
    area = models.FloatField()

    floor = models.IntegerField()
    
    bathrooms = models.IntegerField()
    balcony = models.IntegerField()
    furnishing = models.CharField(max_length=50)
    transaction = models.CharField(max_length=50)
    ownership = models.CharField(max_length=50)
    facing = models.CharField(max_length=50)
    predicted_price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.predicted_price:,.0f}"


class Property(models.Model):
    FURNISHING_CHOICES = [
        ('Furnished', 'Furnished'), ('Semi-Furnished', 'Semi-Furnished'),
        ('Unfurnished', 'Unfurnished'),
    ]
    OWNERSHIP_CHOICES = [
        ('Freehold', 'Freehold'), ('Leasehold', 'Leasehold'),
        ('Co-operative Society', 'Co-operative Society'),
        ('Power Of Attorney', 'Power Of Attorney'),
    ]

    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')
    title = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=200, db_index=True)
    area = models.PositiveIntegerField(help_text='Area in square feet')
    bedrooms = models.PositiveSmallIntegerField(default=1)
    floor = models.PositiveSmallIntegerField(default=0)
    bathrooms = models.PositiveSmallIntegerField(default=1)
    balcony = models.PositiveSmallIntegerField(default=0)
    ownership = models.CharField(max_length=40, choices=OWNERSHIP_CHOICES)
    furnishing = models.CharField(max_length=30, choices=FURNISHING_CHOICES)
    contact_name = models.CharField(max_length=100)
    contact_phone = models.CharField(max_length=20)
    contact_email = models.EmailField()
    price = models.DecimalField(max_digits=14, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} - {self.location}'


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='property_images/%Y/%m/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Image for {self.property.title}'
