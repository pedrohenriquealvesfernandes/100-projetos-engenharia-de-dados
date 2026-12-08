# 100 Projetos de Engenharia de Dados

![Capa: trilha do básico ao avançado](assets/cover.png)

Cem projetos práticos para aprender engenharia de dados fazendo: arquivo, API, SQL, pipeline, lake, Spark, streaming e um caso de ponta a ponta. Cada pasta é um problema com começo, meio e comando de execução.

Os 100 projetos estão implementados. Os lotes executaram a suíte local (pytest) e registraram o resultado em `batches/`. O quadro de status fica em [TASKS.md](TASKS.md) e o fechamento da integração em [RELATORIO-FINAL.md](RELATORIO-FINAL.md). Cada projeto marcado `validado` passou nessa suíte local. Isso não cobre Docker, Airflow, Kafka, MinIO, Postgres servidor, Terraform nem GitHub Actions, e não torna o material production-ready.

## Proposta

O material serve para quem quer praticar engenharia de dados, montar portfólio e ver como um problema de negócio vira pipeline, modelo e checagem. Não é uma lista de ideias. Cada número de 001 a 100 tem pasta, enunciado, tecnologias e um anterior recomendado.

A fonte da verdade é [catalog/projects.json](catalog/projects.json). As tabelas abaixo são a visão desse arquivo. Para gerá-las de novo:

```bash
python scripts/generate_catalog.py
```

O script imprime Markdown na saída padrão e não reescreve este README.

## O que você encontra

- 100 projetos numerados, em 10 categorias, do básico ao avançado.
- Um problema curto, um objetivo de aprendizagem e o projeto anterior, quando existe.
- Convenção única de pasta: `README.md`, `src/main.py`, `tests/`, `requirements.txt`, `.env.example` e `assets/architecture.png`.
- Dados sintéticos ou fixtures. API pública só quando houver fallback offline.
- Documentação em português e um glossário dos termos usados na trilha.
- Scripts para validar a estrutura e regenerar as tabelas do catálogo.

Os diretórios 001 a 100 estão no disco, um de cada, nos caminhos de [catalog/projects.json](catalog/projects.json).

## Para quem é

- Quem está começando e quer uma ordem, em vez de um tutorial solto.
- Quem já programa e precisa praticar SQL, pipeline, qualidade e formato de arquivo.
- Quem vai a uma entrevista e quer explicar uma decisão com código que roda.
- Quem adapta um exercício para um protótipo interno, sabendo a distância até produção.

Não é um curso com certificado, nem um atalho para cargo. Também não substitui o critério de um ambiente real: os projetos avançados são demonstrações educacionais, como explica [docs/arquitetura.md](docs/arquitetura.md).

## Como usar

1. Escolha uma trilha em [docs/roadmap.md](docs/roadmap.md) ou um número na tabela abaixo.
2. Leia o projeto anterior indicado no catálogo, se o conceito for novo.
3. Entre na pasta do projeto e siga o README dele. A seção abaixo é o caminho padrão.
4. Ao terminar, olhe limitações e melhorias sugeridas antes de copiar o desenho para outro contexto.

Não é obrigatório fazer os 100 em sequência. É obrigatório respeitar o pré-requisito quando você ainda não viu o conceito.

## Como executar um projeto individual

Na pasta do projeto, o caminho padrão é:

```bash
python -m venv .venv
```

No Windows, PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python src/main.py
pytest
```

No Linux ou macOS:

```bash
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python src/main.py
pytest
```

Projetos dbt, Docker, Airflow ou Spark documentam o comando específico no próprio README. O ponto de entrada Python continua sendo `python src/main.py`, e o teste continua sendo pytest. Não há conta paga obrigatória. Docker só entra quando aquele projeto pede.

Para trabalhar nos scripts desta raiz:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_projects.py
```

O validador sai com código 0 só quando os 100 projetos passam. Na integração, o comando terminou com `Validação concluída sem falhas.`

## Pré-requisitos gerais

