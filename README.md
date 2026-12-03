# ClientFlow

Sistema desenvolvido em Python para realizar o gerenciamento de clientes de uma pequena empresa, permitindo cadastrar, consultar, listar e remover registros.

O projeto foi desenvolvido com foco na prática de lógica de programação, manipulação de listas e dicionários, funções e expressões regulares (Regex).

---

## 🚀 Funcionalidades

- [x] Cadastrar clientes
- [x] Validar nome
- [x] Validar formato de CPF
- [x] Validar formato de e-mail
- [x] Impedir cadastro de CPF duplicado
- [x] Listar clientes cadastrados
- [x] Buscar clientes pelo nome
- [x] Remover clientes pelo CPF
- [x] Menu interativo no terminal

---

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Biblioteca `re`** – validação de dados com expressões regulares.
- **Listas** – armazenamento dos clientes.
- **Dicionários** – organização das informações.
- **Funções** – organização e reutilização do código.

---

## 📂 Estrutura do projeto

```text
sistema-clientes/
│
├── main.py
└── README.md
```

---

## 💻 Como executar

**1. Clone o repositório:**

```bash
git clone URL_DO_SEU_REPOSITORIO
```

**2. Entre na pasta do projeto:**

```bash
cd sistema-clientes
```

**3. Execute o programa:**

```bash
python main.py
```

Não é necessário instalar bibliotecas externas.

---

## 📋 Exemplo de utilização

```text
================================
       SISTEMA DE CLIENTES
================================

[1] Cadastrar cliente
[2] Listar clientes
[3] Buscar cliente
[4] Remover cliente
[5] Sair

================================
Escolha uma opção:
```

---

## 📚 Conhecimentos praticados

Durante o desenvolvimento deste projeto, foram aplicados conceitos importantes da programação:

- Estruturas condicionais (`if`, `elif`, `else`).
- Estruturas de repetição (`for`, `while`).
- Manipulação de listas e dicionários.
- Criação e utilização de funções.
- Manipulação de strings.
- Expressões regulares (Regex).
- Validação e organização de dados.
- Operações básicas de CRUD.

---

## ⚠️ Observações

Os dados são armazenados em memória utilizando uma lista Python. Portanto, os cadastros são perdidos quando o programa é encerrado.

A validação de CPF verifica somente o formato informado, não os dígitos verificadores.

---

## 👨‍💻 Autor

**Pedro Luizeto**

Estudante e desenvolvedor em formação, estudando Python e desenvolvendo projetos práticos para aprimorar conhecimentos em programação e resolução de problemas.

---
**Projeto desenvolvido para fins educacionais.**
