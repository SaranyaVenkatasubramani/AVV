from django import forms
from .models import Worker, Material, Payment


class WorkerForm(forms.ModelForm):
    date = forms.DateField(
    input_formats=['%Y-%m-%d'],
    widget=forms.DateInput(attrs={'type': 'date'})
)



   

    class Meta:
        model = Worker
        fields = ['name', 'contact', 'worker_type', 'attendance_status', 'base_payment', 'date']
 


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = '__all__'
        widgets = {
            'issued_date': forms.DateInput(attrs={'type': 'date'}),
        }

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = '__all__'
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'amount': forms.NumberInput(attrs={'min': 0, 'step': '0.01'}),
            'status': forms.Select(attrs={'style': 'background-color:#fffef1;'}),
            'payment_mode': forms.Select(attrs={'style': 'background-color:#fffef1;'}),
        }
