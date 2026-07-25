from django import forms
from .models import Notes

class NoteForm(forms.ModelForm):
    class Meta:
        model = Notes
        fields = ['note_name', 'note_content']
        widgets = {
            'note_name': forms.TextInput(attrs={
                'placeholder': 'Enter note title...',
                'class': 'form-control',
            }),
            'note_content': forms.Textarea(attrs={
                'placeholder': 'Start writing note contents here...',
                'rows': 10,
                'class': 'form-control',
            }),
        }
        labels = {
            'note_name': 'Title',
            'note_content': 'Content',
        }