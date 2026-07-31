from django import forms
from .models import Resume
class ResumeForm(forms.ModelForm):
    class Meta:
        widgets = {
                "address" : forms.TextInput(attrs={"class": "form-control"}),
                "education" : forms.TextInput(attrs={"class": "form-control"}),
                "skills" : forms.TextInput(attrs={"class": "form-control"}),
                "languages" : forms.TextInput(attrs={"class": "form-control"}),
                "experience" : forms.TextInput(attrs={"class": "form-control"}),
                "projects" : forms.TextInput(attrs={"class": "form-control"}),
                "certifications" : forms.TextInput(attrs={"class": "form-control"}),
                "declaration" : forms.TextInput(attrs={"class": "form-control"}),
                "github": forms.URLInput(attrs={"class": "form-control","placeholder": "https://github.com/yourusername"}),
                "linkedin": forms.URLInput(attrs={"class": "form-control","placeholder": "https://linkedin.com/in/yourname"}),
                                                
            }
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
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "form-control"
            })
    