from telethon import TelegramClient
from dotenv import load_dotenv
import os
import asyncio

# Carregar variáveis do .env
load_dotenv()

API_ID = os.getenv('API_ID')
API_HASH = os.getenv('API_HASH')

async def listar_todos_grupos():
    print("Iniciando...")
    try:
        async with TelegramClient('session_name', API_ID, API_HASH) as client:
            print("Conectado! Buscando grupos...")
            
            # Listar todos os diálogos
            async for dialogo in client.iter_dialogs():
                print("\nInformações do Chat:")
                print(f"Nome: {dialogo.name}")
                print(f"ID: {dialogo.id}")
                print(f"Tipo: {'Grupo' if dialogo.is_group else 'Canal/Chat'}")
                print("-" * 30)
    
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == '__main__':
    print("Executando script...")
    asyncio.run(listar_todos_grupos())
