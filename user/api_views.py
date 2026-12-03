from django.contrib.auth.models import User
from django.db.models import Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import UserSerializer
 
@api_view(['GET'])
def user_list(request):
    q = request.GET.get('q', '').strip()
    users = User.objects.all()
    if q:
        users = users.filter(
            Q(username__icontains=q) |
            Q(first_name__icontains=q) |
            Q(last_name__icontains=q))
    return Response(UserSerializer(users, many=True).data)
 
@api_view(['GET', 'PATCH'])
def me(request):
    if request.method == 'PATCH':
        serializer = UserSerializer(
            request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
    return Response(UserSerializer(request.user).data)
