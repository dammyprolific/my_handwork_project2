from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone',
                  'password','first_name', 'last_name', 
                  'date_joined', 'is_active']
       
        