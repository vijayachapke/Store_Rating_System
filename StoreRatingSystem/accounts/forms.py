from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from .models import User, Store,Rating


class UserRegisterForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'name',
            'email',
            'address',
            'role',
            'password1',
            'password2'
        ]

class StoreForm(forms.ModelForm):

    class Meta:
        model = Store
        fields = [
            'name',
            'email',
            'address',
            'owner'
        ]

class RatingForm(forms.ModelForm):

    class Meta:
        model = Rating
        fields = ['rating']
        widgets = {
             'rating': forms.Select(
                choices=[
                    (1, '1'),
                    (2, '2'),
                    (3, '3'),
                    (4, '4'),
                    (5, '5'),
                ]
                  )
            }