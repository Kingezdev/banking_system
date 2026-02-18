from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import *


# Create your views here.

class CreateAccountView(APIView):
    def post(self, request):
        serializer = CreateAccountSerializer(data=request.data)
        if serializer.is_valid():
            account = serializer.save()
            return Response({
                "card_number": account.card_number,
                "balance": account.balance
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            account = serializer.validated_data['account']
            return Response({
                "message": "Login successful",
                "balance": account.balance
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TransactionView(APIView):
    def post(self, request):
        serializer = TransactionSerializer(data=request.data)
        if serializer.is_valid():
            transaction = serializer.save()
            return Response({
                "message": "Transaction successful",
                "new_balance": transaction.account.balance
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

