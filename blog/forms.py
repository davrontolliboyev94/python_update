from django import forms

from .model import BlogModel


class ContactForm(forms.ModelForm):
    class Meta:
        model = BlogModel
        fields = '__all__'