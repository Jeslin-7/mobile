from django import forms
from.models import mobile
class mobilesForm(forms.ModelForm):
    class Meta:
        model = mobile
        fields="__all__"