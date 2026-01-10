from rest_framework import serializers
from django.contrib.auth import get_user_model

from .models import Note

User = get_user_model()

class SignUpSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username', 'password']
        
        
    def create(self, validated_data):
        username=validated_data["username"]
        password=validated_data["password"]
        user = User(username=username)
        user.set_password(password)
        user.save()
        return user
        

class NoteSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username', read_only=True)
    class Meta:
        model = Note
        fields = ['id', 'user', 'title', 'content','created_at']
        
class LoginDto(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()