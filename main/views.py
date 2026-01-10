from django.shortcuts import render
# from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import RetrieveUpdateDestroyAPIView, CreateAPIView, ListAPIView
from rest_framework.views import APIView
from django.contrib.auth import authenticate 
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated

from .models import Note
from .serializers import NoteSerializer, LoginDto, SignUpSerializer

# class NoteModelViewSet(ModelViewSet):
#     queryset = Note.objects.all()
#     serializer_class = NoteSerializer

class SignUpView(CreateAPIView):
    serializer_class = SignUpSerializer

class NoteCreateView(CreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class NoteListView(ListAPIView):
    erializer_class = NoteSerializer
    queryset = Note.objects.all()


class NoteDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    queryset = Note.objects.all()
    
