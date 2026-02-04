from django.contrib import admin
from .models import *

admin.site.register([CustomUserModel,DepartmentModel,DoctorModel,PatientModel,AppointmentModel])
