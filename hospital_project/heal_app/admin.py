from django.contrib import admin
from .models import Patient, Doctor, Treatment

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'birth_date', 'gender']
    search_fields = ['name']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'experience']
    search_fields = ['name', 'specialization']

@admin.register(Treatment)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'diagnosis', 'treatment_date']
    list_filter = ['treatment_date']
    search_fields = ['patient__name', 'doctor__name', 'diagnosis']