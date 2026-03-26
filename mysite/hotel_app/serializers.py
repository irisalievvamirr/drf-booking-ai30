from rest_framework import serializers
from .models import UserProfile, Country, City, Hotel, Service, ImageHotel, ImageRoom, Room, Review, BookingHotel

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username']

class CountryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name', 'country_image']


class CityListSerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image']

class ServiceSerializers(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'service_name']

class ReviewSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()
    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']

class HotelListSerializers(serializers.ModelSerializer):
    city = CityListSerializers()
    country = CountryListSerializers()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_reviews = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_image', 'hotel_name', 'city', 'country', 'get_avg_rating', 'get_count_reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_reviews(self, obj):
        return obj.get_count_reviews()

class HotelSimpleSerializers(serializers.ModelSerializer):
    owner = UserProfileSerializers()
    service = ServiceSerializers(many=True)
    reviews = ReviewSerializers(read_only=True, many=True)
    class Meta:
        model = Hotel
        fields = ['country', 'city', 'hotel_name', 'hotel_image', 'address', 'service', 'owner', 'description', 'reviews']

class CityDetailSerializers(serializers.ModelSerializer):
    hotel_city = HotelSimpleSerializers(read_only=True, many=True)
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image', 'hotel_city']

class CountryDetailSerializers(serializers.ModelSerializer):
    hotel_country = HotelSimpleSerializers(read_only=True, many=True)
    class Meta:
        model = Country
        fields = ['id', 'country_name', 'country_image', 'hotel_country']

class ImageHotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageHotel
        fields = '__all__'

class RoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

class ImageRoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageRoom
        fields = '__all__'

class BookingHotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = BookingHotel
        fields = '__all__'

class HotelDetailSerializers(serializers.ModelSerializer):
    city = CityListSerializers()
    country = CountryListSerializers()
    owner = UserProfileSerializers()
    service = ServiceSerializers(many=True)
    images_hotel = ImageHotelSerializers(read_only=True, many=True)
    reviews = ReviewSerializers(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_reviews = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_image', 'hotel_name', 'city', 'country', 'description', 'service', 'owner',
                    'address', 'reviews', 'images_hotel', 'get_avg_rating', 'get_count_reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_reviews(self, obj):
        return obj.get_count_reviews()
