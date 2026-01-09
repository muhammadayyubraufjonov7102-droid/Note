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
        username=validated_data['username'],
        password=validated_data['password']
        return User.objects.create(username=username, password=password)
        

class NoteSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    class Meta:
        model = Note
        fields = ['id', 'user', 'title', 'content','created_at']
        
class LoginDto(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()