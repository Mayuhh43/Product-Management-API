from django.shortcuts import render

from django.contrib.auth import authenticate

from rest_framework.views import APIView

from rest_framework.response import Response

from . serializers import ProfileSerializer

from rest_framework.authentication import TokenAuthentication

class UserRegisterView(APIView):

    serializer_class = ProfileSerializer

    def post (self,request,*args,**kwargs):

        serializer = self.serializer_class(data = request.data)

        if serializer.is_valid():

            username = serializer.validated_data.get('username')

            profile = serializer.save()


# Create your views here.
