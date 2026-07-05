from django import forms
from .models import UserData

class UserDataForm(forms.ModelForm):
    """
    Form for users to submit data.
    Simple form that anyone can fill out.
    """
    class Meta:
        # Specify which model to use
        model = UserData
        
        # Fields to include in the form
        fields = ['title', 'content', 'author_name', 'email']
        
        # Customize widget attributes
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter a title for your data'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your data content here',
                'rows': 5
            }),
            'author_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your email (optional)'
            }),
        }
        
        # Labels for the fields
        labels = {
            'title': 'Title',
            'content': 'Content',
            'author_name': 'Your Name',
            'email': 'Email Address',
        }