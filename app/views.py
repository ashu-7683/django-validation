from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
from app.forms import *
# Create your views here.
def ins_valid(request):
    ESFO=StudentForm()
    d={'ESFO':ESFO}
    if request.method=='POST':
        SFO=StudentForm(request.POST)
        if SFO.is_valid():
            stname=SFO.cleaned_data['stname']
            stage=SFO.cleaned_data['stage']
            stemail=SFO.cleaned_data['stemail']
            SO=Student.objects.get_or_create(stname=stname,stage=stage,stemail=stemail)
            if SO[1]:
                return HttpResponse('data inserted successfully')
            else:
                return HttpResponse('data already exists')
        else:
            return HttpResponse('invalid data')
    return render(request,'ins_valid.html',d)

