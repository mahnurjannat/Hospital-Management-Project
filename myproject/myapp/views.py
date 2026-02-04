from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib import messages
from .models import *


def signup_page(req):
    if req.method=='POST':
        username=req.POST.get('username')
        email=req.POST.get('email')
        password=req.POST.get('password')
        confirm_password=req.POST.get('confirm_password')

        user_exist=CustomUserModel.objects.filter(username=username).exists()

        if user_exist:
            messages.warning(req,'username already exist')
            return redirect('signup_page')
        
        if password==confirm_password:
            CustomUserModel.objects.create_user(
                username=username,
                email=email,
                password=confirm_password,
                role='staff'
            )
            messages.success(req,'Successfully Created Account')
            return redirect('login_page')
        else:
            messages.warning(req,'Both pass did not match')
            return redirect('signup_page')


    return render(req,'auth/signup.html')

def login_page(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')

        user=authenticate(req,username=username,password=password)

        if user:
            login(req,user)
            messages.success(req,'Successfully logged in')
            return redirect('home_page')
        else:
            messages.warning(req,'Both info did not match')
            return redirect('login_page')

    return render(req,'auth/login.html')


@login_required
def change_pass(req):
    current_user=req.user
    if req.method=='POST':
        old_password=req.POST.get('old_password')
        new_password=req.POST.get('new_password')
        confirm_password=req.POST.get('confirm_password')

        if check_password(old_password,current_user.password):
            if new_password==confirm_password:
                current_user.set_password(new_password)
                current_user.save()
                update_session_auth_hash(req,current_user)
                messages.success(req,'Successfully Changed Pass')
                return redirect('home_page')

    return render(req,'auth/change-pass.html')


@login_required
def logout_page(req):
    logout(req)
    return redirect('login_page')


@login_required
def home_page(req):

    return render(req,'home.html')


@login_required
def dept_list(req):
    all_dept=DepartmentModel.objects.all()

    context={
        'all_dept':all_dept
    }

    return render(req,'department/dept-list.html',context)


@login_required
def add_dept(req):
    if req.method=='POST':
        name=req.POST.get('name')
        location=req.POST.get('location')

        DepartmentModel.objects.create(
            name=name,
            location=location
        )
        return redirect('dept_list')

    return render(req,'department/add-dept.html')


@login_required
def edit_dept(req,id):
    edit_dept=DepartmentModel.objects.get(id=id)
    context={
        'edit_dept':edit_dept
    }
    if req.method=='POST':
        name=req.POST.get('name')
        location=req.POST.get('location')

        edit_dept.name=name
        edit_dept.location=location
        edit_dept.save()
        return redirect('dept_list')
    
    return render(req,'department/edit-dept.html',context)


@login_required
def delete_dept(req,id):
    DepartmentModel.objects.get(id=id).delete()
    return redirect('dept_list')

@login_required
def doctor_list(req):

    all_doctor=DoctorModel.objects.filter(created_by=req.user)

    context={
        'all_doctor':all_doctor
    }

    return render(req,'doctor/doctor-list.html',context)


@login_required
def add_doctor(req):

    dept_data=DepartmentModel.objects.all()

    context={
        'dept_data':dept_data
    }
    if req.method=='POST':
        doc_name=req.POST.get('doc_name')
        username=req.POST.get('username')
        specialization=req.POST.get('specialization')
        phone=req.POST.get('phone')
        email=req.POST.get('email')
        department=req.POST.get('department')


        user_exist=CustomUserModel.objects.filter(username=username).exists()

        dept=DepartmentModel.objects.get(id=department)

        if user_exist:
            messages.warning(req,'Username already exists')
            return redirect('add_doctor')
        
        user=CustomUserModel.objects.create_user(
                username=username,
                email=email,
                password='1234',
                role='doctor',
            )
        
        if user:
            DoctorModel.objects.create(
                doc=user,
                doc_name=doc_name,
                specialization=specialization,
                phone=phone,
                department=dept,
                created_by=req.user,
            )
            messages.success(req,'Successfully Added A Doctor')
            return redirect('doctor_list')

    return render(req,'doctor/add-doctor.html',context)


@login_required
def edit_doctor(req,id):
    dept_data=DepartmentModel.objects.all()
    edit_doctor=DoctorModel.objects.get(id=id)
    context={
        'edit_doctor':edit_doctor,
        'dept_data':dept_data
    }
    if req.method=='POST':
        doc_name=req.POST.get('doc_name')
        specialization=req.POST.get('specialization')
        phone=req.POST.get('phone')
        department=req.POST.get('department')

        dept=DepartmentModel.objects.get(id=department)

        
        edit_doctor.doc_name=doc_name
        edit_doctor.specialization=specialization
        edit_doctor.phone=phone
        edit_doctor.department=dept
        edit_doctor.save()
        return redirect('doctor_list')

    return render(req,'doctor/edit-doctor.html',context)


@login_required
def delete_doctor(req,id):
    DoctorModel.objects.get(id=id).delete()
    return redirect('doctor_list')



@login_required
def pat_list(req):

    all_pat=PatientModel.objects.filter(created=req.user)

    context={
        'all_pat':all_pat
    }

    return render(req,'patient/pat-list.html',context)


@login_required
def add_pat(req):

    doc_data=DoctorModel.objects.all()

    context={
        'doc_data':doc_data
    }

    if req.method=='POST':
        patient_name=req.POST.get('patient_name')
        username=req.POST.get('username')
        age=req.POST.get('age')
        gender=req.POST.get('gender')
        phone=req.POST.get('phone')
        address=req.POST.get('address')
        doctor=req.POST.get('doctor')


        user_exist=CustomUserModel.objects.filter(username=username).exists()

        doctor_info=DoctorModel.objects.get(id=doctor)

        if user_exist:
            messages.warning(req,'Username already exists')
            return redirect('add_pat')
        
        pat_user=CustomUserModel.objects.create_user(
            username=username,
            password='9876',
            role='patient',
        )

        if pat_user:
            PatientModel.objects.create(
                pat=pat_user,
                patient_name=patient_name,
                age=age,
                gender=gender,
                phone=phone,
                address=address,
                doctor=doctor_info,
                created=req.user
            )
            messages.success(req,'Successfully Added A Doctor')
            return redirect('pat_list')

    return render(req,'patient/add-pat.html',context)


@login_required
def edit_pat(req,id):

    edit_pat=PatientModel.objects.get(id=id)
    doc_data=DoctorModel.objects.all()
    context={
        'edit_pat':edit_pat,
        'doc_data':doc_data
    }

    if req.method=='POST':
        patient_name=req.POST.get('patient_name')
        age=req.POST.get('age')
        gender=req.POST.get('gender')
        phone=req.POST.get('phone')
        address=req.POST.get('address')
        doctor=req.POST.get('doctor')

        doctor_info=DoctorModel.objects.get(id=doctor)

        edit_pat.patient_name=patient_name
        edit_pat.age=age
        edit_pat.gender=gender
        edit_pat.phone=phone
        edit_pat.address=address
        edit_pat.doctor=doctor_info
        edit_pat.save()

        return redirect('pat_list')

    return render(req,'patient/edit-pat.html',context)


@login_required
def delete_pat(req,id):
    PatientModel.objects.get(id=id).delete()
    return redirect('pat_list')


@login_required
def appoint_list(req):

    all_appointment=AppointmentModel.objects.filter(creator=req.user)

    context={
        'all_appointment':all_appointment
    }

    return render(req,'appointment/appointment-list.html',context)


@login_required
def add_appoint(req):

    doc_data=DoctorModel.objects.all()
    pat_data=PatientModel.objects.all()
    context={
        'doc_data':doc_data,
        'pat_data':pat_data
    }

    if req.method=='POST':
        patient_information=req.POST.get('patient_information')
        doctor_information=req.POST.get('doctor_information')
        appointment_date=req.POST.get('appointment_date')
        status=req.POST.get('status')

        patient_information=PatientModel.objects.get(id=patient_information)
        doctor_information=DoctorModel.objects.get(id=doctor_information)
        

        AppointmentModel.objects.create(
            patient_information=patient_information,
            doctor_information=doctor_information,
            appointment_date=appointment_date,
            status=status,
            creator=req.user
        )
        messages.success(req,'Successfully Added An Appointment')
        return redirect('appoint_list')
    
    return render(req,'appointment/add-appointment.html',context)


@login_required
def edit_appoint(req,id):
    edit_appoint=AppointmentModel.objects.get(id=id)
    doc_data=DoctorModel.objects.all()
    pat_data=PatientModel.objects.all()
    
    context={
        'doc_data':doc_data,
        'pat_data':pat_data,
        'edit_appoint':edit_appoint,
    }

    if req.method=='POST':
        doctor_information=req.POST.get('doctor_information')
        patient_information=req.POST.get('patient_information')
        appointment_date=req.POST.get('appointment_date')
        status=req.POST.get('status')

        patient_information=PatientModel.objects.get(id=patient_information)
        doctor_information=DoctorModel.objects.get(id=doctor_information)
        
        edit_appoint.patient_information=patient_information
        edit_appoint.doctor_information=doctor_information
        edit_appoint.appointment_date=appointment_date
        edit_appoint.status=status
        edit_appoint.save()
        return redirect('appoint_list')

    return render(req,'appointment/edit-appointment.html',context)


@login_required
def delete_appoint(req,id):
    AppointmentModel.objects.get(id=id).delete()
    return redirect('appoint_list')

@login_required
def doctor_profile(req):
    return render(req,'profile/doctor-profile.html')

@login_required
def patient_profile(req):
    return render(req,'profile/patient-profile.html')