- Python 3.11 ou superior
- Git
- Docker apenas quando o README do projeto pedir
- Nenhuma conta paga obrigatória

Java pode ser necessário nos projetos PySpark. Terraform CLI, Airflow, Kafka e MinIO são opcionais nos projetos que os citam: o teste local não deve depender deles quando o catálogo diz isso. Detalhe em [docs/tecnologias.md](docs/tecnologias.md).

## Roadmap e organização

![Roadmap das dez categorias e dos três níveis](assets/roadmap.png)

A progressão pedagógica e as trilhas com links estão em [docs/roadmap.md](docs/roadmap.md).

| Nível | Projetos | Quantidade | Foco |
|-------|----------|------------|------|
| Básico | 001–034 | 34 | Arquivo, API, SQL e modelagem local |
| Intermediário | 035–067 | 33 | Pipeline, orquestração, lake e lakehouse |
| Avançado | 068–100 | 33 | Spark, streaming, governança e casos completos |

| Pasta | Categoria | Projetos |
|-------|-----------|----------|
| `01-fundamentos` | Fundamentos | 001–010 |
| `02-python-e-apis` | Python e APIs | 011–020 |
| `03-sql-e-modelagem` | SQL e modelagem | 021–034 |
| `04-pipelines-e-automacao` | Pipelines e automação | 035–046 |
| `05-docker-e-orquestracao` | Docker e orquestração | 047–056 |
| `06-data-lakes-e-lakehouses` | Data lakes e lakehouses | 057–067 |
| `07-cloud-e-big-data` | Cloud e big data | 068–078 |
| `08-streaming-e-tempo-real` | Streaming e tempo real | 079–088 |
| `09-engenharia-de-dados-avancada` | Engenharia de dados avançada | 089–094 |
| `10-projetos-end-to-end` | Projetos end-to-end | 095–100 |

## Catálogo

Resumo de uma linha. O objetivo, as tecnologias, os conceitos e o projeto anterior estão em [catalog/projects.json](catalog/projects.json).

### 01 — Fundamentos

Projetos 001–010 · Básico

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 001 | [Extração robusta de CSV](01-fundamentos/001-extracao-de-csv/) | Básico | CSV diário de vendas com encoding e separador instáveis. |
| 002 | [JSON e JSON Lines](01-fundamentos/002-json-e-jsonl/) | Básico | Eventos de aplicativo em JSON array e JSONL. |
| 003 | [Validação de arquivos de fornecedores](01-fundamentos/003-validacao-de-arquivos/) | Básico | Arquivos incompletos ou com tipos inválidos. |
| 004 | [Limpeza de cadastro](01-fundamentos/004-limpeza-de-cadastro/) | Básico | Cadastro de clientes sujo. |
| 005 | [Deduplicação de leads](01-fundamentos/005-deduplicacao-de-leads/) | Básico | Leads duplicados por e-mail e telefone. |
| 006 | [Datas, fusos e dia de negócio](01-fundamentos/006-datas-fusos-e-dia-de-negocio/) | Básico | Vendas de lojas em fusos diferentes. |
| 007 | [Logging estruturado](01-fundamentos/007-logging-estruturado/) | Básico | Job de estoque sem rastreio de etapa. |
| 008 | [Configuração por ambiente](01-fundamentos/008-configuracao-por-ambiente/) | Básico | Mesmo job em dev e prod. |
| 009 | [Gerador de pedidos sintéticos](01-fundamentos/009-gerador-de-pedidos/) | Básico | Falta de dados para desenvolver pipelines. |
| 010 | [Perfil de qualidade de dados](01-fundamentos/010-perfil-de-qualidade/) | Básico | Publicar dataset sem saber completude e unicidade. |

### 02 — Python e APIs

