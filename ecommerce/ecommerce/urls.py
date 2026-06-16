from django.urls import path,include


urlpatterns=[

    path(
        'api/',
        include('store.urls')
    )

]

from rest_framework_simplejwt.views import (
TokenObtainPairView,
TokenRefreshView
)


urlpatterns=[

  path(
'api/login/',
  TokenObtainPairView.as_view()
 ),

  path(
 'api/token/refresh/',
 TokenRefreshView.as_view()
 ),


  path(
 'api/',
  include('store.urls')
  )
  
   


 

  ]
 


 