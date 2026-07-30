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
    ai_summary = models.TextField(blank=True, null=True)
    ai_objective = models.TextField(blank=True, null=True)
    resume_score = models.IntegerField(default=0)
    projects = models.TextField(blank=True, null=True)
    certifications = models.TextField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    languages = models.TextField(blank=True, null=True)
    suggestions = models.TextField(blank=True, null=True)
    declaration = models.TextField(blank=True, null=True)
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
