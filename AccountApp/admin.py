from django.contrib import admin
from .models import *
from AppoinmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin

# Register your models here.
#admin.site.register(User)

@admin.register(User)
class UserAdminPero(UserAdmin):
    add_fieldsets=UserAdmin.add_fieldsets + (
        ('Informations', {'fields': ('email','first_name','last_name')}),
    )


#class AppointmentStacked(admin.StackedInline):


class AppointmentStacked(admin.TabularInline):
    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked ,]

    # AJOUT PERSONNALISATION
    list_display = ('last_name', 'first_name', 'phone')
    search_fields = ('last_name', 'first_name')
    ordering = ('last_name',)

    fieldsets = (
        ('Informations du compte', {
            'fields': ('username', 'email', 'first_name', 'last_name', 'phone')
        }),
    )

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


admin.site.register(Doctor,DoctorPersoClass)


# AJOUT PERSONNALISATION PATIENT
class PatientPersoClass(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'phone')
    search_fields = ('last_name', 'first_name')
    ordering = ('last_name',)


admin.site.register(Patient, PatientPersoClass)


# AJOUT PERSONNALISATION SPECIALITY
class SpecialityPersoClass(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


admin.site.register(Speciality, SpecialityPersoClass)