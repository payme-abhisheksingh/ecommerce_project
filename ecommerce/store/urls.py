from django.urls import path

from .views import (
    products,
    product_detail,
    register,
    payment,
    cart,
    create_order
)


from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)



urlpatterns = [


    # Products
    path(
        'products/',
        products
    ),


    path(
        'products/<int:id>/',
        product_detail
    ),



    # Register
    path(
        'register/',
        register
    ),



    # JWT Login
    path(
        'login/',
        TokenObtainPairView.as_view()
    ),



    # JWT Refresh
    path(
        'token/refresh/',
        TokenRefreshView.as_view()
    ),



    # Cart
    path(
        'cart/',
        cart
    ),



    # Orders
    path(
        'orders/',
        create_order
    ),



    # Payment
    path(
        'payment/',
        payment
    ),

]