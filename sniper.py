from telethon import TelegramClient, events
from dotenv import load_dotenv
import os
import re
import asyncio
import logging
import time
from discord_webhook import DiscordWebhook, DiscordEmbed

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Carregar variáveis do .env
load_dotenv()

# Configurações do .env
API_ID = os.getenv('API_ID')
API_HASH = os.getenv('API_HASH')
GRUPO_ALVO = int(os.getenv('GRUPO_ALVO'))  # Convertendo para int
BOT_TROJAN = os.getenv('BOT_TROJAN')
DISCORD_WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK_URL')

# Verificar se todas as variáveis necessárias existem
if not all([API_ID, API_HASH, GRUPO_ALVO, BOT_TROJAN]):
    logger.error('Erro: Verifique se todas as variáveis estão configuradas no arquivo .env')
    exit(1)

# Verificar se a webhook do Discord está configurada
if not DISCORD_WEBHOOK_URL:
    logger.warning('Aviso: URL do webhook do Discord não configurada. Notificações do Discord serão desativadas.')

# Padrão regex para tokens
PADRAO_TOKEN = r'\b[A-Za-z0-9]{43,44}\b'

# Inicializar o cliente
client = TelegramClient('session_name', API_ID, API_HASH)

# Armazenar o timestamp de início
TEMPO_INICIO = int(time.time())

# Dicionário para armazenar os tokens enviados e suas respostas
tokens_pendentes = {}

async def enviar_para_discord(token, mensagem_original, resposta_trojan=None):
    """Envia detalhes do token para o Discord"""
    if not DISCORD_WEBHOOK_URL:
        return
    
    try:
        # Criar webhook
        webhook = DiscordWebhook(url=DISCORD_WEBHOOK_URL)
        
        # Criar embed com detalhes do token
        embed = DiscordEmbed(
            title="🚨 Novo Token Comprado 🚨",
            description=f"Um novo token foi detectado e enviado para o Trojan Bot.",
            color="03b2f8"
        )
        
        # Adicionar campos com detalhes
        embed.add_embed_field(name="Token", value=f"`{token}`", inline=False)
        embed.add_embed_field(name="Mensagem Original", value=f"```{mensagem_original[:1000]}```", inline=False)
        
        # Adicionar resposta do Trojan se existir
        if resposta_trojan:
            embed.add_embed_field(name="Resposta do Trojan", value=f"```{resposta_trojan[:1000]}```", inline=False)
        
        embed.add_embed_field(name="Data/Hora", value=f"<t:{int(time.time())}:F>", inline=False)
        
        # Adicionar footer
        embed.set_footer(text="Bot Sniper de Contratos")
        
        # Adicionar timestamp
        embed.set_timestamp()
        
        # Adicionar embed ao webhook
        webhook.add_embed(embed)
        
        # Enviar webhook
        response = webhook.execute()
        logger.info(f'Notificação enviada para o Discord')
        return response
    except Exception as e:
        logger.error(f'Erro ao enviar para Discord: {e}')
        return None

@client.on(events.NewMessage(chats=GRUPO_ALVO))
async def handler_mensagem(event):
    try:
        # Verificar se a mensagem é mais recente que o início do bot
        if getattr(event.message, 'date', None):
            msg_timestamp = int(event.message.date.timestamp())
            if msg_timestamp < TEMPO_INICIO:
                return

        mensagem = event.message.text
        logger.info(f'Nova mensagem recebida: {mensagem}')
        
        # Testar o regex
        match = re.search(PADRAO_TOKEN, mensagem)
        if match:
            token = match.group()
            logger.info(f'Token encontrado: {token}')
            
            # Enviar para o bot Trojan
            try:
                # Armazenar o token como pendente
                tokens_pendentes[token] = {
                    'mensagem_original': mensagem,
                    'timestamp': time.time()
                }
                
                await client.send_message(BOT_TROJAN, token)
                logger.info(f'Token enviado para o Trojan')
                
                # Enviar notificação inicial para o Discord
                await enviar_para_discord(token, mensagem)
            except Exception as e:
                logger.error(f'Erro ao enviar para Trojan: {e}')
                
    except Exception as e:
        logger.error(f'Erro no handler: {str(e)}')

@client.on(events.NewMessage(chats=BOT_TROJAN))
async def handler_resposta_trojan(event):
    try:
        mensagem = event.message.text
        logger.info(f'Resposta do Trojan recebida: {mensagem}')
        
        # Procurar por tokens na mensagem
        match = re.search(PADRAO_TOKEN, mensagem)
        if match:
            token = match.group()
            
            # Verificar se este token está pendente
            if token in tokens_pendentes:
                # Enviar atualização para o Discord com a resposta
                await enviar_para_discord(
                    token,
                    tokens_pendentes[token]['mensagem_original'],
                    mensagem
                )
                
                # Remover o token da lista de pendentes
                del tokens_pendentes[token]
                
    except Exception as e:
        logger.error(f'Erro no handler de resposta do Trojan: {str(e)}')

async def main():
    try:
        await client.start()
        logger.info('Bot iniciado com sucesso!')
        
        # Verificar conexão com o grupo
        grupo = await client.get_entity(GRUPO_ALVO)
        logger.info(f'Monitorando grupo: {grupo.title}')
        
        # Verificar conexão com bot Trojan
        bot = await client.get_entity(BOT_TROJAN)
        logger.info(f'Bot Trojan encontrado: {bot.username}')
        
        # Manter o bot rodando
        await client.run_until_disconnected()
    except Exception as e:
        logger.error(f'Erro ao iniciar o bot: {str(e)}')

if __name__ == '__main__':
    client.loop.run_until_complete(main())