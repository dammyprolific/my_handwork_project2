
from rest_framework import generics
from .models import User
from .serializer import UserSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = []  # Registration should be open

    def post(self, request, *args, **kwargs):
        data = request.data
        users = self.objects.create_user(
            username=data.get('username'),
            email=data.get('email'),
            phone=data.get('phone'),
            password=data.get('password'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name')
        )
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # def post(self, request, *args, **kwargs):
    #     serializer = self.get_serializer(data=request.data)
    #     if serializer.is_valid():
    #         user = serializer.save()
    #         return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Create your views here.
