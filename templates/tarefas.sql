INSERT INTO tarefa (nomeTarefa, descricao, categoria,
                    dataPrazo, prioridade, status)
VALUES
('Trabalho de História', 'Capítulo 4 e resumo de 2 páginas', 'Escola', '2026-12-10', 'ALTA', 'Pendente'),
('Trabalho de física', 'Capítulo novo', 'Escola', '2026-11-26', 'MEDIA', 'Pendente'),
('Lista de Matemática', 'Exercícios de trigonometria da página 120', 'Escola', '2026-11-28', 'ALTA', 'Pendente'),
('Redação de Português', 'Tema: Inteligência Artificial na Educação', 'Escola', '2026-12-02', 'MEDIA', 'Pendente'),
('Experimento de Biologia', 'Relatório sobre fotossíntese', 'Escola', '2026-12-05', 'BAIXA', 'Pendente'),
('Apresentação de Inglês', 'Slides sobre a cultura britânica', 'Escola', '2026-12-08', 'ALTA', 'Pendente');
 
SELECT * FROM tarefa;