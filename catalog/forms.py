import datetime
from django import forms
from django.core.exceptions import ValidationError

class RenewBookForm(forms.Form):
    renewal_date = forms.DateField(
        label='Новая дата возврата',
        help_text='Введите дату от сегодняшнего дня до 3 недель вперёд (по умолчанию +3 недели).',
    )

    def clean_renewal_date(self):
        data = self.cleaned_data['renewal_date']
        if data < datetime.date.today():
            raise ValidationError('Неверная дата — продление в прошлое невозможно.')
        if data > datetime.date.today() + datetime.timedelta(weeks=3):
            raise ValidationError('Неверная дата — продление максимум на 3 недели.')
        return data