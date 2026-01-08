from django.contrib import admin
from .models import DynamicForm, FormField, Employee, EmployeeData
# Register your models here.
admin.site.register(DynamicForm)
admin.site.register(FormField)
admin.site.register(Employee)
admin.site.register(EmployeeData)       