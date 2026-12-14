# Mockaroo | Test Data Management

Massas pouco variadas ou inconsistentes podem ocultar falhas de validação e prejudicar a reprodução de defeitos.

## Objetivo e escopo
https://www.mockaroo.com/ — geração de massa para um cadastro fictício de clientes. Regras de idade e status são requisitos do exemplo, não do Mockaroo.

## Estratégia e decisões
Separar dados válidos e negativos; verificar unicidade, formato, limites e obrigatoriedade. Não utilizar dados pessoais reais.

## Cobertura
8 cenários planejados. Consulte os [cenários](docs/cenarios.md) e o [plano](docs/plano-de-testes.md).

## Como executar
Configure os campos conforme `docs/schema.md`, exporte CSV e execute `python validar.py caminho.csv`. Python 3, sem dependências. Para exemplos locais: `python -m unittest discover -s tests`.

## Resultados e limitações
Nenhuma execução funcional confirmada. Não há taxa de aprovação nem defeitos confirmados. Os exemplos e expectativas precisam ser validados no ambiente correspondente.

## Bugs encontrados
[Modelo de registro](docs/registro-de-bugs.md). Não confundir dados negativos ou falhas intencionais com defeitos descobertos.

## Autor
Breno Neves — Analista de Qualidade de Software (QA)
