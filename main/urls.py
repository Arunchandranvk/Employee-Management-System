from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("login/", views.login_view, name="login_explicit"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path("profile/", views.profile_view, name="profile"),
    path("change-password/", views.change_password_view, name="change_password"),
    
    path("form-builder/", views.form_builder, name="form_builder"),
    path("employee/create/", views.create_employee, name="employee_create"),
    path("employee/list/", views.list_employee, name="employee_list"),
]
