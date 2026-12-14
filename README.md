
# Mockaroo - Quality Assurance | Test Data Management

Projeto de garantia de qualidade com foco em gerenciamento de massa de testes, geração de dados sintéticos, validação de informações e aplicação de técnicas de testes para diferentes condições de entrada.

Massas de testes pouco variadas, inconsistentes ou incompletas podem ocultar defeitos, comprometer a cobertura dos cenários e dificultar a reprodução de falhas.

O projeto propõe uma estratégia de preparação e validação de dados que permite explorar comportamentos positivos e negativos, garantindo maior controle sobre as informações utilizadas durante os testes de software.

## Objetivo do projeto

Estruturar uma estratégia de geração e validação de massa de testes para um cenário fictício de cadastro de clientes, considerando diferentes condições de entrada e regras de negócio.

O projeto busca demonstrar competências em:

- Planejamento e gerenciamento de massa de testes;
- Geração de dados sintéticos;
- Validação de regras de negócio;
- Consistência e integridade de dados;
- Testes positivos e negativos;
- Particionamento de equivalência;
- Análise de valores limites;
- Validação de campos obrigatórios;
- Identificação de registros duplicados;
- Validação de formatos;
- Automação de verificações de dados;
- Privacidade das informações;
- Prevenção de regressões.

## Sistema utilizado

**Mockaroo - Random Data Generator**

https://www.mockaroo.com/

Ferramenta de geração de dados sintéticos que permite configurar estruturas de informações e produzir massas destinadas a testes e desenvolvimento de software.

Neste projeto, o Mockaroo é utilizado como ferramenta de apoio à preparação dos dados, enquanto Python é utilizado para implementar as verificações de qualidade da massa.

O objetivo não é testar todas as funcionalidades do Mockaroo, mas demonstrar sua aplicação dentro de uma estratégia de qualidade de software.

## Contexto de negócio

Para contextualizar a utilização da massa de testes, foi considerado um sistema fictício de cadastro de clientes.

Nesse cenário, os dados precisam atender a critérios de obrigatoriedade, formato, unicidade e regras de negócio.

Uma massa inadequada poderia permitir que determinados comportamentos não fossem identificados durante os testes, como:

- Aceitação de informações inválidas;
- Cadastro de clientes duplicados;
- Ausência de informações obrigatórias;
- Aceitação de valores fora dos limites permitidos;
- Inconsistência entre registros;
- Utilização de dados em formatos inesperados.

As regras utilizadas neste projeto pertencem ao cenário fictício de cadastro de clientes e não representam requisitos internos do Mockaroo.

## Escopo dos testes

| Área | Objetivo da validação |
|---|---|
| Geração de dados | Preparar informações sintéticas para diferentes cenários |
| Campos obrigatórios | Identificar informações ausentes |
| Formato dos dados | Verificar informações em formatos esperados |
| Unicidade | Identificar registros duplicados |
| Valores limites | Verificar dados próximos aos limites permitidos |
| Regras de negócio | Identificar valores incompatíveis com os requisitos do exemplo |
| Consistência | Verificar a qualidade das informações geradas |
| Dados negativos | Preparar entradas que devem ser rejeitadas pelo sistema fictício |

Não fazem parte do escopo:

- Testes de segurança da plataforma Mockaroo;
- Testes de carga e desempenho;
- Automação da interface Web do Mockaroo;
- Integração com sistemas comerciais;
- Utilização de dados pessoais reais;
- Validação de um banco de dados de produção.

## Estratégia de testes

A estratégia foi elaborada considerando a necessidade de utilizar massas de testes representativas, capazes de explorar diferentes comportamentos de uma aplicação.

As abordagens contempladas incluem:

- Testes positivos;
- Testes negativos;
- Particionamento de equivalência;
- Análise de valores limites;
- Validação de campos obrigatórios;
- Validação de formato;
- Validação de unicidade;
- Validação de regras de negócio;
- Verificações automatizadas de dados.

Os cenários foram documentados utilizando BDD (Behavior Driven Development), seguindo a estrutura Dado, Quando e Então.

### Critérios para preparação da massa

A preparação dos dados considera:

- Relevância das informações para o cenário de negócio;
- Diversidade dos valores utilizados;
- Representatividade das entradas válidas e inválidas;
- Possibilidade de reprodução dos cenários;
- Independência dos dados;
- Facilidade de manutenção;
- Proteção de informações pessoais.

