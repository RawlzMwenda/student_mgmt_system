from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'registration_number',
            'first_name',
            'last_name',
            'email',
            'date_of_birth',
            'admission_date',
            'is_active'
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'admission_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        date_of_birth = cleaned_data.get('date_of_birth')
        admission_date = cleaned_data.get('admission_date')

        if date_of_birth and admission_date:
            if admission_date <= date_of_birth:
                raise forms.ValidationError(
                    'Admission date must be later than date of birth.'
                )

        return cleaned_data