import random
import string
from rest_framework import generics, status
from rest_framework.views import APIView  # Ye import zaroori hai
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings
from .serializers import RegisterSerializer, UserProfileSerializer
from .models import CustomUser, EmailOTP, PendingUser
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from django.contrib.auth import get_user_model
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from utils.translator import translate_text

User = get_user_model()

# 1. Register User + Send OTP
class RegisterView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    authentication_classes = []
    serializer_class = RegisterSerializer

    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        email = request.data.get('email')
        phone = request.data.get('phone')
        password = request.data.get('password')
        fcm_token = request.data.get('fcm_token', '')

        if CustomUser.objects.filter(email=email).exists():
            return Response(
                {"error": "Email already exists. Please login instead."},
                status=status.HTTP_400_BAD_REQUEST
            )

        pending, created = PendingUser.objects.update_or_create(
            email=email,
            defaults={
                "username": username,
                "phone": phone,
                "password": password,
                "fcm_token": fcm_token,
                "otp": str(random.randint(100000, 999999)),
            }
        )

        try:
            send_mail(
                'Verify your SwasthaFlex Account',
                f'Hello {username}, your OTP for SwasthaFlex is: {pending.otp}',
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )
            email_status = "OTP sent to email."
        except Exception as e:
            email_status = f"Failed to send email: {str(e)}"

        return Response({
            "message": "OTP sent successfully!",
            "email_status": email_status
        }, status=status.HTTP_201_CREATED)

# 2. Verify OTP
class VerifyOTPView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        
        if not email or not otp:
            return Response({"error": "Email and OTP are required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            pending = PendingUser.objects.get(email=email, otp=otp)

            user = CustomUser.objects.create_user(
                username=pending.username,
                email=pending.email,
                password=pending.password,
                phone=pending.phone,
                fcm_token=pending.fcm_token,
                is_active=True,
            )

            pending.delete()

            return Response({
                "message": "Account verified successfully!"
            }, status=status.HTTP_200_OK)

        except PendingUser.DoesNotExist:
            return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)
        
# resend otp
class ResendOTPView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        email = request.data.get('email')

        try:
            pending = PendingUser.objects.get(email=email)

            # 🔥 new OTP generate
            pending.otp = str(random.randint(100000, 999999))
            pending.save()

            send_mail(
                'Resend OTP - SwasthaFlex',
                f'Your new OTP is: {pending.otp}',
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )

            return Response({"message": "OTP resent successfully"}, status=200)

        except PendingUser.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

#login view
class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        fcm_token = request.data.get('fcm_token') # 🔥 FCM Token yahan bhi pakda

        # 1. Check if user exists
        try:
            user_exists = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            return Response({"error": "Email not found. Please register first."}, status=status.HTTP_404_NOT_FOUND)

        user = authenticate(username=email, password=password)
        
        if user:
            if not user.is_active:
                return Response({"error": "Your account has been blocked by admin."}, status=status.HTTP_403_FORBIDDEN)
            
            # 🔥 Agar login success hai, toh FCM token save karo
            if fcm_token:
                user.fcm_token = fcm_token
                user.save()
                
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                "token": token.key,
                "username": user.username
            }, status=status.HTTP_200_OK)
        else:
            # Agar user exists hai par authenticate nahi hua, matlab password galat hai
            return Response({"error": "Incorrect password. Please try again."}, status=status.HTTP_401_UNAUTHORIZED)

#Google login 
class GoogleLoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        email = request.data.get('email')
        name = request.data.get('name')
        fcm_token = request.data.get('fcm_token')

        if not email:
            return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

        user, created = User.objects.get_or_create(email=email)

        if created:
            user.username = email.split('@')[0].replace(" ", "_")
            user.set_password(''.join(random.choices(string.ascii_letters + string.digits, k=12)))
            user.is_active = True
            user.save()

        if fcm_token:
            user.fcm_token = fcm_token
            user.save()

        if not user.is_active:
            return Response(
                {"error": "Your account has been blocked by admin."},
                status=status.HTTP_403_FORBIDDEN
            )

        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "token": token.key,
            "username": user.username,
            "is_new_user": created
        }, status=status.HTTP_200_OK)
    
# Editprofile    
class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request):
        serializer = UserProfileSerializer(
            request.user,
            context={'request': request}
        )
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request):
        serializer = UserProfileSerializer(
            request.user,
            data=request.data,
            partial=True,
            context={'request': request}
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Forgot Password
class ForgotPasswordView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        email = request.data.get('email')

        try:
            user = CustomUser.objects.get(email=email)

            otp_obj, _ = EmailOTP.objects.get_or_create(user=user)
            otp_obj.otp = str(random.randint(100000, 999999))
            otp_obj.save()

            send_mail(
                'Reset Password OTP',
                f'Your OTP is: {otp_obj.otp}',
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )

            return Response({"message": "OTP sent successfully"}, status=200)

        except CustomUser.DoesNotExist:
            return Response({"error": "Email not found"}, status=404)
        
# Verify Reset OTP
class VerifyResetOTPView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')

        try:
            user = CustomUser.objects.get(email=email)
            otp_obj = EmailOTP.objects.get(user=user, otp=otp)

            return Response({"message": "OTP verified"}, status=200)

        except:
            return Response({"error": "Invalid OTP"}, status=400)
        
#Reset Password
class ResetPasswordView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        try:
            user = CustomUser.objects.get(email=email)

            user.set_password(password)
            user.save()

            EmailOTP.objects.filter(user=user).delete()

            return Response({"message": "Password reset successful"}, status=200)

        except CustomUser.DoesNotExist:
            return Response({"error": "User not found"}, status=404)