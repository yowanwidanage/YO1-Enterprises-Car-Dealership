
from django import forms
from django.utils import timezone

from captcha.fields import CaptchaField

from .models import Enquiry, TestDrive


# --------------------------------
# Customer Enquiry Form
# --------------------------------

class EnquiryForm(forms.ModelForm):

    captcha = CaptchaField()

    class Meta:
        model = Enquiry

        fields = [
            'name',
            'email',
            'subject',
            'message'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            }),

            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter enquiry subject'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your enquiry here...',
                'rows': 5
            }),
        }


# --------------------------------
# Test Drive Booking Form
# --------------------------------

class TestDriveForm(forms.ModelForm):

    class Meta:
        model = TestDrive

        fields = [
            'customer_name',
            'email',
            'phone',
            'booking_date',
            'message'
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your phone number'
            }),

            'booking_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Any additional requests?',
                'rows': 4
            }),
        }

    def clean_booking_date(self):

        booking_date = self.cleaned_data['booking_date']

        if booking_date < timezone.localdate():

            raise forms.ValidationError(
                'Please select today or a future date.'
            )

        return booking_date
