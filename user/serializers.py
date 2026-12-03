from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import serializers
 
class UserSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(
        source='userprofile.phone',
        read_only=True, allow_null=True)
    profile_url = serializers.SerializerMethodField()
 
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name',
                  'last_name', 'phone', 'profile_url']
        read_only_fields = ['id', 'username']
 
    def get_profile_url(self, obj):
        return reverse('user:user_profile', args=[obj.username])
