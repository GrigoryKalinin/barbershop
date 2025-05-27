from django import forms
from core.models import Review, Master, Order


class ServiceForm(forms.Form):
    name = forms.CharField(
        max_length=150,
        label="Название услуги",
        widget=forms.TextInput(
            attrs={"placeholder": "Введите название услуги", "class": "form-control"}
        ),
    )
    description = forms.CharField(
        widget=forms.Textarea(
            attrs={"placeholder": "Введите описание услуги", "class": "form-control"}
        ),
        label="Описание услуги",
    )
    price = forms.IntegerField(
        min_value=1,
        max_value=5000,
        label="Цена услуги",
        widget=forms.NumberInput(
            attrs={"placeholder": "Введите цену услуги", "class": "form-control"}
        ),
    )

class ReviewForm(forms.ModelForm):

    RATING_CHOICES = [
        (1, '1 - Ужасно'),
        (2, '2 - Плохо'),
        (3, '3 - Нормально'),
        (4, '4 - Хорошо'),
        (5, '5 - Отлично'),
    ]

    client_name = forms.CharField(
        min_length=2,
        max_length=50,
        label='Имя клиента',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Введите своё имя',
            }
        ),
        error_messages={
            'min_length': 'Имя клиента быть не менее 2 символов',
        }
    )

    text = forms.CharField(
        min_length=10,
        max_length=500,
        label='Отзыв',
        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'placeholder': 'Расскажите о своем посещении',
                'rows': 4,
            }
        ),
        error_messages={
            'min_length': 'Отзыв должен быть не менее 10 символов',
        }
    )

    rating = forms.ChoiceField(
        choices=RATING_CHOICES,
        label='Оценка',
        initial=5,
        widget=forms.Select(
            attrs={
                'class': 'form-select',
            }
        ),
    )

    master = forms.ModelChoiceField(
        queryset=Master.objects.filter(is_active=True),
        label='Мастер',
        widget=forms.Select(
            attrs={
                'class': 'form-select',
            }
        ),
    )

    class Meta:
        model = Review
        fields = ['client_name', 'text', 'rating', 'master', 'photo']
        widgets = {
            'photo': forms.FileInput(
                attrs={
                    'class': 'form-control',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['master'].label_from_instance = lambda obj: obj.name

    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        return int(rating)
    

class OrderForm(forms.ModelForm):
    client_name = forms.CharField(
        min_length=2,
        max_length=50,
        label='Ваше имя',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите имя',
        }),
        error_messages={
            'min_length': 'Имя должно быть не менее 2 символов',
        }
    )

    phone = forms.CharField(
        max_length=12,
        label='Ваш телефон',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите номер телефона',
            'type': 'tel',
            'pattern': '[0-9]+',
        }),
        error_messages={
            'invalid': 'Введите корректный номер телефона (только цифры).',
        },
    )

    comment = forms.CharField(
        required=False,
        label='Комментарий',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Введите комментарий (необязательно)',
            'rows': 1,
        })
    )

    class Meta:
        model = Order
        fields = ['client_name', 'phone', 'comment', 'master', 'services', 'appointment_data']
        widgets = {
            'master': forms.Select(attrs={'class': 'form-control'}),
            'services': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'appointment_data': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local',
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not phone.isdigit():
            raise forms.ValidationError('Номер телефона должен содержать только цифры.')
        return phone

