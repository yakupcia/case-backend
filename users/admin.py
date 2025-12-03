from django.contrib import admin
from users.models import User, Post, Comment, Album, Photo, Todo


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'username', 'email']
    search_fields = ['name', 'username', 'email']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'title']
    list_filter = ['user']
    search_fields = ['title', 'body']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'post', 'name', 'email']
    list_filter = ['post']
    search_fields = ['name', 'email', 'body']


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'title']
    list_filter = ['user']
    search_fields = ['title']


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['id', 'album', 'title']
    list_filter = ['album']
    search_fields = ['title']


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'title', 'completed']
    list_filter = ['user', 'completed']
    search_fields = ['title']

