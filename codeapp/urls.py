from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('category/<str:foo>', views.category, name='category'),
    path('product/<int:pk>',views.product, name='product'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('logout_page/', views.log, name='log'),
    path('wishlist/', views.view_wishlist , name='wishlist_view'), 
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    path('search/',views.search, name='search'),



    
    
]
