from django.db import models

from django.contrib.auth import get_user_model
User = get_user_model();

class Doctor (models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    specialization = models.CharField(max_length =255,blank=True,null=True)
    phone = models.CharField(max_length=10,blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}({self.specialization})"

class Patient (models.Model):
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name='patients')
    name = models.CharField(max_length=255)
    age = models.PositiveBigIntegerField(null=True,blank=True)
    gender = models.CharField(max_length=20,blank=True,null=True)
    address = models.TextField(blank=True,null=True)
    phone = models.CharField(max_length=30,blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name


class PatientDoctorMapping(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE,related_name='mapping')
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name='mapping')
    assigned_by = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
    assigned_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('patient','doctor')
    

    def __str__(self):
        return f"{self.patient} -> {self.doctor}"