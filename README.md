# ml metrics confusion matrix dio

Projeto em Python para calcular métricas de avaliação de modelos de classificação a partir de uma matriz de confusão.

A ideia é manter o projeto simples, legível e útil para revisar fundamentos de machine learning, com uma estrutura limpa para desafio da DIO e portfólio no GitHub.

## objetivo

Calcular as principais métricas de avaliação de um modelo de classificação usando valores arbitrários de uma matriz de confusão.

Métricas implementadas:

- acurácia
- sensibilidade (recall)
- especificidade
- precisão
- f-score

## matriz de confusão

A matriz de confusão organiza os acertos e erros de um modelo de classificação. Ela ajuda a entender não apenas quantas previsões o modelo acertou, mas também que tipo de erro ele cometeu.

Neste projeto, usamos os seguintes conceitos:

| sigla | significado |
| --- | --- |
| VP | verdadeiro positivo |
| VN | verdadeiro negativo |
| FP | falso positivo |
| FN | falso negativo |
| N | total de elementos |

## metricas

### sensibilidade

Tambem conhecida como recall, mede a capacidade do modelo de encontrar os casos positivos.

```text
VP / (VP + FN)
```

### especificidade

Mede a capacidade do modelo de reconhecer corretamente os casos negativos.

```text
VN / (FP + VN)
```

### acuracia

Mede a proporção geral de acertos do modelo.

```text
(VP + VN) / N
```

### precisao

Mede, entre os casos previstos como positivos, quantos realmente eram positivos.

```text
VP / (VP + FP)
```

### f-score

Combina precisão e sensibilidade em uma única métrica.

```text
2 * (precisão * sensibilidade) / (precisão + sensibilidade)
```

## formulas

![fórmulas das métricas](images/formulas.png)

## estrutura do projeto

```text
ml-metrics-confusion-matrix-dio/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   └── main.py
├── images/
│   ├── formulas.png
│   └── .gitkeep
└── examples/
    └── README.md
```

## como executar

Clone o repositorio, entre na pasta do projeto e execute o arquivo principal:

```bash
python src/main.py
```

O projeto usa apenas Python puro, então não é necessário instalar bibliotecas externas.

## exemplo de saida

```text
================================================
métricas de avaliação - matriz de confusão
================================================
VP: 50
VN: 35
FP: 10
FN: 5
N : 100
------------------------------------------------
acurácia      : 0.8500
sensibilidade : 0.9091
especificidade: 0.7778
precisão      : 0.8333
f-score       : 0.8696
================================================
```

## aprendizados do projeto

- interpretar uma matriz de confusao
- diferenciar acurácia, precisão, sensibilidade e especificidade
- entender por que a acurácia sozinha pode ser insuficiente
- organizar um projeto Python simples com estrutura de repositorio
- documentar fórmulas e resultados de forma clara

## melhorias futuras

- receber os valores da matriz pelo terminal
- validar entradas do usuário
- adicionar testes automatizados
- permitir comparacao entre diferentes matrizes
- gerar graficos para visualizar os resultados

## conclusão

Este projeto reforça conceitos importantes de avaliação de modelos de classificação. Mesmo com uma implementação simples, ele mostra como métricas diferentes revelam comportamentos diferentes do modelo.

## comandos para publicar no GitHub

```bash
git init
git add .
git commit -m "feat: add ml metrics confusion matrix project"

git remote add origin https://github.com/fezleep/ml-metrics-confusion-matrix-dio.git
git push -u origin main
```
