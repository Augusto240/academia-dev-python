from django.shortcuts import render, get_object_or_404
from django.db.models import Sum, Count, Q
from django.db import connection
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from . models import Aluno, Curso, Matricula
from . serializers import AlunoSerializer, CursoSerializer, MatriculaSerializer


class AlunoViewSet(viewsets.ModelViewSet):
    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer


class CursoViewSet(viewsets. ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer


class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer

    @action(detail=False, methods=['get'], url_path='aluno/(?P<aluno_id>[^/. ]+)')
    def por_aluno(self, request, aluno_id=None):
        matriculas = Matricula. objects.filter(aluno_id=aluno_id)
        serializer = self.get_serializer(matriculas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def marcar_pago(self, request, pk=None):
        matricula = self.get_object()
        matricula.status = 'pago'
        matricula.save()
        serializer = self.get_serializer(matricula)
        return Response(serializer. data)


@api_view(['GET'])
def relatorio_matriculas_por_curso(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT c.nome, COUNT(m.id) as total_matriculas, 
                   SUM(CASE WHEN m. status = 'pago' THEN 1 ELSE 0 END) as pagas,
                   SUM(CASE WHEN m.status = 'pendente' THEN 1 ELSE 0 END) as pendentes
            FROM core_curso c
            LEFT JOIN core_matricula m ON c.id = m.curso_id
            GROUP BY c.id, c.nome
            ORDER BY total_matriculas DESC
        """)
        colunas = [col[0] for col in cursor.description]
        resultados = [dict(zip(colunas, row)) for row in cursor. fetchall()]
    
    return Response(resultados)


@api_view(['GET'])
def relatorio_financeiro_alunos(request):
    with connection. cursor() as cursor:
        cursor.execute("""
            SELECT a.nome, a.email,
                   COUNT(m.id) as total_matriculas,
                   COALESCE(SUM(c.valor_inscricao), 0) as total_devido,
                   COALESCE(SUM(CASE WHEN m.status = 'pago' THEN c.valor_inscricao ELSE 0 END), 0) as total_pago,
                   COALESCE(SUM(CASE WHEN m.status = 'pendente' THEN c.valor_inscricao ELSE 0 END), 0) as total_pendente
            FROM core_aluno a
            LEFT JOIN core_matricula m ON a. id = m.aluno_id
            LEFT JOIN core_curso c ON m.curso_id = c. id
            GROUP BY a.id, a.nome, a. email
            ORDER BY a.nome
        """)
        colunas = [col[0] for col in cursor.description]
        resultados = [dict(zip(colunas, row)) for row in cursor. fetchall()]
    
    return Response(resultados)


def dashboard(request):
    total_alunos = Aluno.objects.count()
    cursos_ativos = Curso. objects.filter(ativo=True).count()
    matriculas_pagas = Matricula.objects.filter(status='pago'). count()
    matriculas_pendentes = Matricula.objects.filter(status='pendente').count()
    
    alunos = Aluno.objects.all()
    cursos = Curso.objects.all()
    matriculas = Matricula.objects.select_related('aluno', 'curso'). all()
    
    context = {
        'total_alunos': total_alunos,
        'cursos_ativos': cursos_ativos,
        'matriculas_pagas': matriculas_pagas,
        'matriculas_pendentes': matriculas_pendentes,
        'alunos': alunos,
        'cursos': cursos,
        'matriculas': matriculas,
    }
    return render(request, 'dashboard.html', context)


def historico_aluno(request, aluno_id):
    aluno = get_object_or_404(Aluno, pk=aluno_id)
    matriculas = Matricula.objects.filter(aluno=aluno). select_related('curso')
    
    total_devido = sum(m.curso.valor_inscricao for m in matriculas)
    total_pago = sum(m.curso.valor_inscricao for m in matriculas if m.status == 'pago')
    total_pendente = total_devido - total_pago
    
    context = {
        'aluno': aluno,
        'matriculas': matriculas,
        'total_devido': total_devido,
        'total_pago': total_pago,
        'total_pendente': total_pendente,
    }
    return render(request, 'historico_aluno.html', context)


def lista_financeiro(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT a.id, a.nome, a.email,
                   COUNT(m.id) as total_matriculas,
                   COALESCE(SUM(c.valor_inscricao), 0) as total_devido,
                   COALESCE(SUM(CASE WHEN m. status = 'pago' THEN c.valor_inscricao ELSE 0 END), 0) as total_pago,
                   COALESCE(SUM(CASE WHEN m.status = 'pendente' THEN c. valor_inscricao ELSE 0 END), 0) as total_pendente
            FROM core_aluno a
            LEFT JOIN core_matricula m ON a. id = m.aluno_id
            LEFT JOIN core_curso c ON m.curso_id = c. id
            GROUP BY a.id, a.nome, a. email
            ORDER BY a.nome
        """)
        colunas = [col[0] for col in cursor.description]
        financeiro = [dict(zip(colunas, row)) for row in cursor.fetchall()]
    
    context = {
        'financeiro': financeiro,
    }
    return render(request, 'financeiro.html', context)