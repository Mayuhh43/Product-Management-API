from django.shortcuts import render


from . models import Product

from . serializers import ProductSerializers

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import AllowAny,IsAuthenticated,IsAdminUser,IsAuthenticatedOrReadOnly

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView


class ProductListCreateView(ListCreateAPIView):

     query_set = Product.objects.all()

     serializer_class=ProductSerializers

     authentication_classes =[TokenAuthentication]

     permission_classes = [IsAuthenticated]

class ProductRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

     lookup_field = 'id'

     query_set = Product.objects.all()

     serializer_class=ProductSerializers

     authentication_classes =[TokenAuthentication]

     permission_classes = [IsAuthenticated]








