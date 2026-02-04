from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('signup_page/',signup_page,name='signup_page'),
    path('',login_page ,name='login_page'),
    path('change_pass/', change_pass,name='change_pass'),
    path('logout_page/',logout_page ,name='logout_page'),

    path('home_page/',home_page ,name='home_page'),
    
    
    path('dept_list/',dept_list ,name='dept_list'),
    path('add_dept/', add_dept,name='add_dept'),
    path('edit_dept<str:id>/', edit_dept,name='edit_dept'),
    path('delete_dept<str:id>/', delete_dept,name='delete_dept'),

    path('doctor_list/',doctor_list ,name='doctor_list'),
    path('add_doctor/', add_doctor,name='add_doctor'),
    path('edit_doctor<str:id>/', edit_doctor,name='edit_doctor'),
    path('delete_doctor<str:id>/', delete_doctor,name='delete_doctor'),

    path('pat_list/',pat_list ,name='pat_list'),
    path('add_pat/', add_pat,name='add_pat'),
    path('edit_pat<str:id>/', edit_pat,name='edit_pat'),
    path('delete_pat<str:id>/', delete_pat,name='delete_pat'),

    path('appoint_list/',appoint_list ,name='appoint_list'),
    path('add_appoint/', add_appoint,name='add_appoint'),
    path('edit_appoint<str:id>/', edit_appoint,name='edit_appoint'),
    path('delete_appoint<str:id>/', delete_appoint,name='delete_appoint'),

    path('doctor_profile/',doctor_profile ,name='doctor_profile'),

    path('patient_profile/',patient_profile ,name='patient_profile'),
]