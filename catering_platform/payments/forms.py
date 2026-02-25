from django import forms
from .models import Payment

class BankTransferForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['receipt']
