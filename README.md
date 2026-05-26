# 🌎 Sistema de Monitoramento Ambiental por Satélites

Projeto desenvolvido em Python para simular o processamento de dados ambientais obtidos por monitoramento via satélite.

O sistema registra eventos ambientais como desmatamento, queimadas e alterações climáticas, armazenando informações geográficas e métricas associadas para posterior análise estratégica.

---

# 📌 Objetivo do Projeto

O objetivo deste projeto é simular um cenário real de monitoramento ambiental, permitindo:

- Registro de eventos ambientais
- Armazenamento estruturado dos dados
- Análise estatística das ocorrências
- Identificação de regiões críticas
- Geração de relatórios estratégicos

---

# 🛰️ Cenário Simulado

Um satélite monitora diferentes regiões do Brasil e detecta eventos ambientais, como:

- Desmatamento
- Queimadas
- Alterações no uso do solo
- Variações climáticas

Para cada evento são registrados:

- Tipo do evento
- País
- Região
- Cidade
- Área afetada
- Intensidade do impacto
- Número de ocorrências

---

# 🚀 Funcionalidades

O sistema realiza:

## ✅ Cadastro de Eventos

Entrada de dados ambientais contendo:

- Tipo do evento
- País
- Região
- Cidade
- Área afetada (km²)
- Intensidade (1 a 10)
- Número de ocorrências

---

## ✅ Validação de Dados

O programa valida:

- Área afetada deve ser maior que zero
- Intensidade deve estar entre 1 e 10

---

## ✅ Armazenamento em Listas

Os dados são armazenados utilizando listas:

```python
tipos_eventos
paises
regioes
cidades
areas_afetadas
intensidades
ocorrencias
```

---

## ✅ Análise dos Dados

O sistema calcula:

- Total de eventos registrados
- Soma total das áreas afetadas
- Média das intensidades
- Região com maior número de ocorrências
- Densidade média de ocorrências
- Quantidade de eventos acima da média
- Evento mais crítico

---

## ✅ Relatório Final

O sistema gera um relatório contendo:

- Resumo geral
- Estatísticas ambientais
- Região mais crítica
- Evento mais relevante
- Local completo do evento

---

# 🧠 Conceitos Aplicados

Durante o desenvolvimento foram utilizados:

- Estruturas condicionais (`if`, `else`)
- Estruturas de repetição (`for`, `while`)
- Listas (`list`)
- Validação de dados
- Operações matemáticas
- Funções em Python
- Organização modular do código

# 📊 Critério do Evento Mais Crítico

O evento mais crítico é identificado considerando:

- Maior intensidade
- Maior área afetada

O sistema utiliza uma pontuação baseada nesses dois fatores para determinar o evento mais relevante.

---

# 📚 Aprendizados

Este projeto permitiu praticar:

- Lógica de programação
- Manipulação de listas
- Organização de código
- Estruturas de repetição
- Validação de entradas
- Análise de dados
- Desenvolvimento de relatórios

---

# 👨‍💻 Autor

Desenvolvido por Arthur Bezerra, Gustavo Lacerda e Juan Ferreira
