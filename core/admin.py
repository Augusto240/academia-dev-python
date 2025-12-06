from django.contrib import admin
from .models import Aluno, Curso, Matricula


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email', 'cpf', 'data_ingresso']
    search_fields = ['nome', 'email', 'cpf']
    list_filter = ['data_ingresso']


@admin.register(Curso)
class CursoAdmin(admin. ModelAdmin):
    list_display = ['nome', 'carga_horaria', 'valor_inscricao', 'ativo']
    search_fields = ['nome']
    list_filter = ['ativo']


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ['aluno', 'curso', 'data_matricula', 'status']
    search_fields = ['aluno__nome', 'curso__nome']
    list_filter = ['status', 'data_matricula']