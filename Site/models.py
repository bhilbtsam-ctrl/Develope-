from django.db import models

# Create your models here.
class StaffDetails(models.Model):
    staffId=models.IntegerField()
    staffName=models.CharField(max_length=20)
    staffEmail=models.EmailField(max_length=20)
    staffAddress=models.CharField(max_length=30)
    staffSalary=models.IntegerField()
    def __str__(self):
        return self.staffName

class StudentRegister(models.Model):
    stdId = models.IntegerField()
    stdName = models.CharField(max_length=15)
    stdEmail = models.EmailField()
    stdAddress = models.CharField(max_length=30)
    stdPhoneNo = models.IntegerField()

    def __str__(self):
        return self.stdName

