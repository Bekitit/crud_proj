"""
URL configuration for crud project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from library.views import books,delete_book,edit_book,borrow,delete_borrow,edit_borrow,authors,delete_authors,edit_authors,publishers,edit_publisher,delete_publisher,categories,edit_category,delete_category,home


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home_url'),
    path('books/', books, name='books_url'),
    path('delete-book/<int:id>/',delete_book,name='delete_book_url'),
    path('edit-book/<int:id>/',edit_book,name='edit_book_url'),
    path('borrows',borrow,name='borrow_url'),
    path('delete-borrow/<int:id>/',delete_borrow,name='delete_borrow_url'),
    path('edit-borrow/<int:id>/',edit_borrow,name='edit_borrow_url'),
    path('authors',authors,name='authors_url'),
    path('delete-author/<int:id>/',delete_authors,name='delete_author_url'),
    path('edit-author/<int:id>/',edit_authors,name='edit_author_url'),
    path('publishers',publishers,name='publishers_url'),
    path('delete-publisher/<int:id>/',delete_publisher,name='delete_publisher_url'),
    path('edit-publisher/<int:id>/',edit_publisher,name='edit_publisher_url'),
    path('categories',categories,name='categories_url'),
    path('delete-category/<int:id>/',delete_category,name='delete_category_url'),
    path('edit-category/<int:id>/',edit_category,name='edit_category_url'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