O objetivo não é simplesmente gerar grandes quantidades de registros, mas garantir que os dados utilizados contribuam para uma cobertura de testes relevante.

## Gerenciamento de massa de testes

Test Data Management (TDM) consiste na preparação, organização, disponibilização e manutenção dos dados necessários para a execução dos testes de software.

Uma estratégia de gerenciamento de massa deve considerar tanto os cenários esperados quanto situações excepcionais que possam comprometer o comportamento da aplicação.

Neste projeto, a estratégia considera dois grupos principais de dados.

### Massa de dados positiva

Conjunto de informações que atende às regras estabelecidas para o cenário fictício.

Exemplos:

- Campos obrigatórios preenchidos;
- Informações em formatos válidos;
- Identificadores únicos;
- Valores dentro dos limites permitidos;
- Status compatíveis com as regras de negócio.

Essa massa permite verificar se os dados atendem às condições necessárias para os cenários positivos.

### Massa de dados negativa

Conjunto de informações preparadas intencionalmente para representar condições inválidas.

Exemplos:

- Campos obrigatórios ausentes;
- E-mails em formatos inválidos;
- Registros duplicados;
- Valores fora dos limites;
- Status não permitidos.

Essa massa permite verificar se o validador identifica corretamente informações incompatíveis com as regras definidas.

A presença de dados inválidos em uma massa negativa é intencional e não representa, por si só, um defeito.

## Técnicas de testes aplicadas

### Particionamento de equivalência

O particionamento de equivalência permite dividir os dados em grupos que possuem comportamentos esperados semelhantes.

Em vez de testar todas as combinações possíveis, são selecionados valores representativos de cada grupo.

| Condição | Partição válida | Partição inválida |
|---|---|---|
| E-mail | Formato esperado | Formato incorreto |
| Nome | Informação preenchida | Informação ausente |
| Identificador | Valor único | Valor duplicado |
| Idade | Dentro dos limites definidos | Fora dos limites |
| Status | Valor permitido | Valor não permitido |

Essa abordagem contribui para uma cobertura mais eficiente, reduzindo a quantidade de verificações redundantes.

### Análise de valores limites

Falhas de validação podem ocorrer principalmente nas transições entre valores permitidos e não permitidos.

A estratégia considera valores imediatamente abaixo, exatamente no limite e imediatamente acima das condições estabelecidas.

Exemplo ilustrativo de uma regra fictícia que permite idade entre 18 e 120 anos:

| Valor | Resultado esperado |
|---|---|
| 17 | Inválido |
| 18 | Válido |
| 19 | Válido |
| 119 | Válido |
| 120 | Válido |
| 121 | Inválido |

Esse exemplo demonstra a técnica de análise de valores limites e não representa uma regra do Mockaroo.

Os valores efetivamente utilizados pelo projeto devem seguir o schema e os cenários documentados.

## Pontos de atenção e possíveis impactos

Durante o planejamento, foram considerados fatores que podem comprometer a qualidade da massa de testes.

| Ponto de atenção | Impacto potencial |
|---|---|
| Massa pouco diversificada | Redução da cobertura de testes |
| Ausência de dados negativos | Falhas de validação podem não ser identificadas |
| Registros duplicados | Conflitos durante a utilização da massa |
| Campos obrigatórios ausentes | Inconsistência nos dados de entrada |
| Valores fora dos limites | Comportamentos inesperados |
| Formatos incorretos | Falhas de processamento ou integração |
| Massa difícil de reproduzir | Dificuldade na investigação de defeitos |
| Utilização de dados pessoais reais | Exposição indevida de informações |

Esses pontos representam possibilidades consideradas durante o planejamento, não defeitos confirmados.

Não foi elaborada uma matriz formal de riscos neste projeto.

## Cobertura dos cenários

Foram elaborados oito cenários de testes em BDD, direcionados à preparação e validação de massa de dados.

As principais áreas contempladas são:

- Validação de registros válidos;
- Validação de campos obrigatórios;
- Validação de formato;
- Identificação de duplicidades;
- Validação de valores limites;
- Validação de regras de negócio;
- Identificação de informações inconsistentes;
- Tratamento de dados negativos.

A descrição completa dos oito cenários e seus respectivos resultados esperados está disponível na documentação.

[Cenários de testes BDD](docs/cenarios.md)

## Estratégia de geração de dados

A estrutura da massa foi planejada para representar informações de um cadastro fictício de clientes.

A configuração dos campos deve considerar:

- Nome e identificação dos registros;
- Informações de contato;
- Tipos de dados;
- Formatos esperados;
- Restrições de preenchimento;
- Limites permitidos;
- Valores aceitos pelas regras de negócio.

A configuração detalhada está disponível em:

[Schema de geração de dados](docs/schema.md)

Os dados podem ser gerados no Mockaroo e exportados em formato CSV para utilização pelo validador desenvolvido em Python.

As massas disponibilizadas no repositório são exemplos sintéticos preparados localmente, não exportações comprovadamente realizadas pelo Mockaroo.

## Fluxo de preparação e validação

O processo proposto contempla as seguintes etapas:

1. Identificar as regras de negócio do cenário.
2. Definir os campos necessários.
3. Configurar o schema de geração.
4. Preparar dados válidos.
5. Preparar dados negativos.
6. Exportar ou disponibilizar a massa em CSV.
7. Executar as verificações automatizadas.
8. Analisar as inconsistências identificadas.
9. Ajustar ou classificar os registros.
10. Disponibilizar a massa para os cenários correspondentes.

A validação da massa antes da utilização em testes pode contribuir para reduzir falhas provocadas por problemas nos próprios dados.

## Automação das validações

A automação foi desenvolvida utilizando Python, com foco na verificação das informações presentes nos arquivos CSV.

O validador foi estruturado para identificar inconsistências de acordo com as regras estabelecidas para o cenário fictício.

A abordagem contempla:

- Leitura de arquivos CSV;
- Validação de campos obrigatórios;
- Verificação de formatos;
- Identificação de duplicidades;
- Validação de limites;
- Verificação de valores permitidos;
- Identificação de registros inconsistentes.

Também foram implementados testes locais utilizando unittest, permitindo verificar o comportamento das regras de validação.

### Decisões técnicas

| Decisão | Justificativa |
|---|---|
| Utilizar Python | Facilitar o processamento e a validação de dados |
| Utilizar CSV | Permitir integração simples com diferentes ferramentas |
| Separar massas positivas e negativas | Facilitar a identificação do comportamento esperado |
| Centralizar regras de validação | Facilitar manutenção e reutilização |
| Utilizar unittest | Verificar as regras do validador sem dependências externas |
| Utilizar dados sintéticos | Evitar exposição de informações pessoais reais |
| Não automatizar a interface do Mockaroo | Manter o foco na qualidade da massa |

A automação não foi utilizada apenas para aumentar a quantidade de ferramentas do projeto, mas para atender à necessidade de verificar a qualidade dos dados.

## Privacidade e proteção de dados

A utilização de informações reais em ambientes de testes pode representar riscos relacionados à privacidade e à exposição indevida de dados.

Por esse motivo, a estratégia considera exclusivamente dados sintéticos.

As massas não devem conter informações pessoais reais de clientes, funcionários ou usuários de sistemas comerciais.

A geração de dados fictícios contribui para:

- Redução da exposição de informações pessoais;
- Independência de bases de produção;
- Preparação de diferentes condições de teste;
- Maior controle sobre os dados utilizados;
- Facilidade na reprodução de cenários.

A utilização de dados sintéticos é uma medida de proteção, mas não comprova, isoladamente, conformidade com a LGPD.

## Prevenção de regressões

As verificações automatizadas foram estruturadas para permitir a repetição das validações sempre que houver alterações nas massas ou nas regras estabelecidas.

Entre os principais pontos estão:

- Obrigatoriedade dos campos;
- Formato das informações;
- Unicidade dos registros;
- Limites permitidos;
- Valores aceitos;
- Tratamento de informações inválidas.

Os testes locais também permitem verificar se alterações no código do validador comprometem regras anteriormente implementadas.

A efetividade dessas verificações ainda precisa ser comprovada durante a execução.

## Tecnologias e ferramentas

| Ferramenta | Finalidade |
|---|---|
| Mockaroo | Geração e configuração de dados sintéticos |
| Python | Desenvolvimento das verificações automatizadas |
| CSV | Armazenamento e disponibilização das massas |
| unittest | Testes locais das regras de validação |
| BDD | Documentação dos cenários |
| Git | Controle de versionamento |
| GitHub | Versionamento e documentação |

Não foram incluídos Cypress ou Postman, pois o objetivo principal está relacionado à preparação e à qualidade dos dados, não à automação de interfaces Web ou serviços REST.

## Bugs encontrados