Projetos 011–020 · Básico

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 011 | [API REST com fallback offline](02-python-e-apis/011-api-rest-com-fallback/) | Básico | Enriquecer cadastro com municípios IBGE, funcionando sem rede. |
| 012 | [Paginação e rate limit](02-python-e-apis/012-paginacao-e-rate-limit/) | Básico | Extrair API paginada sem estourar cota. |
| 013 | [Retry com backoff](02-python-e-apis/013-retry-com-backoff/) | Básico | API instável com falhas transitórias. |
| 014 | [Extração incremental por cursor](02-python-e-apis/014-extracao-incremental/) | Básico | Evitar reprocessar a API inteira. |
| 015 | [Normalização de JSON aninhado](02-python-e-apis/015-json-aninhado/) | Básico | Pedidos com itens e pagamentos aninhados. |
| 016 | [Webhook com assinatura HMAC](02-python-e-apis/016-webhook-com-hmac/) | Básico | Receber eventos de pagamento com autenticidade. |
| 017 | [Cache de dados de referência](02-python-e-apis/017-cache-de-referencia/) | Básico | Consultas repetidas de municípios. |
| 018 | [Enriquecimento por CEP](02-python-e-apis/018-enriquecimento-por-cep/) | Básico | Transações só têm CEP e o negócio precisa de cidade/UF. |
| 019 | [Exportação CSV, JSON e Parquet](02-python-e-apis/019-exportacao-multi-formato/) | Básico | Consumidores pedem formatos diferentes do mesmo dataset. |
| 020 | [Cliente HTTP com contrato e testes](02-python-e-apis/020-contrato-de-api/) | Básico | O cliente quebra quando o contrato da API muda. |

### 03 — SQL e modelagem

Projetos 021–034 · Básico

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 021 | [Carga de CSV no SQLite](03-sql-e-modelagem/021-carga-csv-sqlite/) | Básico | Analistas precisam consultar vendas em SQL. |
| 022 | [SQL analítico de vendas](03-sql-e-modelagem/022-sql-analitico/) | Básico | Perguntas de receita, ticket e ranking. |
| 023 | [Modelagem relacional de pedidos](03-sql-e-modelagem/023-modelagem-relacional/) | Básico | Um único CSV largo não representa pedidos, itens e clientes. |
| 024 | [Integridade referencial](03-sql-e-modelagem/024-integridade-referencial/) | Básico | Fatos órfãos entram no banco. |
| 025 | [SCD Tipo 1](03-sql-e-modelagem/025-scd-tipo-1/) | Básico | Cadastro de cliente muda e o relatório precisa do estado atual. |
| 026 | [Funções de janela](03-sql-e-modelagem/026-funcoes-de-janela/) | Básico | Ranking, acumulado e comparação com período anterior. |
| 027 | [Camadas staging e mart](03-sql-e-modelagem/027-staging-e-mart/) | Básico | Mistura de dado bruto e indicador no mesmo lugar. |
| 028 | [Testes de qualidade em SQL](03-sql-e-modelagem/028-qualidade-em-sql/) | Básico | Publicar mart com nulos e duplicatas. |
| 029 | [Analytics local com DuckDB](03-sql-e-modelagem/029-duckdb-local/) | Básico | Consultar CSV e Parquet sem servidor. |
| 030 | [Integração de múltiplas fontes](03-sql-e-modelagem/030-multiplas-fontes/) | Básico | ERP, metas e cadastro não conversam. |
| 031 | [SCD Tipo 2](03-sql-e-modelagem/031-scd-tipo-2/) | Básico | Histórico de preço precisa ser preservado. |
| 032 | [Dicionário de dados](03-sql-e-modelagem/032-dicionario-de-dados/) | Básico | Ninguém sabe o significado das colunas. |
| 033 | [Upsert incremental](03-sql-e-modelagem/033-upsert-incremental/) | Básico | Recarregar a tabela inteira toda noite. |
| 034 | [Índices e plano de execução](03-sql-e-modelagem/034-indices-e-explain/) | Básico | Consulta de vendas por período está lenta. |

### 04 — Pipelines e automação

