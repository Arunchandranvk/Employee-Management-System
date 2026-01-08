from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from django.contrib.auth.models import User
from .serializers import RegisterSerializer, LoginSerializer, DynamicFormSerializer, EmployeeCreateSerializer, EmployeeListSerializer
from main.models import DynamicForm, Employee



class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Registered successfully"})

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data
        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "username": user.username
        })


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        old_password = request.data.get("old_password")
        new_password = request.data.get("new_password")

        if not user.check_password(old_password):
            return Response({"error": "Old password is incorrect"}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(new_password)
        user.save()
        return Response({"message": "Password changed successfully"})


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name
        })

    def put(self, request):
        user = request.user
        user.email = request.data.get("email", user.email)
        user.first_name = request.data.get("first_name", user.first_name)
        user.last_name = request.data.get("last_name", user.last_name)
        user.save()
        return Response({"message": "Profile updated successfully"})


class DynamicFormCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = DynamicFormSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by=request.user)
        return Response(serializer.data)

class DynamicFormListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        forms = DynamicForm.objects.filter(created_by=request.user)
        serializer = DynamicFormSerializer(forms, many=True)
        return Response(serializer.data)

class EmployeeCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = EmployeeCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Employee created"})

class EmployeeListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        field = request.GET.get("field")
        value = request.GET.get("value")

        qs = Employee.objects.all()

        if field and value:
            qs = qs.filter(
                data__field__label__icontains=field,
                data__value__icontains=value
            )

        serializer = EmployeeListSerializer(qs, many=True)
        return Response(serializer.data)

class EmployeeDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        Employee.objects.filter(id=pk).delete()
        return Response({"message": "Employee deleted"})

