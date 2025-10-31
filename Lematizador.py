import os
from dotenv import load_dotenv

#Cargar las variables de entorno
load_dotenv()

CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
USER_AGENT = os.getenv("REDDIT_USER_AGENT")

SUBREDDIT = " "
POSTS = 100 #Número de post's totales

output_dir = f"corpus_{SUBREDDIT}"
doc_dir = os.path.join(output_dir, "documentos")
os.makedirs(doc_dir, exist_ok = True)




