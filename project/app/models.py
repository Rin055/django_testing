from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    currency = models.CharField(max_length=10)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class Review(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    rating = models.PositiveIntegerField()
    comment = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        # Ensure rating is within allowed range
        if self.rating is not None:
            if self.rating < 1 or self.rating > 5:
                raise ValidationError('Rating must be between 1 and 5')
        self.full_clean()
        super().save(*args, **kwargs)