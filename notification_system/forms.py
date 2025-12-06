from django import forms
from .models import Reminder

class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = ["subject", "message", "reminder_time"]
        widgets = {
            "subject": forms.TextInput(attrs={"class": "input"}),
            "message": forms.Textarea(attrs={"class": "input"}),
            "reminder_time": forms.DateTimeInput(attrs={
                "type": "datetime-local",
                "class": "input"
            }),
        }
