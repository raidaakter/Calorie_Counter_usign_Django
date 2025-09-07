from django import forms
from Calorie_counter_App.models import *


class UserProfileForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    age = forms.IntegerField()
    gender = forms.ChoiceField(
        choices=[
            ('male', 'Male'),
            ('female', 'Female')
        ]
    )
    height = forms.FloatField()
    weight = forms.FloatField()


class CalorieCountForm(forms.ModelForm):
    class Meta:
        model = DailyCaloryConsume
        fields = ["item_name", "calorie_consumed", "date"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}
