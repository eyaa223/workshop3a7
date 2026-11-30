from django.contrib import admin
from .models import Appointment
from AccountApp.models import Doctor
from django.utils import timezone
from datetime import timedelta

# Register your models here.

class DateAppointmentFilter(admin.SimpleListFilter):
    title='Date du rendez-vous'
    parameter_name='filter'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming App'),
            ('week', 'This week'),        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
             return queryset.filter(appointment_date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=today) #lookup_gt
        if self.value() == 'week':
            start=today - timedelta(days=today.weekday())
            end=start + timedelta(days=6)
            return queryset.filter(appointment_date__range=(start, end))
        return queryset

#admin.site.register(Appointment)

#class DoctorPerso(admin.StackedInline):
#    model = Doctor


@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirmed_appointment(model, req, queryset):
    queryset.update(status='CONFIRMED')


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):

    # AJOUT PERSONNALISATION
    list_display = ('reason', 'duration_minutes', 'appointment_date', 'status', 'patient', 'doctor')

    actions = [confirmed_appointment]

    list_filter = ('status', 'appointment_date',DateAppointmentFilter )

    list_editable = ('status',)

    search_fields = ('status', 'reason', 'patient__last_name', 'doctor__last_name')

    list_per_page = 2

    ordering = ('-appointment_date',)

    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status')
        }),
        ('Date + duration', {
            'fields': ('appointment_date', 'duration_minutes', 'prescription')
        }),
        ('Patient / Doctor', {
            'fields': ('patient', 'doctor')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')