Projetos 035–046 · Intermediário

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 035 | [Pipeline ETL modular](04-pipelines-e-automacao/035-pipeline-etl-modular/) | Intermediário | Script único difícil de testar. |
| 036 | [Runner de pipeline com dependências](04-pipelines-e-automacao/036-runner-de-dependencias/) | Intermediário | Etapas rodam fora de ordem. |
| 037 | [Carga incremental por watermark](04-pipelines-e-automacao/037-watermark-incremental/) | Intermediário | Reprocessar histórico inteiro a cada execução. |
| 038 | [Reprocessamento idempotente](04-pipelines-e-automacao/038-reprocessamento-idempotente/) | Intermediário | Rodar o mesmo dia duas vezes duplica métrica. |
| 039 | [Fila de registros rejeitados](04-pipelines-e-automacao/039-registros-rejeitados/) | Intermediário | Linhas inválidas somem sem auditoria. |
| 040 | [Testes automatizados de pipeline](04-pipelines-e-automacao/040-testes-de-pipeline/) | Intermediário | Refatoração quebra a carga em silêncio. |
| 041 | [Carga em PostgreSQL](04-pipelines-e-automacao/041-carga-postgresql/) | Intermediário | Sair do SQLite para um banco de equipe. Modo local sem Docker para testes. |
| 042 | [Upsert no PostgreSQL](04-pipelines-e-automacao/042-upsert-postgresql/) | Intermediário | Conflito de chave em carga diária. |
| 043 | [Modelo dimensional](04-pipelines-e-automacao/043-modelo-dimensional/) | Intermediário | Relatórios precisam de fato e dimensões. |
| 044 | [Projeto dbt com DuckDB](04-pipelines-e-automacao/044-dbt-duckdb/) | Intermediário | Transformações SQL sem versão nem teste. |
| 045 | [Testes e documentação dbt](04-pipelines-e-automacao/045-dbt-testes-e-docs/) | Intermediário | Modelos sem contrato e sem descrição. |
| 046 | [Backfill por intervalo de datas](04-pipelines-e-automacao/046-backfill-por-data/) | Intermediário | Corrigir uma semana passada sem reprocessar o ano. |

### 05 — Docker e orquestração

Projetos 047–056 · Intermediário

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 047 | [Imagem Docker de um job](05-docker-e-orquestracao/047-docker-job-de-dados/) | Intermediário | O job só roda na máquina de quem desenvolveu. |
| 048 | [Compose PostgreSQL e carga](05-docker-e-orquestracao/048-compose-postgres/) | Intermediário | Subir banco e job juntos. |
| 049 | [Pipeline multi-container](05-docker-e-orquestracao/049-pipeline-multi-container/) | Intermediário | Extrator e carregador separados. |
| 050 | [DAG Airflow de ETL](05-docker-e-orquestracao/050-airflow-dag-etl/) | Intermediário | Agendar e observar etapas. DAG real + simulador local testável sem Airflow instalado. |
| 051 | [Retries e dependências no Airflow](05-docker-e-orquestracao/051-airflow-retries/) | Intermediário | Falha transitória derruba o dia. |
| 052 | [Catchup e backfill no Airflow](05-docker-e-orquestracao/052-airflow-backfill/) | Intermediário | Reprocessar datas lógicas. |
| 053 | [Quality gate declarativo](05-docker-e-orquestracao/053-quality-gate-yaml/) | Intermediário | Pipeline publica dado ruim. |
| 054 | [Migrações de schema versionadas](05-docker-e-orquestracao/054-migracoes-de-schema/) | Intermediário | ALTER manual e sem ordem. |
| 055 | [Segredos em containers](05-docker-e-orquestracao/055-segredos-em-containers/) | Intermediário | Senha escrita no Dockerfile. |
| 056 | [Métricas de execução](05-docker-e-orquestracao/056-metricas-de-execucao/) | Intermediário | Não se sabe duração nem volume processado. |

### 06 — Data lakes e lakehouses

