import requests
import logging
from django.shortcuts import render, redirect
from django.conf import settings
from requests.exceptions import RequestException, Timeout

logger = logging.getLogger(__name__)

# Use settings for API base URL with fallback
API_BASE = getattr(settings, 'API_BASE_URL', 'http://127.0.0.1:8000/api')
API_TIMEOUT = getattr(settings, 'API_TIMEOUT', 10)



def login_view(request):
    if request.method == "POST":
        try:
            username = request.POST.get("username", "").strip()
            password = request.POST.get("password", "")

            if not username or not password:
                return render(request, "login.html", {"error": "All fields are required"})

            res = requests.post(
                f"{API_BASE}/login/",
                json={
                    "username": username,
                    "password": password
                },
                timeout=API_TIMEOUT
            )

            if res.status_code == 200:
                data = res.json()
                request.session["token"] = data.get("access")
                request.session["refresh_token"] = data.get("refresh")
                request.session["username"] = username
                logger.info(f"User {username} logged in successfully")
                return redirect("dashboard")
            else:
                error_msg = res.json().get("detail", "Invalid credentials")
                logger.warning(f"Failed login attempt for user {username}")
                return render(request, "login.html", {"error": error_msg})

        except Timeout:
            logger.error("API timeout during login")
            return render(request, "login.html", {"error": "Service timeout. Please try again."})
        except RequestException as e:
            logger.error(f"API connection error during login: {str(e)}")
            return render(request, "login.html", {"error": "Unable to connect to service. Please try again later."})
        except Exception as e:
            logger.error(f"Unexpected error during login: {str(e)}")
            return render(request, "login.html", {"error": "An unexpected error occurred. Please try again."})

    return render(request, "login.html")


def register_view(request):
    if request.method == "POST":
        try:
            username = request.POST.get("username", "").strip()
            email = request.POST.get("email", "").strip()
            password = request.POST.get("password", "")

            if not username or not email or not password:
                return render(request, "register.html", {"error": "All fields are required"})

            res = requests.post(
                f"{API_BASE}/register/",
                json={
                    "username": username,
                    "email":email,
                    "password": password
                },
                timeout=API_TIMEOUT
            )

            if res.status_code in [200, 201]:
                logger.info(f"User {username} registered successfully")
                return redirect("login")
            else:
                error_msg = res.json().get("detail", "Registration failed")
                logger.warning(f"Failed registration attempt for user {username}")
                return render(request, "register.html", {"error": error_msg})

        except Timeout:
            logger.error("API timeout during registration")
            return render(request, "register.html", {"error": "Service timeout. Please try again."})
        except RequestException as e:
            logger.error(f"API connection error during registration: {str(e)}")
            return render(request, "register.html", {"error": "Unable to connect to service. Please try again later."})
        except Exception as e:
            logger.error(f"Unexpected error during registration: {str(e)}")
            return render(request, "register.html", {"error": "An unexpected error occurred. Please try again."})

    return render(request, "register.html")


def dashboard_view(request):
    if "token" not in request.session:
        logger.warning("Unauthenticated access attempt to dashboard")
        return redirect("login")

    return render(request, "dashboard.html", {
        "token": request.session["token"]
    })


def form_builder(request):
    if "token" not in request.session:
        logger.warning("Unauthenticated access attempt to form_builder")
        return redirect("login")

    return render(request, "form_builder.html", {
        "token": request.session["token"]
    })


def create_employee(request):
    if "token" not in request.session:
        logger.warning("Unauthenticated access attempt to create_employee")
        return redirect("login")

    return render(request, "employee_create.html", {
        "token": request.session["token"]
    })


def list_employee(request):
    if "token" not in request.session:
        logger.warning("Unauthenticated access attempt to list_employee")
        return redirect("login")

    return render(request, "employee_list.html", {
        "token": request.session["token"]
    })


def logout_view(request):
    username = request.session.get("username", "Unknown")
    request.session.flush()
    logger.info(f"User {username} logged out")
    return redirect("login")


def change_password_view(request):
    if "token" not in request.session:
        return redirect("login")

    if request.method == "POST":
        try:
            old_password = request.POST.get("old_password", "")
            new_password = request.POST.get("new_password", "")
            confirm_password = request.POST.get("confirm_password", "")

            if not old_password or not new_password or not confirm_password:
                return render(request, "change_password.html", {"error": "All fields are required"})

            if new_password != confirm_password:
                return render(request, "change_password.html", {"error": "New passwords do not match"})

            res = requests.post(
                f"{API_BASE}/change-password/",
                json={
                    "old_password": old_password,
                    "new_password": new_password
                },
                headers={"Authorization": f"Bearer {request.session['token']}"},
                timeout=API_TIMEOUT
            )

            if res.status_code == 200:
                logger.info("Password changed successfully")
                return render(request, "change_password.html", {"success": "Password changed successfully"})
            else:
                error_msg = res.json().get("error", "Failed to change password")
                return render(request, "change_password.html", {"error": error_msg})

        except Exception as e:
            logger.error(f"Error changing password: {str(e)}")
            return render(request, "change_password.html", {"error": "An error occurred"})

    return render(request, "change_password.html")


def profile_view(request):
    if "token" not in request.session:
        return redirect("login")

    if request.method == "POST":
        try:
            res = requests.put(
                f"{API_BASE}/profile/",
                json={
                    "email": request.POST.get("email", ""),
                    "first_name": request.POST.get("first_name", ""),
                    "last_name": request.POST.get("last_name", "")
                },
                headers={"Authorization": f"Bearer {request.session['token']}"},
                timeout=API_TIMEOUT
            )

            if res.status_code == 200:
                # Fetch updated profile data
                profile_res = requests.get(
                    f"{API_BASE}/profile/",
                    headers={"Authorization": f"Bearer {request.session['token']}"},
                    timeout=API_TIMEOUT
                )
                
                if profile_res.status_code == 200:
                    profile = profile_res.json()
                    return render(request, "profile.html", {"success": "Profile updated successfully", "profile": profile})
                else:
                    return render(request, "profile.html", {"success": "Profile updated successfully"})
            else:
                return render(request, "profile.html", {"error": "Failed to update profile"})

        except Exception as e:
            logger.error(f"Error updating profile: {str(e)}")
            return render(request, "profile.html", {"error": "An error occurred"})

    try:
        res = requests.get(
            f"{API_BASE}/profile/",
            headers={"Authorization": f"Bearer {request.session['token']}"},
            timeout=API_TIMEOUT
        )

        if res.status_code == 200:
            profile = res.json()
            return render(request, "profile.html", {"profile": profile})
        else:
            return redirect("login")

    except Exception as e:
        logger.error(f"Error fetching profile: {str(e)}")
        return render(request, "profile.html", {"error": "Failed to load profile"})
