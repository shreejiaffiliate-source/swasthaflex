from rest_framework import serializers
from .models import CustomUser

# Register 
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ('id', 'username', 'email', 'password', 'phone', 'fitness_level', 'fcm_token')

    def create(self, validated_data):
        # Password ko hash karke save karne ke liye create_user use karte hain
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            phone=validated_data.get('phone', ""),
            fitness_level=validated_data.get('fitness_level', ""),
            fcm_token=validated_data.get('fcm_token', "")
        )
        return user
    
# UserProfile
class UserProfileSerializer(serializers.ModelSerializer):
    profile_picture_url = serializers.SerializerMethodField()

    class Meta:
        model = CustomUser
        fields = (
            'id',
            'username',
            'email',
            'phone',
            'full_name',
            'profile_picture',
            'profile_picture_url',
            'age',
            'gender',
            'height',
            'weight',
            'fitness_level',
            'daily_goal',
            'primary_goal',
        )
        read_only_fields = ('id','email')

    def get_profile_picture_url(self, obj):
        request = self.context.get('request')
        if obj.profile_picture and request:
            return request.build_absolute_uri(obj.profile_picture.url)
        return None