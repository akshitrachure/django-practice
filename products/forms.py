from django import forms

class TestMiddlewareForm(forms.Form):
    CHOICES = [
        ('IN', 'India'),
        ('US', 'America'),
        ('AUS', 'Australia'),
    ]

    location = forms.ChoiceField(choices=CHOICES, required=False)