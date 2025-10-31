import os
import spacy
import praw
import re
import json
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


nlp = spacy.load("es_core_news_md")
print("Modelo cargado")


def procesar_subreddit(subreddit_name, limit):
    reddit = praw.Reddit(
        client_id = CLIENT_ID,
        client_secret = CLIENT_SECRET,
        user_agent = USER_AGENT,
    )

    corpus = []

    subreddit = reddit.subreddit(subreddit_name)

    for post in subreddit.hot(limit = limit):
        if not post.stickied:
            text = post.tittle + " "+post.selftext
            corpus.append(text)
    
    print(f"Descarga completada{len(corpus)} posts obtenidos.")

    vocabulario = {}
    corpus_lematizado = []



