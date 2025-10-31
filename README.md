# Arquitetura do Aplicativo SITSAU

Protótipo navegável para rodar localmente no Visual Studio Code (VC), com uma arquitetura funcional e escalável. Abaixo está o plano completo para o aplicativo SITSAU, incluindo estrutura de diretórios, tecnologias, e instruções para rodar.
Arquitetura do Aplicativo SITSAU
Tecnologias Utilizadas
Camada	Tecnologia
Front-end	HTML, Tailwind CSS, JavaScript
Back-end	Python (Flask)
Banco de Dados	SQLite
Ambiente Dev	Visual Studio Code (VC)

## Estrutura de Diretórios
![alt text](image-1.png)

**Front-end (HTML + Tailwind + JS)**
1. frontend/index.html: estrutura das telas (login, cadastro, funcionalidades)

	Contém:

	- Tela de login
	- Tela de cadastro ("É seu primeiro acesso?")
	- Telas individuais para cada funcionalidade
	- Navegação com seta inferior

2.	frontend/style.css: visual com Tailwind e animações

Contém:

    - Estilo visual aprimorado com Tailwind
    - Animações, cores suaves, responsividade

3.	frontend/script.js: lógica de cadastro, login e navegação entre funcionalidades

Contém:

    - Lógica de login, cadastro e navegação entre funcionalidades
    - Comunicação com o back-end via fetch

**Back-end (Flask)**
1.	backend/app.py

Contém:

    - Rotas para /registrar, /login, /usuarios
    - Banco de dados SQLite com campos: nome, CPF, senha, cargo, funcionalidades
    - Lógica para abrir a primeira funcionalidade e navegar pelas demais

2.	backend/sitsau_users.db

    - Gerado automaticamente ao rodar app.py

**Instalação e Execução**
1. Instalar dependências
Crie um ambiente virtual e instale Flask:
 
cd sitsau-prototipo/backend
python -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate no Windows
pip install flask
Salve em requirements.txt:
 
flask

2. Rodar o servidor
 
python app.py

3. Rodar o front-end
Abra frontend/index.html no navegador ou use extensão Live Server no VC.

Design Arquitetural Funcional

    - Modularidade: Cada funcionalidade tem sua própria tela e lógica.
    - Escalabilidade: Fácil adicionar novas funcionalidades ou módulos.
    - Segurança: Senhas armazenadas (idealmente com hash em produção).
    - Usabilidade: Interface intuitiva, com navegação sequencial e responsiva.
    - Adoção gradual: Implantação modular por funcionalidade.

