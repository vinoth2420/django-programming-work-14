from django.shortcuts import render

# Create your views here.

from app.models import *

def insert_dept(request):
    dno=int(input('enter deptno:'))
    dn=input('enter dept name:')
    dl=input('enter dept loc:')
    Tdo=Dept.objects.get_or_create(deptno=dno,dname=dn,loc=dl)

