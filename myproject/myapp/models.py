from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUserModel(AbstractUser):

    ROLE=[
        ('staff','STAFF'),
        ('doctor','DOCTOR'),
        ('patient','PATIENT')
    ]

    role=models.CharField(max_length=20,null=True,choices=ROLE)

    def __str__(self):
        return f'{self.username}-{self.role}'


class DepartmentModel(models.Model):

    name=models.CharField(max_length=100,null=True)
    location=models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.name


class DoctorModel(models.Model):
    SPECIALIZATION=[
        ('cardiology','CARDIOLOGY'),
        ('neurology','NEUROLOGY'),
        ('sugery','SURGERY'),
        ('dermatology','DERMATOLOGY'),
        ('oncology','ONCOLOGY')
    ]
    doc=models.OneToOneField(CustomUserModel,on_delete=models.CASCADE,related_name='doctor_info',null=True)
    doc_name=models.CharField(max_length=100,null=True)
    specialization=models.CharField(max_length=100,null=True,choices=SPECIALIZATION)
    phone =models.CharField(max_length=20,null=True)
    department=models.ForeignKey(DepartmentModel,on_delete=models.CASCADE,null=True)
    created_by=models.ForeignKey(CustomUserModel,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return f'{self.doc_name}-{self.department}'
    

class  PatientModel(models.Model):
    GENDER=[
        ('male',',MALE'),
        ('female','FEMALE'),
        ('other','OTHER')
    ]
    pat=models.OneToOneField(CustomUserModel,on_delete=models.CASCADE,related_name='pat_info',null=True)
    patient_name=models.CharField(max_length=100,null=True)
    age=models.PositiveIntegerField(null=True)
    gender=models.CharField(max_length=10,choices=GENDER,null=True)
    phone =models.CharField(max_length=20,null=True)
    address=models.CharField(max_length=100,null=True)
    doctor=models.ForeignKey(DoctorModel,on_delete=models.CASCADE,null=True)
    created=models.ForeignKey(CustomUserModel,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return f'{self.patient_name}-{self.age}'
    

class AppointmentModel(models.Model):
    STATUS=[
        ('pending','PENDING'),
        ('completed','COMPLETED'),
        ('cancelled','CANCELLED')
    ]
    patient_information=models.ForeignKey(PatientModel,on_delete=models.CASCADE,null=True)
    doctor_information=models.ForeignKey(DoctorModel,on_delete=models.CASCADE,null=True)
    appointment_date=models.DateTimeField(null=True)
    status=models.CharField(max_length=20,choices=STATUS,null=True)
    creator=models.ForeignKey(CustomUserModel,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return f'{self.patient_information}-{self.doctor_information}-{self.appointment_date}'
