"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from .import views
# --------------------REST-FRAMEWORK-------------------
from .views import*

urlpatterns = [
    path('', views.index, name='index'),
    path('news1', views.news1, name='news1'),
    path('news2', views.news2, name='news2'),
    path('news3', views.news3, name='news3'),
    path('news4', views.news4, name='news4'),
    path('pnews1', views.pnews1, name='pnews1'),
    path('pnews2', views.pnews2, name='pnews2'),
    path('pnews3', views.pnews3, name='pnews3'),
    path('pnews4', views.pnews4, name='pnews4'),
    path('login', views.login, name='login'),
    path("",views.send_verification_email, name="send_email"),
    path('verify_email', views.verify_email, name="verify_email"),
    path('forget_password', views.forget_password, name='forget_password'),
    path('confirm_password', views.confirm_password, name='confirm_password'),
    path('logout', views.logout, name='logout'),
    path('register', views.register, name='register'),
    path('contact', views.contact, name='contact'),
    path('books', views.books, name='books'),
    path('', views.book_home, name='book_home'),
    path('books?<str:letter>', views.books, name='filter_books_by_letter'),
    path('journals', views.journals, name='journals'),
    path('journals/<int:pk>/', views.journal_detail, name='journal_detail'),
    path('journals/<int:issue_id>/', views.journals, name='journals'),
    # path('journals?<str:letter>', views.journals, name='filter_journals_by_letter'),
    path('search', views.search, name="search"),
    path('courses', views.courses, name='courses'),
    path('diploma', views.diploma, name="diploma"),
    path('certificate', views.certificate, name='certificate'),
    path('Associate_degree', views.Associate_degree, name='Associate_degree'),
    path('interview', views.interview, name='interview'),
    path('enrollform', views.enrollform, name='enrollform'),
    path('presentation', views.presentation, name="presentation"),
    path('presentation_intro', views.presentation_intro, name='presentation_intro'),
    path('section1', views.section1, name='section1'),
    path('section2', views.section2, name='section2'),
    path('conclusion', views.conclusion, name='conclusion'),
    path('redem', views.redem, name='redem'),
    path('conference', views.conference, name='conference'),
    path('register_event', views.register_event, name='register_event'),
    path('submit_your_research', views.submit_your_research, name='submit_your_research'),
    path('my_submissions', views.my_submissions, name='my_submissions'),
    path('article_guidelines', views.article_guidelines, name='article_guidelines'),
    path('article_guidelines_new', views.article_guidelines_new, name='article_guidelines_new'),
    path('data_guidelines', views.data_guidelines, name='data_guidelines'),
    path('poster_slides', views.poster_slides, name='poster_slides'),
    path('document_guidelines', views.document_guidelines, name='document_guidelines'),
    path('article_processing_charges', views.article_processing_charges, name='article_processing_charges'),
    path('peer_review', views.peer_review, name='peer_review'),
    path('peer_reviewing_tips', views.peer_reviewing_tips, name='peer_reviewing_tips'),
    path('find_article_reviewers', views.find_article_reviewers, name='find_article_reviewers'),
    path('how_it_works', views.how_it_works, name='how_it_works'),
    path('reviewers', views.reviewers, name='reviewers'),
    path('editors', views.editors, name='editors'),
    path('policies', views.policies, name='policies'),
    path('news_room', views.news_room, name='news_room'),
    path('editors_login', views.editors_login, name='editors_login'),
    path('reviewers_login', views.reviewers_login, name='reviewers_login'),
    path('membership', views.membership, name='membership'),
    path('admin_login', views.admin_login, name='admin_login'),
    path('user_login', views.user_login, name='user_login'),
    path('incentives', views.incentives, name='incentives'),
    # path('archive/<int:issue_id>/', views.archive_detail, name='archive_detail'),
    path('download_pdf/<int:journal_id>/', views.download_pdf, name='download_pdf'),
    path('view_html/<int:journal_id>/', views.view_html, name='view_html'),
    path('view_abstract/<int:journal_id>/', views.view_abstract, name='view_abstract'),
    path('view_thumbnails/<int:journal_id>/', views.view_thumbnails, name='view_thumbnails'),
    path('related_content/<int:journal_id>/', views.related_content, name='related_content'),
    path('supplemental_material/<int:journal_id>/', views.supplemental_material, name='supplemental_material'), 
    
    # --------------REST-FRAMEWORK URLS--------------
    path('user/',user_view.as_view()),
    path('user/<int:id>', user_view.as_view()),
    path('contact/', contact_view.as_view()),
    path('contact/<int:id>', contact_view.as_view()),

]
