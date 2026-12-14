# Cenários BDD

## CT001 — Identificador único
- Dado uma massa de clientes
- Quando validar os IDs
- Então não existam duplicidades

## CT002 — Nome obrigatório
- Dado um cliente sem nome
- Quando validar o registro
- Então a ausência seja sinalizada

## CT003 — Email inválido
- Dado um email sem arroba
- Quando validar o registro
- Então o formato seja rejeitado

## CT004 — Idade mínima
- Dado idade 18
- Quando validar o registro
- Então seja aceita

## CT005 — Abaixo do limite
- Dado idade 17
- Quando validar o registro
- Então seja rejeitada

## CT006 — Idade máxima
- Dado idade 120
- Quando validar o registro
- Então seja aceita

## CT007 — Acima do limite
- Dado idade 121
- Quando validar o registro
- Então seja rejeitada

## CT008 — Status inválido
- Dado status desconhecido
- Quando validar o registro
- Então seja rejeitado
