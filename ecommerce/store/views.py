from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

import razorpay
from django.conf import settings

from .models import Product, Cart, Order

from .serializers import (
    ProductSerializer,
    RegisterSerializer,
    CartSerializer,
    OrderSerializer
)



# Product GET + POST API

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def products(request):

    if request.method == "GET":

        products = Product.objects.all()

        serializer = ProductSerializer(
            products,
            many=True
        )

        return Response(serializer.data)



    if request.method == "POST":

        serializer = ProductSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)


        return Response(serializer.errors)





# Product Update + Delete API

@api_view(['PUT','DELETE'])
@permission_classes([IsAuthenticated])
def product_detail(request,id):

    product = Product.objects.get(id=id)


    if request.method == "PUT":

        serializer = ProductSerializer(
            product,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)


        return Response(serializer.errors)



    if request.method == "DELETE":

        product.delete()

        return Response(
            {
                "message":"deleted"
            }
        )





# User Registration API

@api_view(['POST'])
def register(request):

    serializer = RegisterSerializer(
        data=request.data
    )


    if serializer.is_valid():

        serializer.save()

        return Response(
            {
                "message":"user created"
            }
        )


    return Response(serializer.errors)





# Cart API

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def cart(request):


    if request.method == "GET":

        data = Cart.objects.filter(
            user=request.user
        )

        serializer = CartSerializer(
            data,
            many=True
        )

        return Response(serializer.data)



    if request.method == "POST":

        Cart.objects.create(

            user=request.user,

            product_id=request.data['product'],

            quantity=request.data['quantity']

        )


        return Response(
            {
                "message":"added to cart"
            }
        )





# Order API

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order(request):


    order = Order.objects.create(

        user=request.user,

        product_id=request.data['product'],

        quantity=request.data['quantity']

    )


    serializer = OrderSerializer(order)


    return Response(serializer.data)





# Razorpay Payment API

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def payment(request):


    client = razorpay.Client(

        auth=(

            settings.RAZORPAY_KEY_ID,

            settings.RAZORPAY_KEY_SECRET

        )

    )


    order = client.order.create({

        "amount": request.data['amount'],

        "currency": "INR",

        "payment_capture": 1

    })


    return Response(
        {
            "order_id": order['id'],
            "amount": order['amount'],
            "currency": order['currency']
        }
    )
    def home():
    return "Home Page v2 - updated from app-v2"