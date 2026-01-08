from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework import serializers
from main.models import DynamicForm, FormField,Employee, EmployeeData
from .forms import FormField, DynamicForm


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("username","email", "password")

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if not user:
            raise serializers.ValidationError("Invalid credentials")
        return user

class FormFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = FormField
        fields = ("id", "label", "field_type", "order")

class DynamicFormSerializer(serializers.ModelSerializer):
    fields = FormFieldSerializer(many=True)

    class Meta:
        model = DynamicForm
        fields = ("id", "name", "fields")

    def create(self, validated_data):
        fields_data = validated_data.pop("fields")
        form = DynamicForm.objects.create(**validated_data)

        for field in fields_data:
            FormField.objects.create(form=form, **field)

        return form

class EmployeeDataSerializer(serializers.ModelSerializer):
    field_id = serializers.IntegerField()

    class Meta:
        model = EmployeeData
        fields = ("field_id", "value")

class EmployeeCreateSerializer(serializers.Serializer):
    form_id = serializers.IntegerField()
    data = EmployeeDataSerializer(many=True)

    def create(self, validated_data):
        form = DynamicForm.objects.get(id=validated_data["form_id"])
        employee = Employee.objects.create(form=form)

        for item in validated_data["data"]:
            field = FormField.objects.get(id=item["field_id"])
            EmployeeData.objects.create(
                employee=employee,
                field=field,
                value=item["value"]
            )
        return employee

class EmployeeListSerializer(serializers.ModelSerializer):
    data = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ("id", "data")

    def get_data(self, obj):
        return {
            d.field.label: d.value for d in obj.data.all()
        }

