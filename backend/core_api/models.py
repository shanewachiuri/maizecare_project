# Phase One: Models defining core RBAC and data storage

from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.conf import settings

# --- 1. Custom User Manager (To define create_user with role)
class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, role='Farmer', **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, role=role, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', 'Admin')

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)

# --- 2. Custom User Model (RBAC Implementation)
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('Farmer', 'Farmer'),
        ('Agricultural_Officer', 'Agricultural Officer'),
        ('Admin', 'Admin'),
    )
    # The default username field is kept, but email is used for login
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='Farmer')
    full_name = models.CharField(max_length=255, blank=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'role'] # Username still required, but not primary login

    def __str__(self):
        return f"{self.email} ({self.role})"
    
    # Custom methods for RBAC checks
    @property
    def is_officer_or_admin(self):
        return self.role in ('Agricultural_Officer', 'Admin')


# --- 3. Disease Report Model (Mirrors schema.sql)
class DiseaseReport(models.Model):
    farmer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reports')
    
    # Location Data
    latitude = models.DecimalField(max_digits=10, decimal_places=8)
    longitude = models.DecimalField(max_digits=11, decimal_places=8)
    image = models.ImageField(upload_to='report_images/')
    upload_time = models.DateTimeField(auto_now_add=True)
    
    # AI Results
    ai_prediction = models.CharField(max_length=100, null=True, blank=True)
    confidence = models.DecimalField(max_digits=5, decimal_places=4, null=True, blank=True)
    
    # Validation/RBAC
    validation_status = models.CharField(
        max_length=50, 
        default='Pending',
        choices=[('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Rejected', 'Rejected')]
    )
    validated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='validated_reports'
    )

    class Meta:
        ordering = ['-upload_time']

    def __str__(self):
        return f"Report {self.id} by {self.farmer.email} - {self.ai_prediction}"

# --- 4. Treatment Recommendation (Mirrors schema.sql)
class TreatmentRecommendation(models.Model):
    disease_name = models.CharField(max_length=100, unique=True)
    recommendation_swahili = models.TextField()
    recommendation_english = models.TextField()

    def __str__(self):
        return self.disease_name