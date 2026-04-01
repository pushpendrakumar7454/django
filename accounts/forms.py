from django import forms
from .models import Account

class RegisterationForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'border-2 border-gray-600 p-2 text-xl rounded-lg w-full text-black',
            'placeholder': 'Password'
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'border-2 border-gray-600 p-2 text-xl rounded-lg w-full text-black',
            'placeholder': 'Confirm Password'
        })
    )

    class Meta:
        model = Account
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'password']

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'border-2 border-gray-400 p-2 text-xl rounded-lg w-full text-black',
                'placeholder': 'First Name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'border-2 border-gray-400 p-2 text-xl rounded-lg w-full text-black',
                'placeholder': 'Last Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'border-2 border-gray-600 p-2 text-xl rounded-lg w-full text-black',
                'placeholder': 'Email'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'border-2 border-gray-600 p-2 text-xl rounded-lg w-full text-black',
                'placeholder': 'Phone Number'
            }),
        }

    # Password mismatch check
    def clean(self):
        cleaned_data = super().clean()  # ✅ syntax fix
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            self.add_error('confirm_password', "Password does not match")

        return cleaned_data

    # Duplicate email check
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Account.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email

    # Duplicate phone number check
    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number')
        if Account.objects.filter(phone_number=phone).exists():
            raise forms.ValidationError("Phone number already exists")
        return phone