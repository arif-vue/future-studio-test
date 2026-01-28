from django.urls import path
from .views import factorial_view

urlpatterns=[
    path('factorial/<int:n>/',factorial_view),
]
