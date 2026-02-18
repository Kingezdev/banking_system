from django.urls import path
from .views import *

urlpatterns = [
    path('create-account/', CreateAccountView.as_view()),
    path('login/', LoginView.as_view()),
    path('transaction/', TransactionView.as_view()),
]
