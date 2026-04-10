from django.db import models

class Company(models.Model):
    company_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    about=models.TextField()
    type=models.CharField(max_length=100,choices=(
        ('IT','IT'),('SOFTWARE','SOFTWARE'),('NON IT','NON IT'),('MOBILE PHONE','MOBILE PHONE')
        
    ))
    added=models.DateTimeField(auto_now=True)
    active=models.BooleanField(default=True)
    def __str__(self):
       return self.name
   


class Employee(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    about=models.CharField(max_length=100)
    poition=models.CharField(max_length=100,choices=(
        ('Manager','manager'),('Software','Software Developer'),
        ('Project Leader','pl')
        ))
    
    
    company=models.ForeignKey(Company,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name+self.location
    
