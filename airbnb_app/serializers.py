from .models import *
from rest_framework import serializers

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserProfileRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','age','username','user_role','user_avatar']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'

class RulesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rules
        fields = '__all__'

class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ['id','name']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    guest = UserProfileListSerializer(read_only=True)
    property = serializers.StringRelatedField()
    class Meta:
        model = Review
        fields = ['property','guest','rating','comment','rating','created_date']

class ReviewSimpleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Review
        fields = ['rating','comment']

class PropertyListSerializer(serializers.ModelSerializer):
    city = serializers.StringRelatedField()
    price_two_night = serializers.SerializerMethodField()
    rating = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = ['id','price_two_night','city','rating']

    def get_price_two_night(self, obj):
        return obj.get_price_two_night()

    def get_rating(self, obj):
        return obj.get_rating()


class PropertyDetailSerializer(serializers.ModelSerializer):
    city = serializers.StringRelatedField()
    owner = UserProfileListSerializer(read_only=True)
    property_images = PropertyImageSerializer(many=True, read_only=True)
    amenities = serializers.StringRelatedField(many=True)
    rules = serializers.StringRelatedField(many=True)
    reviews = ReviewSimpleSerializer(many=True, read_only=True)
    price_two_night = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = ['id','title','description','price','city','property_type','rules','max_guests',
                  'bedrooms','bathrooms','amenities','property_images','owner','reviews'
                  ,'created_date','price_two_night']

    def get_price_two_night(self, obj):
        return obj.get_price_two_night()



class BookingSerializer(serializers.ModelSerializer):
    property = serializers.StringRelatedField()
    guest = UserProfileListSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = ['property','guest']


