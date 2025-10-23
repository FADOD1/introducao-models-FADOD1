from django.contrib import admin
from .models import Autor, Post


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email')
    search_fields = ('nome',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'status', 'data_publicacao')
    list_filter = ('status', 'data_publicacao')
    search_fields = ('titulo', 'conteudo')
    ordering = ('-data_publicacao',)
