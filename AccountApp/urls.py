from django.urls import path
from . views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homepage'),
    path('doctors/', listeDoctorsView.as_view(), name='listedoctors'),
    path('doctors/<int:id>/', detailDoctor, name='detaildoctor'),
    path('doctors/create/', AddDoctorView.as_view(), name='createdoctor')
]