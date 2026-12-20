from django.urls import path

from .views import (
    index, post_detail, category_posts, profile, edit_profile,
    CreatePostView, EditPostView, DeletePostView,
    add_comment, EditCommentView, DeleteCommentView,
)

app_name = 'blog'

urlpatterns = [
    path('', index, name='index'),
    path('posts/create/', CreatePostView.as_view(), name='create_post'),
    path('posts/<int:post_id>/', post_detail, name='post_detail'),
    path('posts/<int:post_id>/edit/', EditPostView.as_view(),
         name='edit_post'),
    path('posts/<int:post_id>/delete/', DeletePostView.as_view(),
         name='delete_post'),
    path('posts/<int:post_id>/comment/', add_comment, name='add_comment'),
    path('posts/<int:post_id>/edit_comment/<int:comment_id>/',
         EditCommentView.as_view(), name='edit_comment'),
    path('posts/<int:post_id>/delete_comment/<int:comment_id>/',
         DeleteCommentView.as_view(), name='delete_comment'),
    path('category/<slug:category_slug>/', category_posts,
         name='category_posts'),
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('profile/<str:username>/', profile, name='profile'),
]
