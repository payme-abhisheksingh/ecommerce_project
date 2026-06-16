from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Product, Category, Cart, Order



class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = "__all__"




class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = "__all__"




class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            "username",
            "password"
        ]


    def create(self, data):

        user = User.objects.create_user(

            username=data['username'],

            password=data['password']

        )

        return user





class CartSerializer(serializers.ModelSerializer):

    class Meta:

        model = Cart

        fields = "__all__"





class OrderSerializer(serializers.ModelSerializer):

    class Meta:

        model = Order

        fields = "__all__"