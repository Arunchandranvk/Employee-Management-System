from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class DynamicForm(models.Model):
    name = models.CharField(max_length=100)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name    

class FormField(models.Model):
    FIELD_TYPES = (
        ('text', 'Text'),
        ('number', 'Number'),
        ('email', 'Email'),
        ('password', 'Password'),
        ('date', 'Date'),
        ('textarea', 'Textarea'),
    )

    form = models.ForeignKey(DynamicForm, related_name='fields', on_delete=models.CASCADE)
    label = models.CharField(max_length=100)
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES)
    order = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.label} ({self.field_type})"  

class Employee(models.Model):
    form = models.ForeignKey(DynamicForm, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Employee {self.id} - Form: {self.form.name}"       

class EmployeeData(models.Model):
    employee = models.ForeignKey(Employee, related_name='data', on_delete=models.CASCADE)
    field = models.ForeignKey(FormField, on_delete=models.CASCADE)
    value = models.TextField()
    
    def __str__(self):
        return f"Data for Employee {self.employee.id} - Field: {self.field.label}"
