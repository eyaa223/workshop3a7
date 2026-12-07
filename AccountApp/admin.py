
from django.contrib import admin
from .models import *
from AppoinmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin


# Register your models here.

# PERSONNALISATION USER
@admin.register(User)
class UserAdminPero(UserAdmin):

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations', {
            'fields': ('email', 'first_name', 'last_name')
        }),
    )

    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)


# INLINE APPOINTMENT
class AppointmentStacked(admin.TabularInline):
    model = Appointment
    extra = 1


# PERSONNALISATION DOCTOR
class DoctorPersoClass(admin.ModelAdmin):

    inlines = [AppointmentStacked, ]

    list_display = (
        'last_name',
        'first_name',
        'phone',
        'license_number',
        'display_specialities'
    )

    search_fields = (
        'last_name',
        'first_name',
        'phone',
        'license_number',
        'specialities__name'
    )

    list_filter = ('specialities',)
    ordering = ('last_name',)

    filter_horizontal = ('specialities',)

    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Informations du compte', {
            'fields': ('username', 'email', 'first_name', 'last_name', 'phone')
        }),
        ('Informations professionnelles', {
            'fields': ('license_number', 'specialities')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    @admin.display(description='Specialities')
    def display_specialities(self, obj):
        return ', '.join(s.name for s in obj.specialities.all())

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


admin.site.register(Doctor, DoctorPersoClass)


# PERSONNALISATION PATIENT
class PatientPersoClass(admin.ModelAdmin):

    list_display = (
        'last_name',
        'first_name',
        'phone',
        'national_id',
        'birth_date'
    )

    search_fields = (
        'last_name',
        'first_name',
        'phone',
        'national_id'
    )

    list_filter = ('birth_date',)
    ordering = ('last_name',)

    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Informations du compte', {
            'fields': ('username', 'email', 'first_name', 'last_name')
        }),
        ('Informations personnelles', {
            'fields': ('national_id', 'phone', 'birth_date')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )


admin.site.register(Patient, PatientPersoClass)


# PERSONNALISATION SPECIALITY
class SpecialityPersoClass(admin.ModelAdmin):

    list_display = ('name', 'created_at', 'updated_at')
    search_fields = ('name',)
    ordering = ('name',)

    readonly_fields = ('created_at', 'updated_at')


admin.site.register(Speciality, SpecialityPersoClass)
