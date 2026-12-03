# Sistema-de-Horas-Python-Semanapy


## Sistema de Conversão e Registro de Horas

Projeto desenvolvido em Python como parte do desafio **SemanaPy — Dia 2**. O programa oferece conversões entre unidades de tempo e permite registrar atividades, consultar o histórico e visualizar o total de horas acumuladas durante a execução.

## Funcionalidades

- Converter segundos para minutos.
- Converter minutos para horas.
- Converter horas para dias.
- Registrar uma atividade com descrição, quantidade de horas e data/hora do registro.
- Consultar o histórico de atividades registradas.
- Calcular o total de horas acumuladas e sua equivalência em dias.
- Validar entradas numéricas e tratar valores inválidos.

## Como funciona

Ao iniciar o programa, é exibido um menu com as opções disponíveis:

| Opção | Ação |
|---|---|
| `1` | Converter segundos para minutos |
| `2` | Converter minutos para horas |
| `3` | Converter horas para dias |
| `4` | Registrar horas de uma atividade |
| `5` | Exibir o histórico de horas |
| `0` | Encerrar o programa |

### Conversões de tempo

O sistema utiliza três funções específicas:

- `segundos_para_minutos(segundos)`: divide o valor informado por 60.
- `minutos_para_horas(minutos)`: divide o valor informado por 60.
- `horas_para_dias(horas)`: divide o valor informado por 24.

Os resultados são apresentados com duas casas decimais.

### Registro de atividades

Na opção **Registrar horas**, o usuário informa uma descrição e a quantidade de horas dedicada à atividade. O programa também registra automaticamente a data e o horário atuais.

Cada registro é armazenado em um dicionário com os campos:

- `descricao`: nome ou descrição da atividade.
- `horas`: quantidade de horas informada.
- `data`: data e horário do registro.

Os dicionários são adicionados a uma lista mantida durante a execução do programa.

### Histórico e total acumulado

Na opção **Ver horas registradas**, o programa percorre a lista, apresenta cada atividade com sua data, horário e quantidade de horas, soma as horas registradas e mostra o total acumulado. Também converte esse total para dias.

Se ainda não houver registros, o sistema informa que nenhuma hora foi registrada.

## Validação de dados

A função `ler_valor_positivo()` centraliza a leitura e a validação dos valores numéricos:

- Aceita ponto ou vírgula como separador decimal.
- Impede valores negativos.
- Nas conversões, permite informar zero.
- No registro de atividades, exige um valor maior que zero.
- Trata entradas que não podem ser convertidas em números e solicita uma nova tentativa.

A descrição da atividade também não pode ficar vazia.

## Tecnologias e conceitos utilizados

- **Python**
- Funções e modularização
- Estruturas condicionais (`if`, `elif` e `else`)
- Laços de repetição (`while` e `for`)
- Listas e dicionários
- Tratamento de exceções (`try` e `except`)
- Manipulação de datas e horários com `datetime`
- Entrada e saída de dados pelo terminal
- Formatação de números e strings

## Como executar

1. Certifique-se de ter o Python instalado.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta onde está o arquivo `sistema_de_horas.py`.
4. Execute:

```bash
python sistema_de_horas.py
```

Em alguns ambientes, pode ser necessário utilizar:

```bash
python3 sistema_de_horas.py
```

Não são necessárias bibliotecas externas: o projeto utiliza o módulo `datetime`, que faz parte da biblioteca padrão do Python.

## Observação sobre os registros

Os registros ficam armazenados apenas em memória, em uma lista durante a execução do programa. Portanto, ao encerrar o sistema, os dados registrados são perdidos. O código atual não grava os registros em arquivos ou em um banco de dados.

## Objetivo do projeto

Este projeto foi criado para praticar Python por meio de uma aplicação simples e funcional, reforçando conceitos fundamentais de programação, validação de dados e organização do código.

---

Desenvolvido como parte do desafio **#SemanaPy — Dia 2**.
