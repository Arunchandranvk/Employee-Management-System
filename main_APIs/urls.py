from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("register/", views.RegisterView.as_view()),
    path("login/", views.LoginView.as_view()),
    path("token/refresh/", TokenRefreshView.as_view(), name='token_refresh'),
    path("change-password/", views.ChangePasswordView.as_view()),
    path("profile/", views.ProfileView.as_view()),

    # ---------- DYNAMIC FORMS ----------
    path("forms/", views.DynamicFormCreateView.as_view()),
    path("forms/list/", views.DynamicFormListView.as_view()),
    
    # ---------- EMPLOYEES ----------
    path("employees/", views.EmployeeCreateView.as_view()),
    path("employees/list/", views.EmployeeListView.as_view()),
    path("employees/<int:pk>/", views.EmployeeDeleteView.as_view()),
]
