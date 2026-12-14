# Plano de testes

## Escopo
https://www.mockaroo.com/ — geração de massa para um cadastro fictício de clientes. Regras de idade e status são requisitos do exemplo, não do Mockaroo.

## Abordagem
Separar dados válidos e negativos; verificar unicidade, formato, limites e obrigatoriedade. Não utilizar dados pessoais reais.

## Critérios
Registrar resultado observado e evidência por cenário; investigar divergências antes de classificar.

## Execução
Configure os campos conforme `docs/schema.md`, exporte CSV e execute `python validar.py caminho.csv`. Python 3, sem dependências. Para exemplos locais: `python -m unittest discover -s tests`.
