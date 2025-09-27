from django import forms


class StudentDetails(forms.Form):
    stdId = forms.IntegerField()
    stdName = forms.CharField(max_length=15)
    stdEmail = forms.EmailField()
    stdAddress = forms.CharField(max_length=30)
    stdPhoneNo = forms.IntegerField()