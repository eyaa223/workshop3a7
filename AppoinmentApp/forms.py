from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [ 'appointment_date', 'reason', 'status']
        labels = {
            'appointment_date': 'Date du rendez-vous',
            'reason': 'Raison du rendez-vous/ Motif',
            'status': 'Statut du rendez-vous',
           
        }
        widgets = {
            'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local'} , format='%Y-%m-%d %H:%M'),
            'reason': forms.Textarea(attrs={'rows': 4}),
            'status': forms.Select(),
            
        }