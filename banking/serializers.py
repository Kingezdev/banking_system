
from rest_framework import serializers
from .models import Account, Transaction, Customer

class CreateAccountSerializer(serializers.Serializer):
    name = serializers.CharField()
    address = serializers.CharField()
    email = serializers.EmailField()
    phone = serializers.CharField()
    account_type = serializers.ChoiceField(choices=Account.ACCOUNT_TYPES)
    pin = serializers.CharField(write_only=True)
    initial_deposit = serializers.DecimalField(max_digits=12, decimal_places=2)

    def create(self, validated_data):
        customer = Customer.objects.create(
            name=validated_data['name'],
            address=validated_data['address'],
            email=validated_data['email'],
            phone=validated_data['phone']
        )

        account = Account.objects.create(
            customer=customer,
            account_type=validated_data['account_type'],
            balance=validated_data['initial_deposit']
        )

        account.set_pin(validated_data['pin'])
        account.save()

        return account
    
class LoginSerializer(serializers.Serializer):
    card_number = serializers.UUIDField()
    pin = serializers.CharField()

    def validate(self, data):
        try:
            account = Account.objects.get(card_number=data['card_number'])
        except Account.DoesNotExist:
            raise serializers.ValidationError("Invalid card number")

        if not account.check_pin(data['pin']):
            raise serializers.ValidationError("Invalid PIN")

        data['account'] = account
        return data
    
class TransactionSerializer(serializers.Serializer):
    account_id = serializers.IntegerField()
    transaction_type = serializers.ChoiceField(choices=Transaction.TRANSACTION_TYPES)
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)

    def validate(self, data):
        account = Account.objects.get(id=data['account_id'])

        if data['transaction_type'] == 'WITHDRAW':
            if data['amount'] > account.balance:
                raise serializers.ValidationError("Insufficient funds")

        data['account'] = account
        return data

    def create(self, validated_data):
        account = validated_data['account']
        amount = validated_data['amount']

        if validated_data['transaction_type'] == 'DEPOSIT':
            account.balance += amount
        else:
            account.balance -= amount

        account.save()

        transaction = Transaction.objects.create(
            account=account,
            transaction_type=validated_data['transaction_type'],
            amount=amount
        )

        return transaction


