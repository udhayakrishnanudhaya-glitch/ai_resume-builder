from django import forms
from .models import Resume
class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = [
            "photo",
            "full_name",
            "email",
            "phone",
            "address",
            "languages",
            "education",
            "skills",
            "experience",
            "projects",
            "certifications",
            "github",
            "linkedin",
            "template",
            "declaration",
            
        ]