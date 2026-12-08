

from django.db import models


class Car(models.Model):

    CATEGORY_CHOICES = [
        ('SUV', 'SUV'),
        ('Sedan', 'Sedan'),
        ('Hatchback', 'Hatchback'),
        ('Sports', 'Sports'),
        ('Coupe', 'Coupe'),
        ('Pickup', 'Pickup'),
        ('Van', 'Van'),
        ('Other', 'Other'),
    ]

    make = models.CharField(max_length=100)

    model = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Other'
    )

    year = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to='cars/'
    )

    is_sold = models.BooleanField(default=False)

    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.make} {self.model} ({self.year})"

    class Meta:
        ordering = ['-date_added']


class CarImage(models.Model):

    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='cars/gallery/'
    )

    caption = models.CharField(
        max_length=150,
        blank=True
    )

    def __str__(self):
        return f"Image of {self.car}"


class Enquiry(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    subject = models.CharField(max_length=200)

    message = models.TextField()

    date_sent = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"

    class Meta:
        ordering = ['-date_sent']


class TestDrive(models.Model):

    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='test_drive_bookings'
    )

    customer_name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    booking_date = models.DateField()

    message = models.TextField(blank=True)

    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.car}"

    class Meta:
        ordering = ['booking_date']