Até o momento, não existem defeitos confirmados, pois não foi realizada uma execução funcional documentada.

Foi elaborado um modelo de registro de defeitos contemplando informações necessárias para investigação, reprodução e classificação de possíveis falhas.

Durante uma investigação, é importante diferenciar:

- Dados inválidos preparados intencionalmente;
- Problemas na configuração da massa;
- Falhas nas regras do validador;
- Defeitos reais do sistema que utiliza os dados.

Um registro inválido identificado em uma massa negativa não representa necessariamente um defeito.

A classificação deverá considerar o resultado esperado, o comportamento observado e as evidências disponíveis.

[Registro de bugs](docs/registro-de-bugs.md)

## Documentação do projeto

- [Plano de testes](docs/plano-de-testes.md)
- [Cenários de testes BDD](docs/cenarios.md)
- [Schema de geração de dados](docs/schema.md)
- [Registro de bugs](docs/registro-de-bugs.md)
- `validar.py`: implementação das verificações de dados.
- `tests/`: testes locais das regras de validação.

## Como executar o projeto

### Pré-requisitos

- Python 3;
- Git;
- Acesso ao Mockaroo para geração de novas massas.

O projeto não necessita de dependências externas de Python.

### Clonar o repositório

```bash
git clone https://github.com/Breninnn17/mockaroo-qa.git
```

### Acessar o projeto

```bash
cd mockaroo-qa
```

### Configurar a massa no Mockaroo

1. Acesse https://www.mockaroo.com/.
2. Configure os campos conforme o schema documentado.
3. Defina os tipos de dados.
4. Configure os valores e condições desejados.
5. Selecione o formato CSV.
6. Exporte a massa.
7. Disponibilize o arquivo para validação.

Consulte o documento:

[Schema de geração de dados](docs/schema.md)

### Executar o validador

```bash
python validar.py caminho.csv
```

Substitua `caminho.csv` pelo caminho do arquivo que deseja validar.

### Executar os testes locais

```bash
python -m unittest discover -s tests
```

Os testes locais verificam as regras implementadas no validador.

A execução desses testes não representa uma validação completa da plataforma Mockaroo ou de um sistema comercial de cadastro.

## Resultados e indicadores

| Indicador | Resultado |
| Cenários BDD documentados | 8 |
| Estratégia de geração de dados | Elaborada |
| Schema de dados | Documentado |
| Massa positiva | Preparada |
| Massa negativa | Preparada |
| Validador automatizado | Implementado |
| Testes locais com unittest | Implementados |
| Execução funcional confirmada | Não realizada |
| Defeitos confirmados | 0 |
| Taxa de aprovação | Não disponível |

Os indicadores representam o planejamento e a implementação do projeto, não resultados de execução.

A cobertura das regras e a efetividade do validador ainda precisam ser confirmadas por meio da execução dos testes.

## Limitações do projeto

- Os testes ainda não possuem execução confirmada.
- Não existem evidências de execução funcional.
- As massas disponibilizadas são exemplos preparados localmente.
- A geração diretamente pelo Mockaroo ainda precisa ser validada.
- As regras de negócio pertencem a um cenário fictício.
- Não existe integração com um sistema real de cadastro.
- Não foram realizados testes de carga ou desempenho.
- Não existem defeitos confirmados.
- Não foi realizada validação de conformidade com a LGPD.

## Status do projeto

- [x] Planejamento e estratégia de testes
- [x] Definição do cenário de negócio
- [x] Definição das regras de validação
- [x] Documentação de 8 cenários BDD
- [x] Documentação do schema
- [x] Preparação de massa positiva
- [x] Preparação de massa negativa
- [x] Implementação do validador em Python
- [x] Implementação de testes locais
- [x] Modelo de registro de defeitos

      
## Conclusão

O projeto demonstra uma abordagem de qualidade de software que considera a preparação dos dados como parte fundamental da estratégia de testes.

O principal diferencial está na aplicação de técnicas de testes à geração e validação de informações, considerando condições positivas, negativas, valores limites e consistência dos registros.

A automação das verificações busca contribuir para a confiabilidade das massas, a reprodução de cenários e a prevenção de regressões.

Uma estratégia de testes eficiente não depende apenas da quantidade de cenários automatizados, mas também da qualidade e representatividade dos dados utilizados durante as validações.

## Autor

**Breno Neves**

Analista de Qualidade de Software (QA)

GitHub: https://github.com/Breninnn17

