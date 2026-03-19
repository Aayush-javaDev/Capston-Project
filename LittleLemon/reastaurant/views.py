import json

from django.http import HttpResponse
from django.shortcuts import render
from django.http import JsonResponse
from .models import MenuItem, Menu, Booking
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import serializers
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from .serializer import MenuItemSerializer, MenuSerializer, BookingSerializer

def home(request):
    return render(request, 'index.html') 

def api_test(request):
    return HttpResponse("API Working")


    
class MenuListView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        items = MenuItem.objects.all()
        serializer = MenuItemSerializer(items, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MenuItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

class MenuDetailView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, id):
        return MenuItem.objects.get(id=id)

    def put(self, request, id):
        item = self.get_object(id)
        serializer = MenuItemSerializer(item, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    def delete(self, request, id):
        item = self.get_object(id)
        item.delete()
        return Response({'message': 'Deleted'})
    
class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer