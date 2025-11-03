# from django.urls import path
# from .import views

# urlpatterns = [
#     path('home/', views.home_page, name="home"),
#     path('about/',views.about_page, name='about'),
#     path('data/',views.data_page, name='data')
#     path('data/del/<int:id>',views.delete_data, name='delete-data')


# ]

from django.urls import path
from . import views



urlpatterns = [
    path('home/', views.home_page, name="home"),
    path('about/', views.about_page, name='about'),
    path('data/', views.data_page, name='data'),
    path('data/del/<int:id>/', views.delete_data, name='delete-data'),
    path('data/view/<int:id>/', views.view_data, name='data-view'),
    path('data/edit/<int:id>/', views.edit_mobile, name='edit-mobile'),

   
]
