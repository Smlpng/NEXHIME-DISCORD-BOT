# 🤖 Bot de Discord com MongoDB Atlas

Este projeto é um bot modular de Discord desenvolvido em **Python** com `discord.py`. Os comandos ficam em `commands/`; os dados do RPG são salvos em arquivos JSON locais. Há também uma conexão opcional ao MongoDB Atlas, gerenciada pelo driver assíncrono do PyMongo.

---

## 📁 Estrutura do Projeto

```text
.
├── commands/          # Comandos de RPG, entretenimento, utilidades e moderação
├── DataBase/          # Dados e exemplos JSON
├── assets/            # Imagens, fontes e modelos usados pelos comandos
├── .env               # Suas credenciais seguras (não enviar para o Git)
├── .env.example       # Modelo de arquivo de variáveis de ambiente
├── config.py          # Leitura e validação do .env
├── database.py        # Gerenciamento da conexão com o MongoDB Atlas
├── main.py            # Ponto de entrada e inicialização do Bot
├── requirements.txt   # Dependências do projeto
└── README.md          # Documentação do projeto
```

---

## 🚀 Passo a Passo de Configuração

### 1. Criar o Bot no Discord Developer Portal

1. Acesse o [Discord Developer Portal](https://discord.com/developers/applications).
2. Clique em **New Application**, dê um nome para a aplicação e confirme.
3. No menu lateral esquerdo, vá em **Bot**:
   - Clique em **Reset Token** para gerar e copiar seu **DISCORD_TOKEN**.
   - Em **Privileged Gateway Intents**, ative a opção **MESSAGE CONTENT INTENT** (obrigatório para comandos de texto).
4. No menu lateral esquerdo, vá em **OAuth2** -> **URL Generator**:
   - Em *Scopes*, marque `bot`.
   - Em *Bot Permissions*, marque as permissões necessárias (ex: `Send Messages`, `Embed Links`, `Read Message History`).
   - Copie o URL gerado ao final da página e abra no seu navegador para convidar o bot para o seu servidor.

---

### 2. Configurar o MongoDB Atlas (opcional)

1. Acesse o [MongoDB Atlas](https://www.mongodb.com/cloud/atlas).
2. Crie um Cluster gratuito (Shared Tier M0).
3. Vá em **Database Access** e crie um usuário com login e senha (guarde esses dados).
4. Vá em **Network Access** e adicione o endereço IP `0.0.0.0/0` (ou o seu IP atual) para permitir conexões.
5. Vá em **Database** -> **Connect** -> **Drivers** -> selecione **Python**.
6. Copie a string de conexão (MONGO_URI), que terá o formato:
   `mongodb+srv://<usuario>:<senha>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority`

---

### 3. Configurar Variáveis de Ambiente

Abra o arquivo `.env` gerado no projeto e insira seu Token do Discord e a URI do MongoDB Atlas:

```env
DISCORD_TOKEN=seu_token_do_discord_aqui
COMMAND_PREFIX=n!

MONGO_URI=
DB_NAME=discord_bot_db
```

Preencha `MONGO_URI` somente se quiser habilitar a conexão opcional ao Atlas.

---

### 4. Instalar as Dependências

Use Python 3.12 ou superior. No terminal, dentro do diretório do projeto, crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows PowerShell, ative-o com:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

---

### 5. Executar o Bot

Com as dependências instaladas e o arquivo `.env` configurado, execute:

```bash
python main.py
```

---

## 📌 Comandos Disponíveis

Os comandos são carregados automaticamente de `commands/`. Use `n!help` (ou o prefixo definido em `COMMAND_PREFIX`) para ver os comandos disponíveis.

O armazenamento principal do RPG é local, em JSON. A conexão MongoDB é opcional e não substitui esse armazenamento.

---

## 🛡️ Dicas de Boas Práticas

- **Segurança**: Nunca compartilhe ou faça commit do seu arquivo `.env` contendo o Token do Discord ou a senha do MongoDB Atlas.
- **Assincronismo**: A conexão opcional com MongoDB usa o cliente assíncrono oficial do PyMongo.
