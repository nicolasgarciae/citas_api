import aiomysql


DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'api_user',
    'password': '123456',
    'db': 'citas_db'
}

async def get_connection():
    return await aiomysql.connect(**DB_CONFIG) 