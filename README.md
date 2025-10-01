# Bot Sniper Telegram

Bot desenvolvido para monitorar grupos do Telegram em busca de tokens/contratos específicos e enviar automaticamente para um bot designado.

## 📋 Pré-requisitos

- Python 3.7 ou superior
- Conta no Telegram
- Credenciais API do Telegram (API_ID e API_HASH)

## 🔧 Instalação

1. Clone o repositório ou baixe os arquivos
2. Instale as dependências necessárias:
```bash
pip install telethon python-dotenv
```

3. Acesse o arquivo `.env` na mesma pasta do script e modifique com suas informações:

API_ID=seu_api_id
API_HASH=seu_api_hash
GRUPO_ALVO=id_do_grupo
BOT_TROJAN=@nome_do_bot


## 🔑 Como obter as credenciais

### API_ID e API_HASH:
1. Acesse https://my.telegram.org/
2. Faça login com seu número de telefone
3. Clique em "API Development tools"
4. Crie um novo aplicativo
5. Copie o `api_id` e `api_hash`

### ID do Grupo:
- Se você não sabe o id do seu grupo, criei o "list all groups.py" para listar todos os id's de todos os grupos que você está.

### Bot Trojan:
- O username do bot já está configurado no arquivo `.env`
- Se precisar usar outro bot, substitua pelo username correto

## 🚀 Como usar

1. Configure o arquivo `.env` com suas credenciais
2. Execute o script:
```bash
python sniper.py
```

3. Na primeira execução:
   - Você precisará inserir seu número de telefone
   - Digite o código de verificação que receberá no Telegram

4. O bot irá:
   - Monitorar todas as novas mensagens no grupo
   - Detectar tokens/contratos que correspondam ao padrão
   - Enviar automaticamente para o bot configurado

## 📝 Notas importantes

- O bot ignora mensagens antigas do grupo
- Só processa mensagens enviadas após sua inicialização
- O padrão de detecção é para tokens com 43-44 caracteres alfanuméricos
- Mantenha suas credenciais API seguras e não as compartilhe

## ⚠️ Avisos

- Use o bot de forma responsável
- Respeite as regras do Telegram e dos grupos
- Não compartilhe suas credenciais API
- Não compartilhe a sessão gerada pelo bot

## 🛠️ Suporte

Se encontrar algum problema:
1. Verifique se todas as credenciais estão corretas
2. Certifique-se que tem permissão no grupo
3. Confirme que o bot Trojan está ativo

## 🔒 Segurança

- Nunca compartilhe seu arquivo `.env`
- Não compartilhe o arquivo `session_name.session`
- Mantenha seu Python e bibliotecas atualizados

## 📄 Licença

Este projeto é para uso pessoal e educacional.