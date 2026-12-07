# 001 — Extração robusta de CSV

Material educacional de Engenharia de Dados. Projeto anterior recomendado: nenhum. Os clientes, lojas e valores deste exercício são fictícios.

## Descrição

Este projeto lê o export diário de vendas, descobre sozinho se o arquivo está em UTF-8 ou Latin-1 e se o separador é vírgula ou ponto e vírgula, descarta linhas que não respeitam o contrato e grava um CSV limpo junto com um resumo JSON. A soma do resumo considera apenas as linhas aceitas.

## Problema

O sistema da loja às vezes entrega o mesmo relatório com BOM, acentuação em Latin-1, delimitador `;` e uma linha quebrada no meio do arquivo. Se a carga falha inteira por causa de uma linha, o dia de vendas atrasa. Se a linha inválida entra calada, a soma do faturamento mente.

## Objetivos de aprendizagem

- Inspecionar bytes antes de assumir o encoding.
- Detectar o delimitador a partir do cabeçalho.
- Separar rejeição de linha de falha do arquivo inteiro.
- Publicar um resumo com contagens e soma que um job seguinte consiga ler.

## Conceitos de Engenharia de Dados

Contrato de colunas, zona de entrada bruta, rejeição rastreável, encoding, delimitador e totais de controle. A soma do arquivo limpo é a reconciliação mínima entre a origem e o que segue no pipeline.

## Tecnologias

Python 3.11 ou superior, apenas a biblioteca padrão (`csv`, `json`, `argparse`, `logging`). Não há Docker nem banco de dados.

## Arquitetura

O fluxo fica no arquivo local: bytes do export, detecção, validação linha a linha, CSV limpo e resumo JSON.

![Arquitetura](assets/architecture.png)

## Estrutura de diretórios

```text
001-extracao-de-csv/
  src/main.py
  src/csv_extractor.py
  tests/test_extractor.py
  data/vendas_ponto_virgula.csv
  assets/architecture.png
  requirements.txt
  .env.example
```

## Pré-requisitos

Python 3.11+ no PATH. Nenhuma biblioteca externa é necessária para executar o job. Pytest entra só no ambiente de teste do lote.

## Instalação e configuração

```powershell
cd 001-extracao-de-csv
copy .env.example .env
```

Os caminhos do exemplo apontam para a amostra versionada e para a pasta `out/`, criada na execução.

## Como executar

```powershell
python src/main.py --entrada data/vendas_ponto_virgula.csv --saida out/vendas_limpas.csv --resumo out/resumo.json
```

A CLI responde em português. Em falha de arquivo ou de cabeçalho o processo termina com código 1.

## Como validar

```powershell
pytest
```

Os testes cobrem delimitador `;`, arquivo com BOM, linha inválida e a soma só das linhas aceitas.

## Exemplos de entrada e saída

Entrada com ponto e vírgula e uma data ilegível:

```text
data;loja;sku;quantidade;valor
2024-05-10;Loja Curitiba;SKU-CAFE-250;2;19.90
data-invalida;Loja Manaus;SKU-CAFE-250;1;12.00
```

Resumo esperado para a amostra versionada: 4 linhas lidas, 1 rejeitada, soma 40.40.

## Decisões técnicas

A detecção de encoding tenta UTF-8 e cai para Latin-1, que aceita qualquer byte. O delimitador sai da contagem de `;` e `,` no cabeçalho; empate é erro, porque seguir em frente misturaria colunas. Valor com vírgula decimal é normalizado antes da soma. Quantidade não positiva e data fora de `AAAA-MM-DD` rejeitam a linha, sem interromper as demais.

## Limitações

Não há suporte a CSV com quebra de linha dentro de campo entre aspas em combinação com detecção ingênua do cabeçalho além do que o módulo `csv` já faz. Não converte Excel `.xlsx`. A soma é do campo `valor`, não de `quantidade * valor`.

## Melhorias sugeridas

Registrar o motivo de cada rejeição em um segundo CSV. Aceitar data em `dd/MM/aaaa` quando o export da loja mudar. Publicar o resumo em um tópico em vez de arquivo local.

## Aplicação empresarial

Varejo que recebe o fechamento diário de PDV em CSV e precisa de um arquivo estável para o faturamento do dia, mesmo quando uma loja exporta com o Excel em português.

## Competências para o portfólio

Mostre que você trata encoding, contrato de colunas e total de controle antes de modelar qualquer tabela. É a primeira peça de uma ingestão em lote.

## Desafios opcionais

Aceitar um diretório com vários exports e produzir um resumo por arquivo. Adicionar uma tolerância de centavos quando o valor vier com símbolo `R$`.
