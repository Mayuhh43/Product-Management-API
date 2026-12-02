from django.urls import path

from . import views

urlpatterns = [

    path('product/',views.ProductListCreateView.as_view()),
    path('product/<int:id>/',views.ProductRetrieveUpdateDestroyView.as_view())

]