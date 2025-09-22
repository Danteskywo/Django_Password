from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.username

class Passport(models.Model):
    userProfile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    passport_number = models.CharField(max_length=20)
    issue_date = models.DateField()

    def __str__(self):
        return self.passport_number

class DriverLicense(models.Model):
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    license_number = models.CharField(max_length=20)
    license_type = models.CharField(max_length=10)

    def __str__(self):
        return self.license_number