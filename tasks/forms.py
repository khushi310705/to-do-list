from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "priority", "due_date"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "What needs to get done?", "class": "input"}),
            "description": forms.Textarea(attrs={"placeholder": "Add a few details (optional)", "rows": 3, "class": "input"}),
            "priority": forms.Select(attrs={"class": "input"}),
            "due_date": forms.DateInput(attrs={"type": "date", "class": "input"}),
        }
