# Sistema de Cadastro de Alunos

## 1. Sobre o projeto

Este projeto foi desenvolvido para a atividade N3 da disciplina de Estrutura de Dados e Organização de Arquivos. É um sistema simples, feito em Python, para cadastrar e organizar informações de alunos.

O programa utiliza um arquivo JSON para guardar os dados, permitindo que os cadastros continuem salvos mesmo depois que o sistema for fechado.

## 2. Funcionalidades

O sistema possui as seguintes opções:

- **Incluir:** cadastra um aluno com nome, curso e cidade.
- **Alterar:** permite modificar os dados de um aluno usando seu ID. Campos deixados em branco continuam com o valor anterior.
- **Excluir:** remove um aluno após uma confirmação.
- **Pesquisar:** procura um texto nos campos nome, curso e cidade.
- **Ordenar:** mostra a lista em ordem alfabética pelo nome ou pelo curso.
- **Listar:** mostra todos os alunos cadastrados.

## 3. Tecnologias utilizadas

- Linguagem Python 3.
- Arquivo JSON para persistência dos dados.
- Biblioteca `json`, que já faz parte do Python.

Não é necessário instalar bibliotecas externas.

## 4. Como executar

1. Instale o Python 3 no computador.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute o comando:

```bash
python main.py
```

Em alguns computadores, pode ser necessário utilizar `python3 main.py`.

O arquivo `alunos.json` será criado automaticamente na primeira vez que um cadastro for salvo.

## 5. Organização dos arquivos

- `main.py`: contém o código do sistema e suas funções.
- `alunos.json`: arquivo criado automaticamente para armazenar os cadastros.

## 6. Exemplo dos dados salvos

O arquivo JSON terá uma estrutura semelhante a esta:

```json
[
    {
        "id": 1,
        "nome": "Ana Souza",
        "curso": "Análise e Desenvolvimento de Sistemas",
        "cidade": "Sinop"
    }
]
```

## 7. Conclusão

Com este trabalho foi possível praticar a criação de funções em Python, o uso de listas e dicionários, a leitura e gravação de arquivos JSON e a organização de informações. O sistema atende aos requisitos propostos na atividade e pode ser melhorado futuramente com novas opções, como cadastro de telefone ou matrícula.
