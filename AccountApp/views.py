from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy, reverse   
from django.http import HttpResponse, Http404
from .models import Doctor
from django.views.generic import ListView,CreateView ,DeleteView
from .models import Patient
from AppoinmentApp.models import Appointment
from django.views.generic.edit import UpdateView
from AppoinmentApp.forms import AppointmentForm

# Create your views here.

def home(request, name):
    return HttpResponse(f"Welcome to the home page {name} !")

'''def listDoctors(request):
    liste = Doctor.objects.all()
    return render(request, 'accounts/liste.html', {'doctors': liste}) '''




class listeDoctorsView(ListView):
    model = Doctor
    template_name = 'accounts/liste.html'
    context_object_name = 'doctors'
    
class AddDoctorView(CreateView):
        model = Doctor
        template_name = 'accounts/form.html'
        fields = '__all__'
        success_url = reverse_lazy('listedoctors')






def detailDoctor(request, id):
    try:
        doctor = Doctor.objects.get(pk=id)
        liste_app=doctor.appointments.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request, 'accounts/detail_doctor.html', {'doc': doctor, 'liste': liste_app})

class listPatientsView(ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'

class MesRdvs(ListView):
    context_object_name = 'rendezvous'
    template_name = 'accounts/RendezVousbyPatient.html'
    #model = Appointment
    def get_queryset(self):
         self.patient= get_object_or_404(Patient, pk=self.kwargs['user_id'])
         return (Appointment.objects.filter(patient=self.patient)
                 .select_related('doctor'))
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context
    
class UpdateRdvView(UpdateView):
    model = Appointment
    #fields = [ 'status', 'appointment_date']
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listRendezVousByPatient', args={ self.object.patient_id})

class DeleteAppointmentView (DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'
    def get_success_url(self):
        return reverse('listRendezVousByPatient', args={ self.object.patient_id})
