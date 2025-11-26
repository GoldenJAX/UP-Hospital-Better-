from django.shortcuts import render
from .models import Patient, Doctor, Treatment

def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient_list.html', {'patients': patients})

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})

def treatment_list(request):
    treatments = Treatment.objects.all()
    return render(request, 'treatment_list.html', {'treatments': treatments})

def home(request):
    return render(request, 'home.html')