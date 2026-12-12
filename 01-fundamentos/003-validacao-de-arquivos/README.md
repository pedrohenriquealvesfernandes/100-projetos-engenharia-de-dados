# 003 — Validação de arquivos de fornecedores

Material educacional de Engenharia de Dados. Projeto anterior recomendado: 001 — Extração robusta de CSV. CNPJ, notas e SKUs são fictícios; o dígito verificador segue o algoritmo real da Receita.

## Descrição

Fornecedores enviam um CSV de notas. O job confere se as colunas obrigatórias existem, se a quantidade não é negativa e se o CNPJ tem dígitos verificadores válidos. O resultado é um CSV só com notas aceitas e um relatório de rejeição por regra.

## Problema

Uma coluna faltando passa despercebida até a carga no banco. Quantidade negativa distorce estoque. CNPJ com dígito errado, mesmo fictício neste exercício, não pode seguir como se fosse um cadastro íntegro. O relatório precisa dizer qual regra barrou a linha.

## Objetivos de aprendizagem

- Implementar o cálculo dos dois dígitos verificadores do CNPJ.
- Rejeitar o arquivo inteiro quando o contrato de colunas quebra.
- Contar rejeições por regra, não só o total.
- Diferenciar arquivo válido de arquivo com erros de negócio.

## Conceitos de Engenharia de Dados

Validação na ingestão, regras de qualidade, quarentena e relatório de rejeição. O CNPJ aqui é uma regra de validade de identificador, não uma consulta a serviço externo.

## Tecnologias

Python 3.11 ou superior e biblioteca padrão. O algoritmo de CNPJ não depende de pandas.

## Arquitetura

O CSV do fornecedor entra na validação. Coluna ausente, quantidade negativa e CNPJ inválido seguem para o relatório. Notas boas seguem para o CSV aceito.

![Arquitetura](assets/architecture.png)

## Estrutura de diretórios

```text
003-validacao-de-arquivos/
  src/main.py
  src/invoice_validator.py
  tests/test_invoices.py
  data/notas_validas.csv
  data/notas_com_erro.csv
  assets/architecture.png
  requirements.txt
  .env.example
```

## Pré-requisitos

Python 3.11+. Sem dependências externas para executar.

## Instalação e configuração

```powershell
cd 003-validacao-de-arquivos
copy .env.example .env
```

## Como executar

```powershell
python src/main.py --entrada data/notas_com_erro.csv --aceitas out/aceitas.csv --relatorio out/rejeicoes.json
```

Código 0 só quando nenhuma nota é rejeitada. Código 1 quando há rejeição ou quando o arquivo não pode ser lido.

## Como validar

```powershell
pytest
```

Os testes cobrem coluna ausente, CNPJ inválido, quantidade negativa e um arquivo completamente válido. O CNPJ `11.222.333/0001-81` é aceito; `11.222.333/0001-99` não.

## Exemplos de entrada e saída

```text
nota,cnpj,sku,quantidade,valor
NF-200,11.222.333/0001-99,SKU-PAO,1,8.00
NF-201,11.222.333/0001-81,SKU-LEITE,-3,12.50
```

O relatório traz `cnpj_invalido: 1` e `quantidade_negativa: 1`. A nota com CNPJ válido e quantidade positiva permanece em `aceitas`.

## Decisões técnicas

Os pesos oficiais são 5–2 / 9–2 para o primeiro dígito e 6–2 / 9–2 para o segundo. Resto menor que 2 vira dígito 0. CNPJ com todos os dígitos iguais é inválido. Se falta coluna obrigatória, nenhuma linha é aceita: não dá para avaliar CNPJ de uma coluna que não veio. Máscara (`11.222.333/0001-81`) é ignorada antes do cálculo.

## Limitações

Não consulta a Receita Federal e não distingue CNPJ ativo de baixado. Não trata quantidade fracionada. O CSV de entrada é lido como vírgula, porque o contrato com o fornecedor deste exercício é esse.

## Melhorias sugeridas

Quarentena em arquivo separado por regra. Validar também o valor numérico e a chave da nota. Versionar o conjunto de regras.

## Aplicação empresarial

Portal em que o fornecedor sobe a nota do dia. O time de dados devolve o relatório de rejeição em vez de descobrir o erro só na conciliação fiscal.

## Competências para o portfólio

Implementar uma regra de identificador brasileiro de verdade e explicar por que coluna ausente é falha de contrato, diferente de uma linha ruim.

## Desafios opcionais

Aceitar CPF com o mesmo estilo de relatório. Gerar um CSV de retorno para o fornecedor corrigir só as notas recusadas.
