from django.urls import path
from .views import ForgotPasswordView, GoogleLoginView, LoginView, RegisterView, ResendOTPView, ResetPasswordView, UserProfileView, VerifyOTPView, VerifyResetOTPView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='auth_register'), # register
    path('verify-otp/', VerifyOTPView.as_view(), name='verify_otp'), # otp 
    path('login/', LoginView.as_view(), name='login'), # login 
    path('google-login/', GoogleLoginView.as_view(), name='google_login'), # google login
    path('profile/', UserProfileView.as_view(), name='user_profile'), # edit profile
    path('resend-otp/', ResendOTPView.as_view(), name='resend_otp'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot_password'),
    path('verify-reset-otp/', VerifyResetOTPView.as_view(), name='verify_reset_otp'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),
]