Projetos 057–067 · Intermediário

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 057 | [Data lake no MinIO](06-data-lakes-e-lakehouses/057-minio-data-lake/) | Intermediário | Arquivos só no disco local, sem object storage. Compose opcional; testes com mock/local. |
| 058 | [Arquitetura medalhão](06-data-lakes-e-lakehouses/058-arquitetura-medalhao/) | Intermediário | Bronze, silver e gold misturados. |
| 059 | [Parquet particionado](06-data-lakes-e-lakehouses/059-parquet-particionado/) | Intermediário | Varredura lê o ano inteiro para filtrar um dia. |
| 060 | [Compactação de arquivos pequenos](06-data-lakes-e-lakehouses/060-compactacao-de-arquivos/) | Intermediário | Centenas de arquivos minúsculos. |
| 061 | [Evolução de schema](06-data-lakes-e-lakehouses/061-evolucao-de-schema/) | Intermediário | Nova coluna quebra leitores antigos. |
| 062 | [Tabelas Apache Iceberg locais](06-data-lakes-e-lakehouses/062-tabelas-iceberg/) | Intermediário | Arquivos soltos sem snapshot transacional. Implementação real com pyiceberg ou DuckDB Iceberg; se a lib falhar, o projeto fica bloqueado e documentado, sem fingir Iceberg. |
| 063 | [Transformações da camada silver](06-data-lakes-e-lakehouses/063-transformacoes-silver/) | Intermediário | Bronze ainda tem duplicata e tipo errado. |
| 064 | [CDC por snapshots](06-data-lakes-e-lakehouses/064-cdc-snapshots/) | Intermediário | A origem só entrega foto completa, sem log de alteração. |
| 065 | [Contrato de dados](06-data-lakes-e-lakehouses/065-contrato-de-dados/) | Intermediário | Produtor muda coluna sem avisar o consumidor. |
| 066 | [Catálogo de dados local](06-data-lakes-e-lakehouses/066-catalogo-de-dados/) | Intermediário | Datasets sem dono, schema e frescor. |
| 067 | [Linhagem de dados](06-data-lakes-e-lakehouses/067-linhagem-de-dados/) | Intermediário | Ninguém sabe qual tabela alimenta um indicador. |

### 07 — Cloud e big data

Projetos 068–078 · Avançado

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 068 | [Agregações com PySpark](07-cloud-e-big-data/068-pyspark-agregacoes/) | Avançado | Volume que não cabe bem num único processo pandas. |
| 069 | [Joins com chave enviesada](07-cloud-e-big-data/069-pyspark-joins-enviesados/) | Avançado | Um join explode tempo por skew. |
| 070 | [Escrita particionada no Spark](07-cloud-e-big-data/070-pyspark-escrita-particionada/) | Avançado | Saída Spark sem layout de lake. |
| 071 | [Structured Streaming em arquivos](07-cloud-e-big-data/071-spark-streaming-arquivos/) | Avançado | Micro-batch de JSON que chega em pasta, trigger availableNow, sem cluster. |
| 072 | [Analytics em S3 compatível](07-cloud-e-big-data/072-s3-minio-analitico/) | Avançado | Ler Parquet em endpoint S3 local. |
| 073 | [Infra como código](07-cloud-e-big-data/073-terraform-plataforma-local/) | Avançado | Ambiente descrito só na cabeça. Arquivos Terraform reais; apply só se o CLI existir. |
| 074 | [CI de pipeline de dados](07-cloud-e-big-data/074-ci-de-pipeline/) | Avançado | Nada impede regressão antes do merge. Workflow dentro do projeto, não na raiz do git pai. |
| 075 | [Estimativa de custo de leitura](07-cloud-e-big-data/075-estimativa-de-custo/) | Avançado | Ninguém estima bytes lidos. |
| 076 | [Organização física dos dados](07-cloud-e-big-data/076-organizacao-fisica/) | Avançado | Partição, ordenação e clustering comparados. |
| 077 | [PII e mascaramento](07-cloud-e-big-data/077-pii-e-mascaramento/) | Avançado | CPF, e-mail e cartão fictícios em claro. |
| 078 | [Acesso por papel](07-cloud-e-big-data/078-acesso-por-papel/) | Avançado | Analista vê coluna que não deveria. |

