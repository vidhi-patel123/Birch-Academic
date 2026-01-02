from rest_framework import serializers
from .models import*

class User_serializer(serializers.ModelSerializer):

    class Meta:
        model = User
        # fields = "__all__"
        fields = ['id', 'name', 'email']

class Contact_serializer(serializers.ModelSerializer):

    class Meta:
        model = Contact
        fields = "__all__"
