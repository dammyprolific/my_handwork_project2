from rest_framework import serializers
from MyApps.models import User  # Adjust the import based on your actual User model location

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data['email'],
            # password=validated_data['password']  # WARNING: plain text!
        )
        user.set_password(validated_data['password'])  # Use set_password to hash the password
        user.save()
        return user