### 08 — Streaming e tempo real

Projetos 079–088 · Avançado

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 079 | [Log de eventos com offset](08-streaming-e-tempo-real/079-log-de-eventos/) | Avançado | Fila local append-only, produtor e consumidor. |
| 080 | [Kafka produtor e consumidor](08-streaming-e-tempo-real/080-kafka-produtor-consumidor/) | Avançado | Compose opcional; testes com interface falsa, código real para Kafka. |
| 081 | [Versionamento de schema de eventos](08-streaming-e-tempo-real/081-schema-de-eventos/) | Avançado | Evento novo quebra consumidor antigo. |
| 082 | [Consumer group e commit de offset](08-streaming-e-tempo-real/082-consumer-group/) | Avançado | Dois consumidores leem a mesma mensagem sem divisão. |
| 083 | [Consumidor idempotente](08-streaming-e-tempo-real/083-consumidor-idempotente/) | Avançado | Reentrega duplica pedido. |
| 084 | [Janelas tumbling](08-streaming-e-tempo-real/084-janelas-tumbling/) | Avançado | Agregar eventos a cada 5 minutos. |
| 085 | [Watermark e eventos atrasados](08-streaming-e-tempo-real/085-watermark-e-atraso/) | Avançado | Evento fora de ordem. |
| 086 | [Transactional outbox](08-streaming-e-tempo-real/086-transactional-outbox/) | Avançado | Gravar pedido e publicar evento de forma inconsistente. |
| 087 | [Stream para o data lake](08-streaming-e-tempo-real/087-stream-para-lake/) | Avançado | Micro-batch de eventos para Parquet particionado. |
| 088 | [Monitoramento de lag](08-streaming-e-tempo-real/088-monitoramento-de-lag/) | Avançado | Consumidor atrasado sem alerta. |

### 09 — Engenharia de dados avançada

Projetos 089–094 · Avançado

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 089 | [Observabilidade de pipelines](09-engenharia-de-dados-avancada/089-observabilidade/) | Avançado | Log, métrica e correlação da execução. |
| 090 | [Framework de expectativas de qualidade](09-engenharia-de-dados-avancada/090-framework-de-qualidade/) | Avançado | Checks reutilizáveis: not null, unique, accepted values, freshness. |
| 091 | [Reconciliação pedidos e pagamentos](09-engenharia-de-dados-avancada/091-reconciliacao-financeira/) | Avançado | Totais não fecham entre sistemas. |
| 092 | [Feature store offline](09-engenharia-de-dados-avancada/092-feature-store-offline/) | Avançado | Vazamento de dado do futuro em feature. |
| 093 | [Retenção e anonimização](09-engenharia-de-dados-avancada/093-retencao-e-anonimizacao/) | Avançado | Pedido de exclusão e política de retenção com dados fictícios (LGPD educacional). |
| 094 | [Performance pandas e DuckDB](09-engenharia-de-dados-avancada/094-performance-pandas-duckdb/) | Avançado | Escolher engine sem medição. |

### 10 — Projetos end-to-end

Projetos 095–100 · Avançado

| Nº | Projeto | Nível | Resumo |
|----|---------|-------|--------|
| 095 | [Varejo em batch](10-projetos-end-to-end/095-e2e-varejo-batch/) | Avançado | Da extração ao star schema com qualidade. |
| 096 | [Atendimento e SLA](10-projetos-end-to-end/096-e2e-atendimento-sla/) | Avançado | Tickets até indicadores de primeira resposta e resolução. |
| 097 | [Lakehouse local](10-projetos-end-to-end/097-e2e-lakehouse/) | Avançado | Medalhão, Parquet, DuckDB, catálogo e contrato. |
| 098 | [Pedidos em streaming](10-projetos-end-to-end/098-e2e-streaming-pedidos/) | Avançado | Janelas, agregado diário e reconciliação com batch. |
| 099 | [Analytics engineering com dbt](10-projetos-end-to-end/099-e2e-dbt-ecommerce/) | Avançado | Métricas de e-commerce versionadas. |
| 100 | [Plataforma de dados local](10-projetos-end-to-end/100-e2e-plataforma-local/) | Avançado | Orquestração, qualidade, catálogo, linhagem e métricas num comando local; Compose opcional. |


