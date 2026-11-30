from django.shortcuts import render
from django.urls import reverse_lazy
from django.http import HttpResponse, Http404
from .models import Doctor
from django.views.generic import ListView,CreateView 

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
    