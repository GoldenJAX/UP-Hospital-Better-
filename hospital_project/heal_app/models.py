from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя")
    birth_date = models.DateField(verbose_name="Дата рождения")
    gender = models.CharField(max_length=10, choices=[
        ('M', 'Мужской'),
        ('F', 'Женский')
    ], verbose_name="Пол")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Пациент"
        verbose_name_plural = "Пациенты"

class Doctor(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя")
    specialization = models.CharField(max_length=100, verbose_name="Специализация")
    experience = models.IntegerField(verbose_name="Стаж (кол-во лет)")

    def __str__(self):
        return f"{self.name} ({self.specialization})"

    class Meta:
        verbose_name = "Врач"
        verbose_name_plural = "Врачи"

class Treatment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, verbose_name="Пациент")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="Врач")
    diagnosis = models.TextField(verbose_name="Диагноз")
    treatment_date = models.DateField(auto_now_add=True, verbose_name="Дата лечения")

    def __str__(self):
        return f"{self.patient.name} - {self.doctor.name}"

    class Meta:
        verbose_name = "Лечение"
        verbose_name_plural = "Лечения"