## Tecnologias e conceitos

Python, pytest, SQLite, DuckDB, PostgreSQL, dbt, Docker, Airflow, MinIO, Parquet, Iceberg, PySpark, Kafka e Terraform aparecem quando o problema pede, com alternativa local. O guia de quando usar cada uma está em [docs/tecnologias.md](docs/tecnologias.md).

Os termos da trilha (watermark, SCD, medalhão, idempotência, lag, contrato de dados e outros) estão em [docs/glossario.md](docs/glossario.md). A organização de uma pasta e o crescimento por nível estão em [docs/arquitetura.md](docs/arquitetura.md).

## Trilhas de estudo

Cada item aponta para projetos reais do catálogo. A lista comentada está em [docs/roadmap.md](docs/roadmap.md).

- **Primeiros passos com Python e dados:** [001](01-fundamentos/001-extracao-de-csv/), [002](01-fundamentos/002-json-e-jsonl/), [004](01-fundamentos/004-limpeza-de-cadastro/), [007](01-fundamentos/007-logging-estruturado/), [009](01-fundamentos/009-gerador-de-pedidos/), [010](01-fundamentos/010-perfil-de-qualidade/), [011](02-python-e-apis/011-api-rest-com-fallback/).
- **SQL e modelagem:** [021](03-sql-e-modelagem/021-carga-csv-sqlite/), [022](03-sql-e-modelagem/022-sql-analitico/), [023](03-sql-e-modelagem/023-modelagem-relacional/), [025](03-sql-e-modelagem/025-scd-tipo-1/), [027](03-sql-e-modelagem/027-staging-e-mart/), [031](03-sql-e-modelagem/031-scd-tipo-2/).
- **Pipelines:** [035](04-pipelines-e-automacao/035-pipeline-etl-modular/), [036](04-pipelines-e-automacao/036-runner-de-dependencias/), [037](04-pipelines-e-automacao/037-watermark-incremental/), [038](04-pipelines-e-automacao/038-reprocessamento-idempotente/), [040](04-pipelines-e-automacao/040-testes-de-pipeline/), [046](04-pipelines-e-automacao/046-backfill-por-data/).
- **Docker e orquestração:** [047](05-docker-e-orquestracao/047-docker-job-de-dados/), [048](05-docker-e-orquestracao/048-compose-postgres/), [050](05-docker-e-orquestracao/050-airflow-dag-etl/), [051](05-docker-e-orquestracao/051-airflow-retries/), [055](05-docker-e-orquestracao/055-segredos-em-containers/).
- **Analytics engineering com dbt:** [044](04-pipelines-e-automacao/044-dbt-duckdb/), [045](04-pipelines-e-automacao/045-dbt-testes-e-docs/), [099](10-projetos-end-to-end/099-e2e-dbt-ecommerce/).
- **Big Data com Spark:** [068](07-cloud-e-big-data/068-pyspark-agregacoes/), [069](07-cloud-e-big-data/069-pyspark-joins-enviesados/), [070](07-cloud-e-big-data/070-pyspark-escrita-particionada/), [071](07-cloud-e-big-data/071-spark-streaming-arquivos/).
- **Streaming:** [079](08-streaming-e-tempo-real/079-log-de-eventos/), [080](08-streaming-e-tempo-real/080-kafka-produtor-consumidor/), [083](08-streaming-e-tempo-real/083-consumidor-idempotente/), [084](08-streaming-e-tempo-real/084-janelas-tumbling/), [085](08-streaming-e-tempo-real/085-watermark-e-atraso/), [098](10-projetos-end-to-end/098-e2e-streaming-pedidos/).
- **Data lakes e lakehouses:** [057](06-data-lakes-e-lakehouses/057-minio-data-lake/), [058](06-data-lakes-e-lakehouses/058-arquitetura-medalhao/), [059](06-data-lakes-e-lakehouses/059-parquet-particionado/), [062](06-data-lakes-e-lakehouses/062-tabelas-iceberg/), [063](06-data-lakes-e-lakehouses/063-transformacoes-silver/), [097](10-projetos-end-to-end/097-e2e-lakehouse/).
- **Cloud e custo:** [072](07-cloud-e-big-data/072-s3-minio-analitico/), [073](07-cloud-e-big-data/073-terraform-plataforma-local/), [074](07-cloud-e-big-data/074-ci-de-pipeline/), [075](07-cloud-e-big-data/075-estimativa-de-custo/).
- **Projeto completo de portfólio:** [095](10-projetos-end-to-end/095-e2e-varejo-batch/), [096](10-projetos-end-to-end/096-e2e-atendimento-sla/), [097](10-projetos-end-to-end/097-e2e-lakehouse/), [098](10-projetos-end-to-end/098-e2e-streaming-pedidos/), [099](10-projetos-end-to-end/099-e2e-dbt-ecommerce/), [100](10-projetos-end-to-end/100-e2e-plataforma-local/).

