from django.urls import path, include
from . import views
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("api/note/create/",views.NoteCreateView.as_view(), name="create-note"),
    path("api/notes/<int:pk>", views.NoteDetailView.as_view(), name="detail-note"),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path("api/signup/", views.SignUpView.as_view(), name="signup"),

]
