# Finguard
## Instalaçao das dependencias do Python

```
pip3 install -r requirements.txt
```


## Como rodar os comandos (teste no Mac)

### Primeira opçao de texto unico

```
python3 -m src.cli texto-avulso "Minha reclamação de teste aqui"
```

### Segunda opçao usando o dataset fornecido

```
python3 -m src.cli processar-lote --input data/dataset_finguard_desafio_3.csv --output ./resultados_finguard
```