from django.contrib import admin

from .models import StaffDetails, StudentRegister

# Register your models here.
admin.site.register(StaffDetails)
admin.site.register(StudentRegister)
