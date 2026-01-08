from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from main.models import DynamicForm, FormField

class DynamicFormCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        form = DynamicForm.objects.create(
            name=request.data.get("name"),
            created_by=request.user
        )

        for field in request.data.get("fields", []):
            FormField.objects.create(
                form=form,
                label=field["label"],
                field_type=field["field_type"],
                order=field["order"]
            )

        return Response({"message": "Form created", "form_id": form.id})

class DynamicFormListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        forms = DynamicForm.objects.filter(created_by=request.user)
        data = []

        for f in forms:
            data.append({
                "id": f.id,
                "name": f.name,
                "fields": [
                    {
                        "id": field.id,
                        "label": field.label,
                        "type": field.field_type,
                        "order": field.order
                    }
                    for field in f.fields.all().order_by("order")
                ]
            })

        return Response(data)
