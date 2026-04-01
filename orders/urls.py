from django.urls import path
from . import views

urlpatterns = [
    path('', views.place_order, name="place_order"),
    path('payments/', views.payments, name="payments"),
    path('pay/', views.payments_success, name="payments_success"),
     path('tracking/',views.tracking,name="tracking"),
]