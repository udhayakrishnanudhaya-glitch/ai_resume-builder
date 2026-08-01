from django.urls import path
from .import views
urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_resume, name="create_resume"),
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("preview/<int:id>/", views.preview_resume, name="preview"),
    path("resumes/", views.resume_list, name="resume_list"),
    path("edit/<int:id>/", views.edit_resume, name="edit_resume"),
    path("delete/<int:id>/", views.delete_resume, name="delete_resume"),
    path("download/<int:id>/", views.download_pdf, name="download_pdf"),
    path("generate-summary/<int:id>/", views.generate_ai_summary, name="generate_ai_summary",),
    path("generate-objective/<int:id>/", views.generate_ai_objective, name="generate_ai_objective",),
]