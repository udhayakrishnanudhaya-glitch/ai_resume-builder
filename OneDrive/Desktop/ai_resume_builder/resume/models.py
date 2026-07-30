from django.db import models
from django.contrib.auth.models import User
class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    education = models.TextField()
    skills = models.TextField()
    experience = models.TextField()
    photo = models.ImageField(upload_to="photos/", blank=True, null=True)
    summary = models.TextField(blank=True)
    template = models.CharField(
        max_length=20,
        choices=[
            ("modern", "Modern"),
            ("PROFESSIONAL", "Professional"),
            ("minimal", "Minimal"),
        ],
        default="modern",
    )
    def __str__(self):
        return self.full_name
