# Dev Container - Exemplo de projeto

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python Version](https://img.shields.io/badge/python-3.13%2B-blue)
![Style: Functional](https://img.shields.io/badge/style-container-purple)
![Status: Finished](https://img.shields.io/badge/status-finished-success)

Este projeto está configurado para ser executado em um ambiente isolado utilizando **Dev Containers**.

## 📥 Pré-requisitos

- [Docker](https://www.docker.com/) instalado.
- [Visual Studio Code](https://code.visualstudio.com/) instalado.
- [WSL](https://learn.microsoft.com/pt-br/windows/wsl/install) configurado, [distribuição Linux](https://learn.microsoft.com/pt-br/windows/wsl/install#change-the-default-linux-distribution-installed) baixada e com permissão de inegração com Docker.
- Extensão [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) instalada no VS Code.

## 🚀 Como Executar

1. **Abrir o Projeto:**
   Abra a pasta do projeto no VS Code.

2. **Iniciar o Container:**
    - Pressione `Ctrl+Shift+P` (Windows/Linux) ou `Cmd+Shift+P` (macOS).
    - Digite e selecione: `Dev Containers: Reopen in Container`.

3. **Comandos de Execução:**
   Uma vez que o terminal do container esteja pronto, a aplicação já estará executando e poderá ser acessada através de [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## 📁 Estrutura do Repositório

- `.devcontainer/`: Contém os arquivos de configuração do Docker e do VS Code.
- `main.py`: Código fonte do projeto.
- `README.md`: Documentação principal.
- `requirements.txt`: Dependências do projeto

## ⚖️ License

This project is licensed under the **MIT License**. This means you are free to use, modify, and distribute the code as long as the original license and copyright notice are included.

See the [LICENSE](LICENSE) file for the full text.

<p align="center">Desenvolvido por <b>Anderson Peruci - 2026</b></p>
<p align="center"><b>anderson.peruci@hotmail.com</b></p>
