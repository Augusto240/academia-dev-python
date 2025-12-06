-- Arquivo SQL de criacao do banco de dados
-- Sistema Academia Dev Python

-- Tabela de Alunos
CREATE TABLE core_aluno (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    email VARCHAR(254) NOT NULL UNIQUE,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    data_ingresso DATE NOT NULL
);

-- Tabela de Cursos
CREATE TABLE core_curso (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    carga_horaria INTEGER NOT NULL,
    valor_inscricao DECIMAL(10, 2) NOT NULL,
    ativo BOOLEAN DEFAULT TRUE
);

-- Tabela de Matriculas
CREATE TABLE core_matricula (
    id SERIAL PRIMARY KEY,
    aluno_id INTEGER NOT NULL REFERENCES core_aluno(id) ON DELETE CASCADE,
    curso_id INTEGER NOT NULL REFERENCES core_curso(id) ON DELETE CASCADE,
    data_matricula DATE NOT NULL,
    status VARCHAR(10) NOT NULL DEFAULT 'pendente',
    UNIQUE(aluno_id, curso_id)
);

-- Indices para melhor performance
CREATE INDEX idx_matricula_aluno ON core_matricula(aluno_id);
CREATE INDEX idx_matricula_curso ON core_matricula(curso_id);
CREATE INDEX idx_matricula_status ON core_matricula(status);

-- Consulta exemplo com JOIN e agregacao
-- Total de matriculas por curso com valores
SELECT 
    c.nome AS curso,
    COUNT(m.id) AS total_matriculas,
    SUM(CASE WHEN m.status = 'pago' THEN 1 ELSE 0 END) AS matriculas_pagas,
    SUM(CASE WHEN m.status = 'pendente' THEN 1 ELSE 0 END) AS matriculas_pendentes,
    SUM(CASE WHEN m.status = 'pago' THEN c.valor_inscricao ELSE 0 END) AS valor_recebido
FROM core_curso c
LEFT JOIN core_matricula m ON c.id = m.curso_id
GROUP BY c.id, c.nome
ORDER BY total_matriculas DESC;