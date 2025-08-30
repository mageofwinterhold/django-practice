from django.urls import path
from .views import Answer

urlpatterns = [

    path('',Answer.as_view(),name='t')
]