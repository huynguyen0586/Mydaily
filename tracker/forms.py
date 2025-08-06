from django import forms
from .models import Task, JournalEntry

# Form to create a new Task from user input
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title']  # Only include the task title field in the form

# Form to write a new Journal entry
class JournalForm(forms.ModelForm):
    class Meta:
        model = JournalEntry
        fields = ['content']  # Only include the journal content field in the form
        widgets = {
            # Customize the content field to use a textarea with 4 rows and 40 columns
            'content': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
        }
