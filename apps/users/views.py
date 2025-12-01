from rest_framework import status
from rest_framework import viewsets
from rest_framework import permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404


from apps.users.constants import CREATE, USER_DELETE_SUCCESS
from apps.users.models import User, UserAddress
from apps.users.serializers import UserSerializer, UserAddressSerializer, UserTokenObtainPairSerializer



class UserViewset(viewsets.ModelViewSet):

    queryset = User.objects.filter(is_active=True)
    serializer_class = UserSerializer
    filterset_fields = ['email', 'phone', 'created_at']

    def get_permissions(self):
        if self.action == CREATE:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
    
    def destroy(self, request, pk=None):

        user = get_object_or_404(self.get_queryset(), pk=pk)

        user.is_active = False
        user.save(update_fields=['is_active'])

        return Response({"message": USER_DELETE_SUCCESS}, status=status.HTTP_204_NO_CONTENT)


class UserAddressViewset(viewsets.ModelViewSet):

    queryset = UserAddress.objects.all()
    serializer_class = UserAddressSerializer
    filterset_fields = ['user']


class UserTokenObtainPairView(APIView):

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = UserTokenObtainPairSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.save()

        return Response(data, status=status.HTTP_200_OK)
