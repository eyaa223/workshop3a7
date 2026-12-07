from django.urls import path
from . views import *
from django.contrib.auth.views import LoginView, LogoutView
urlpatterns = [
    path('home/<str:name>/', home, name='homepage'),
    path('doctors/', listeDoctorsView.as_view(), name='listedoctors'),
    path('doctors/<int:id>/', detailDoctor, name='detaildoctor'),
    path('doctors/create/', AddDoctorView.as_view(), name='createdoctor'),
    path('patients/', listPatientsView.as_view(), name='listpatients'),
    path('patients/<int:user_id>/rendezvous/', MesRdvs.as_view(), name='listrendezvousByPatient'),
    path('patients/<int:pk>/rendezvous/update/', UpdateRdvView.as_view(), name='updateRDVByPatient'),

    path('patients/<int:pk>/rendezvous/delete/', DeleteAppointmentView.as_view(), name='deleteRDVByPatient'),

    path('login/', LoginView.as_view(template_name='accounts/login_form.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),


]