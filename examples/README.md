# exemplos

O projeto usa valores arbitrários para montar uma matriz de confusão simples.

Para testar outros cenários, abra o arquivo `src/main.py` e altere os valores abaixo dentro da função `main`:

```python
vp = 50
vn = 35
fp = 10
fn = 5
```

Depois, execute novamente:

```bash
python src/main.py
```

Ideias de teste:

- aumentar `FP` para simular um modelo que gera muitos falsos alarmes
- aumentar `FN` para simular um modelo que deixa passar casos positivos
- comparar como precisão, sensibilidade e f-score mudam em cada cenário
