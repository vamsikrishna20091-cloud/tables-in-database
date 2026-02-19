from django.db import models

# Create your models here.
class Dept(models.Model):
    deptno = models.IntegerField(primary_key=True)
    dname = models.CharField(max_length=100, null=False)
    loc = models.CharField(max_length=100, null=False)

class Emp(models.Model):
    empno = models.IntegerField(primary_key=True)
    ename = models.CharField(max_length=100, null=False)
    job = models.CharField(max_length=100, null=False)
    mgr = models.IntegerField(null=True)
    hiredate = models.DateField(null=False)
    sal = models.IntegerField(null=False)
    comm = models.IntegerField(null=True)
    deptno = models.ForeignKey(Dept, on_delete=models.CASCADE)

class Salgrade(models.Model):
    grade = models.IntegerField()
    lowsal = models.IntegerField()
    highsal = models.IntegerField()
