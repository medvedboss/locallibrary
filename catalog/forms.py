import datetime
from django import forms
from django.core.exceptions import ValidationError


class RenewBookForm(forms.Form):
    renewal_date = forms.DateField(
        help_text="Введите дату от сегодняшнего дня до 4 недель (по умолчанию 3 недели)."
    )

    def clean_renewal_date(self):
        data = self.cleaned_data['renewal_date']

        if data < datetime.date.today():
            raise ValidationError('Неверная дата — продление в прошлое невозможно.')

        if data > datetime.date.today() + datetime.timedelta(weeks=4):
            raise ValidationError('Неверная дата — продление более чем на 4 недели вперёд.')

        return data