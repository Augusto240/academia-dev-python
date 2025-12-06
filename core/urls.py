from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .  import views

router = DefaultRouter()
router.register(r'alunos', views.AlunoViewSet)
router. register(r'cursos', views.CursoViewSet)
router.register(r'matriculas', views.MatriculaViewSet)

urlpatterns = [
    path('api/', include(router. urls)),
    path('api/relatorio/matriculas-por-curso/', views.relatorio_matriculas_por_curso, name='relatorio-matriculas'),
    path('api/relatorio/financeiro-alunos/', views.relatorio_financeiro_alunos, name='relatorio-financeiro'),
    path('', views.dashboard, name='dashboard'),
    path('aluno/<int:aluno_id>/historico/', views. historico_aluno, name='historico-aluno'),
    path('financeiro/', views.lista_financeiro, name='financeiro'),
]