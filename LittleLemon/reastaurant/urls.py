from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookingViewSet, home, api_test, MenuListView, MenuDetailView, MenuViewSet
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register(r'menu', MenuViewSet)
router.register(r'booking', BookingViewSet)

urlpatterns = [
    # path('', home),
    path('', include(router.urls)),
    path('api-token-auth/', obtain_auth_token),
    path('test/', api_test),
    path('menu/', MenuListView.as_view()),
    path('menu/<int:id>/', MenuDetailView.as_view()),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
]