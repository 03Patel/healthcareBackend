from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Patient,Doctor,PatientDoctorMapping
from django.contrib.auth.password_validation import validate_password
from rest_framework.validators import UniqueValidator

class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True,validators=[UniqueValidator(queryset=User.objects.all())] )
    password = serializers.CharField(write_only=True,required=True,validators=[validate_password])
    name = serializers.CharField(write_only=True,required=True)
    class Meta:
        model = User
        fields = ('name', 'email', 'password')

    def create(self, validated_data):

        name = validated_data.pop('name')
        email = validated_data.pop('email')
        password = validated_data.pop('password')
        user = User.objects.create_user(username=name, email=email, password=password, first_name=name)
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'first_name', 'email')

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ('id', 'created_at')

class PatientSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)

    class Meta:
        model = Patient
        fields = ('id', 'owner', 'name', 'age', 'gender', 'address', 'phone', 'created_at')
        read_only_fields = ('id', 'owner', 'created_at')

class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient = serializers.PrimaryKeyRelatedField(queryset=Patient.objects.all())
    doctor = serializers.PrimaryKeyRelatedField(queryset=Doctor.objects.all())
    assigned_by = UserSerializer(read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ('id', 'patient', 'doctor', 'assigned_by', 'assigned_at')
        read_only_fields = ('id', 'assigned_by', 'assigned_at')

    def validate(self, attrs):
        request = self.context.get('request')
        patient = attrs.get('patient')
        if request and hasattr(request, 'user'):
            if patient.owner != request.user:
                raise serializers.ValidationError("You can only assign doctors to your own patients.")
        return attrs