from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.
@api_view(['POST'])
def home(request):
    data=request.data
    name=data.get('name')
    age=data.get('age')
    message=f"Hello {name}, and your age: {age}"
    return Response({'message':message})