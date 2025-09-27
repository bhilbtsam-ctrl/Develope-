from django import forms
from django.core import serializers
from django.core.serializers import serialize
from django.db.models.expressions import result
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
from django.http import HttpResponse

from . import form
from Site.models import StaffDetails


def IPLTABLE(request):
    return render(request, r"iplpoints\ipl.html")


def Discalc(request):
    return render(request, r"discount form\Discountcal.html")


def Discountprice(request):
    d1 = int(request.GET["original"])
    d2 = int(request.GET["discount"])
    d3 = d1 / 100 * d2
    d4 = d1 - d3
    return render(request, r"discount form\result.html", context={"dis": d3, "tot": d4})


def calc(request):
    return render(request, r"calculator\Calc.html")


def Movie(request):
    return render(request, r"movie details\car.html")


def details(request):
    return render(request, r"movie details\details.html")


def getstaffdetails(request):
    stf = StaffDetails.objects.all()
    return render(request, r"StaffDetails\staffinfo.html", context={"stf": stf})

def StudentInfo(request):
    std = form.StudentDetails()
    return render(request,r"studentDetailsform\studentdetailsform.html",context={"stdInfo":std})


from django.http import HttpResponse
from django.shortcuts import render
from . import form
from .models import StudentRegister   # ✅ import your model

def StudentRegistermodel(request):
    if request.method == "POST":
        if (request.POST.get("stdId") and request.POST.get("stdName") and
            request.POST.get("stdEmail") and request.POST.get("stdAddress") and
            request.POST.get("stdPhoneNo")):

            reg = StudentRegister()   # ✅ use the model, not the view

            reg.stdId = request.POST.get("stdId")
            reg.stdName = request.POST.get("stdName")
            reg.stdEmail = request.POST.get("stdEmail")
            reg.stdAddress = request.POST.get("stdAddress")
            reg.stdPhoneNo = request.POST.get("stdPhoneNo")
            reg.save()

            return HttpResponse("successfully registered <a href='/getstd'> click here</a> ")
        else:
            return HttpResponse("Not Registered Properly!!")

    sInfo = form.StudentDetails()
    return render(request, r"studentDetailsform\studentdetailsform.html", {"stdInfo": sInfo})

def getstudentRegister(request):
    emp=StudentRegister.objects.all()
    data=serializers.serialize("json",emp)
    #return render(request,"CrudApp\\EmployeeRegister.html",context={"emp":emp})
    return HttpResponse(data,content_type="application/json")

def DeleteStudentDetails(request,id):
    emp = StudentRegister.objects.get(id=id)
    emp.delete()
    #return HttpResponse("sucessfully deleted <a href='/getstd'>click here to view</a>")
    return redirect('/getstd')

def UpdateStudentDetails(request, id):
    updatestd = get_object_or_404(StudentRegister, id=id)

    if request.method == "POST":
        updatestd.stdId = request.POST.get("stdId")
        updatestd.stdName = request.POST.get("stdName")
        updatestd.stdEmail = request.POST.get("stdEmail")
        updatestd.stdAddress = request.POST.get("stdAddress")
        updatestd.stdPhoneNo = request.POST.get("stdPhoneNo")
        updatestd.save()

        return HttpResponse("Successfully updated <a href='/getstd'>Click here</a> to view the updated list")

    # For GET requests → render the update form with current values
    return render(request, "CrudApp/updateStdFIle.html", context={'put': updatestd})



