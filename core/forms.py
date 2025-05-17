from django import forms
from core.models import Review, Master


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

class ReviewForm(forms.ModelForm):
    RATING_CHOICES = [
        (1, '1 - Ужасно'),
        (2, '2 - Плохо'),
        (3, '3 - Нормально'),
        (4, '4 - Хорошо'),
        (5, '5 - Отлично'),
    ]

    rating = forms.ChoiceField(
        choices=RATING_CHOICES,
        label='Оценка',
        initial=5,
        widget=forms.Select(
            attrs={
                'class': 'form-select',
            }
        ),
        error_messages={
            'required': 'Пожалуйста, выберите оценку',
        },
    )

    master = forms.ModelChoiceField(
        queryset=Master.objects.filter(is_active=True),
        label='Мастер',
        widget=forms.Select(
            attrs={
                'class': 'form-select',
            }
        ),
        error_messages={
            'required': 'Пожалуйста, выберите мастера',
        }
    )

    class Meta:
        model = Review
        fields = ['client_name', 'text', 'rating', 'master', 'photo']
        widgets = {
            'client_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Введите ваше имя',
                }
            ),
            'text': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Расскажите о своем посещении',
                    'rows': 4,
                }
            ),
            'photo': forms.FileInput(
                attrs={
                    'class': 'form-control',
                }
            ),
        }

        error_messages = {
            'client_name': {
                'required': 'Введите ваше имя',
                'max_length': 'Имя не должно превышать 100 символов',
            },
            'text': {
                'required': 'Введите текст отзыва',
            }
        }

    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        return int(rating)




