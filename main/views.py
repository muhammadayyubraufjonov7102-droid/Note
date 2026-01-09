from django.shortcuts import render
# from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateAPIView, CreateAPIView
from rest_framework.views import APIView
from django.contrib.auth import authenticate 
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Note
from .serializers import NoteSerializer, LoginDto, SignUpSerializer

# class NoteModelViewSet(ModelViewSet):
#     queryset = Note.objects.all()
#     serializer_class = NoteSerializer

class SignUpView(CreateAPIView):
    serializer_class = SignUpSerializer

class NoteCreateView(ListCreateAPIView):
    serializer_class = NoteSerializer
    queryset = Note.objects.all()

class NoteDetailView(RetrieveUpdateAPIView):
    serializer_class = NoteSerializer
    queryset = Note.objects.all()
    