## Como usar em portfólio

Escolha uma trilha e dois ou três projetos em que você consiga explicar o problema, a decisão e a limitação sem ler o README na hora. Os casos 095 a 100 são os mais próximos de uma entrega completa, desde que os anteriores que eles citam tenham sido estudados.

No repositório ou no README pessoal, aponte a pasta, a imagem de arquitetura e o teste. Diga o que o projeto demonstra e o que ele não cobre. Uma demonstração local de Spark ou de lakehouse continua sendo demonstração até haver evidência de operação real.

O conjunto dos 100 está implementado e a suíte local está em [TASKS.md](TASKS.md). Antes de apresentar um número como operação real, leia a limitação daquele lote e o [RELATORIO-FINAL.md](RELATORIO-FINAL.md).

## Como contribuir

O combinado de pastas, idioma, status e o que não marcar como validado está em [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença e aviso sobre dados

Código e documentação sob a licença MIT, em [LICENSE](LICENSE). Copyright 2026, Awesome Data Engineering BR contributors.

Os exemplos usam dados sintéticos ou fixtures. Não há dado pessoal real. APIs públicas, quando existem, são opcionais e têm fallback offline. Chaves de exemplo em `.env.example` são fictícias.

## Status real

Cem projetos implementados. Testes locais executados pelos lotes, com o resultado em `batches/lote-01.md` a `batches/lote-10.md`. O catálogo marca cada um como `validado` por essa suíte. A fundação permanece `implementado`.

O que não rodou:

- Docker estava desligado. `docker compose up` e `docker build` não rodaram. O scheduler do Airflow não subiu. MinIO não subiu. Kafka não subiu. O servidor PostgreSQL não foi testado; os testes usaram SQLite. `docker compose config` passou em alguns composes do lote 05, sem iniciar container.
- Terraform não está instalado. O projeto 073 não teve `fmt`, `validate` nem `apply`.
- GitHub Actions do 074 não foi disparado. O workflow está dentro do projeto.
- No Windows, o projeto 070 precisa de `winutils.exe` e `hadoop.dll` em `.venvs/lote-07/hadoop/bin`, fora do código-fonte.

| Peça | Status |
|------|--------|
| Fundação (esta página, catálogo, docs, scripts, imagens) | implementado |
| Projetos 001–100 | implementados; `validado` no catálogo pela suíte local |
| `scripts/validate_projects.py` | concluiu sem falhas |
| Docker, Airflow, Kafka, MinIO, Postgres servidor, Terraform, GitHub Actions | não executados, pelos motivos acima |

Detalhe e contagem por lote estão em [TASKS.md](TASKS.md) e em [RELATORIO-FINAL.md](RELATORIO-FINAL.md). O material é educacional.
