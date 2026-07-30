from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Resume
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from reportlab.pdfgen import canvas
from django.http import HttpResponse
@login_required
def download_pdf(request, id):
    resume = Resume.objects.get(id=id, user=request.user)
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{resume.full_name}_Resume.pdf"'
    p = canvas.Canvas(response)
    p.setFont("Helvetica-Bold", 18)
    p.drawString(180, 800, resume.full_name)
    p.setFont("Helvetica", 12)
    p.drawString(50, 760, f"Email: {resume.email}")
    p.drawString(50, 740, f"Phone: {resume.phone}")
    p.drawString(50, 700, "Education")
    p.drawString(50, 680, str(resume.education))
    p.drawString(50, 640, "Skills")
    p.drawString(50, 620, str(resume.skills))
    p.drawString(50, 580, "Experience")
    p.drawString(50, 560, str(resume.experience))
    p.showPage()
    p.save()
    return response
@login_required
def delete_resume(request, id):
    resume = get_object_or_404(Resume, id=id, user=request.user)
    if request.method =="POST":
        resume.delete()
        return redirect("resume_list")
    return render(request, "resume/delete_resume.html", {"resume": resume})
@login_required
def edit_resume(request, id):
    resume = Resume.objects.get(id=id)
    if request.method == "POST":
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            updated_resume = form.save(commit=False)
            updated_resume.user = request.user
            updated_resume.save()
            return redirect("resume_list")
    else:
        form = ResumeForm(instance=resume)
    return render(request, "resume/edit_resume.html", {"form": form})
            
@login_required
def resume_list(request):
    resumes = Resume.objects.all()
    return render(request, "resume/resume_list.html", {"resumes": resumes})
@login_required
def preview_resume(request, id):
    resume = Resume.objects.get(id=id, user=request.user)
    if resume.template == "professional":
        return render(request, "resume/professional.html", {"resume": resume})
    elif resume.template == "minimal":
        return render(request, "resume/minimal.html", {"resume": resume})
    return render(request, "resume/modern.html", {"resume": resume})
@login_required
def dashboard(request):
    return render(request, "resume/dashboard.html")
def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
    else:
        form = AuthenticationForm()
    return render(request, "resume/login.html", {"form": form})
def register(request):
    if request.method =="POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "resume/register.html", {"form": form})
def home(request):
    return render(request, 'resume/home.html')
from .forms import ResumeForm
from django.shortcuts import render, redirect
@login_required
def create_resume(request):
    if request.method == "POST":
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.summary =(
                f"Motivated {resume.education} graduate with skills in "
                f"{resume.skills}. Looking for opportunities to grow as a software developer. "
                f"Experience: {resume.experience}."
            )
            resume.save()
            return redirect("dashboard")
    else:
        form = ResumeForm()
    return render(request, "resume/create_resume.html", {"form": form})
            
            
        
