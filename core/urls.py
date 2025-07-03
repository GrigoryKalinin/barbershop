from django.urls import path
from core import views

urlpatterns = [
    path('', views.LandingPageView.as_view(), name='landing'),
    path('thanks/', views.ThanksView.as_view(), name='thanks'),
    path('orders/', views.OrderListView.as_view(), name='orders_list'),
    path('orders/<int:order_id>/', views.OrderDetailView.as_view(), name='order_detail'),
    path('services/create/', views.ServiceCreateView.as_view(), name='service_create'),
    path('review/create/', views.ReviewCreateView.as_view(), name='create_review'),
    path('master/<int:master_id>/', views.MasterDetailView.as_view(), name='master_detail'),
    path('api/master-info/', views.MastersServicesAjaxView.as_view(), name='get_master_info'),
    path('order/create/', views.OrderCreateView.as_view(), name='order_create'),
    path('api/services/<int:master_id>/', views.MasterInfoAjaxView.as_view(), name='get_services_by_master'),
    path('services/', views.ServicesListView.as_view(), name='services_list'),
]

