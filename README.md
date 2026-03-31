# Dev Container - Sample Project

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python Version](https://img.shields.io/badge/python-3.13%2B-blue)
![Style: Functional](https://img.shields.io/badge/style-container-purple)
![Status: Finished](https://img.shields.io/badge/status-finished-success)

[Portuguese documentation](README.pt_br.md)

This project is configured to run in an isolated environment using **Dev Containers**.

## 📥 Pré-requisitos

- [Docker](https://www.docker.com/) installed.
- [Visual Studio Code](https://code.visualstudio.com/) installed.
- [WSL](https://learn.microsoft.com/pt-br/windows/wsl/install) configured, [Linux distribution](https://learn.microsoft.com/pt-br/windows/wsl/install#change-the-default-linux-distribution-installed) downloaded and with Docker integration permission.
- [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) extension installed in VS Code.

## 🚀 How to Run

1. **Open the Project:**
   Open the project folder in VS Code.

2. **Start the Container:**
    - Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (macOS).
    - Type and select: `Dev Containers: Reopen in Container`.

3. **Execution Commands:**
   Once the container terminal is ready, the application will be running and can be accessed via [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## 📁 Repository Structure

- `.devcontainer/`: Contains the Docker and VS Code configuration files.
- `main.py`: Project source code.
- `README.md`: Main documentation.
- `requirements.txt`: Project dependencies

## ⚖️ License

This project is licensed under the **MIT License**. This means you are free to use, modify, and distribute the code as long as the original license and copyright notice are included.

See the [LICENSE](LICENSE) file for the full text.

<p align="center">Developed by <b>Anderson Peruci - 2026</b></p>
<p align="center"><b>anderson.peruci@hotmail.com</b></p>
