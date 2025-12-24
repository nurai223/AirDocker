from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(65)],
                                           null=True, blank=True)
    user_avatar = models.ImageField(upload_to='user_avatars/', null=True, blank=True)
    ROLE_CHOICES = (
        ('guest','guest'),
        ('host','host'),)
    user_role = models.CharField(choices=ROLE_CHOICES,max_length=15, default='guest')
    phone_number = PhoneNumberField(null=True, blank=True)

    def __str__(self):
        return self.username

class City(models.Model):
    city_name = models.CharField(max_length=30)

    def __str__(self):
        return self.city_name

class Rules(models.Model):
    rule_image = models.ImageField(upload_to='rule_images')
    rule_name =  models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.rule_name

class Amenity(models.Model):
    name = models.CharField(max_length=30)
    icon = models.CharField(max_length=30, null=True, blank=True)


    def __str__(self):
        return self.name

class Property(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE,related_name='properties')
    title = models.CharField(max_length=50)
    description = models.TextField()
    PROPERTY_TYPE_CHOICES = (
        ('apartment','apartment'),
        ('house','house'),
        ('studio','studio'),)
    property_type = models.CharField(choices=PROPERTY_TYPE_CHOICES, max_length=30)
    owner = models.ForeignKey(UserProfile,on_delete=models.CASCADE, related_name='properties')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    max_guests = models.PositiveIntegerField()
    bedrooms = models.PositiveIntegerField()
    bathrooms = models.PositiveIntegerField()
    rules = models.ManyToManyField(Rules,blank=True, related_name='properties')
    amenities = models.ManyToManyField(Amenity, blank=True, related_name='properties')
    images = models.ImageField
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True)
    address = models.CharField(max_length=100)

    def get_price_two_night(self):
        return self.price * 2

    def get_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum([i.rating for i in reviews]) / reviews.count(), 1)
        return 0


    def __str__(self):
        return self.title


class PropertyImage(models.Model):
    image = models.ImageField(upload_to='property_images')
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_images')

    def __str__(self):
        return f'{self.property}, {self.image}'


class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='bookings')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='bookings')
    check_in = models.DateField()
    check_out = models.DateField(null=True, blank=True)
    STATUS_CHOICES = (
        ('pending','pending'),
        ('approved','approved'),
        ('rejected','rejected'),
        ('cancelled','cancelled'),)
    status = models.CharField(choices=STATUS_CHOICES, max_length=20, default='pending')
    created_date = models.DateTimeField(auto_now_add=True)

    def night_count(self):
        return (self.check_out - self.check_in).days

    def total_price(self):
        return self.night_count() * self.property.price

    def __str__(self):
        return f'{self.id}'


class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.guest},{self.property}'



















