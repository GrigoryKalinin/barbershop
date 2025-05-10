from django import forms
from django.core.exceptions import ValidationError


class ServiceForm(forms.Form):
    name = forms.CharField(
        max_length=150,
        label="Название услуги",
        widget=forms.TextInput(
            attrs={"placeholder": "Введите название услуги", "class": "form-control"}
        ),
        error_messages={
            "required": "Пожалуйста, укажите название услуги",
            "max_length": "Название услуги не должно превышать 150 символов",
        },
    )
    description = forms.CharField(
        widget=forms.Textarea(
            attrs={"placeholder": "Введите описание услуги", "class": "form-control"}
        ),
        label="Описание услуги",
        error_messages={
            "required": "Пожалуйста, укажите описание услуги",
        },
    )
    price = forms.IntegerField(
        min_value=1,
        max_value=5000,
        label="Цена услуги",
        widget=forms.NumberInput(
            attrs={"placeholder": "Введите цену услуги", "class": "form-control"}
        ),
        error_messages={
            "required": "Пожалуйста, укажите стоимость услуги",
            "invalid": "Введите корректную стоимость (например: 1500)",
            "min_value": "Стоимость не может быть меньше 1",
            "max_value": "Стоимость не может быть больше 5000",
        },
    )
