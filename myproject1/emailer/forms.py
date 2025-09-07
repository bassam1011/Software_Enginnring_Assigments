# emailer/forms.py
from django import forms

class EmailForm(forms.Form):
    subject = forms.CharField(max_length=100, label='الموضوع')
    message = forms.CharField(widget=forms.Textarea(attrs={'rows': 5}), label='الرسالة')
    recipient = forms.EmailField(label='البريد الإلكتروني للمستلم')