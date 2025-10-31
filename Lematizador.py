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

SUBREDDIT = "mexico"
POSTS = 100 #Número de post's totales

output_dir = f"corpus_{SUBREDDIT}"
doc_dir = os.path.join(output_dir, "documentos")
os.makedirs(doc_dir, exist_ok = True)


nlp = spacy.load("es_core_news_md")
print("Modelo cargado")

def limpiar(texto):
    text = re.sub(r'[^\w\s]','', texto.lower())

    doc = nlp(text)

    lemas = []
    for token in doc:
        if not token.is_stop and token.is_alpha and len(token.lemma_) > 2:
            lemas.append(token.lemma_)
    return lemas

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
            text = post.title + " "+post.selftext
            corpus.append(text)
    
    print(f"Descarga completada {len(corpus)} posts obtenidos.")

    vocabulario = {}
    corpus_lematizado = []

    for texto_post in corpus:
        lemas = limpiar(texto_post)
        corpus_lematizado.append(lemas)

        for lema in lemas:
            if lema not in vocabulario:
                vocabulario[lema] = len(vocabulario)
    
    vocab_path = os.path.join(output_dir, "vocabulario.json")
    with open(vocab_path, 'w', encoding='utf-8') as f:
        json.dump(vocabulario, f, ensure_ascii = False, indent=2)
    
    print(f"Vocabulario creado {len(vocabulario)} palabras únicas")
    print(f"Archivo guardado en: {vocab_path}")

    #ARCHIVOS JSON POR DOCUMENTO
    num_docs = 0
    for i, lemas in enumerate(corpus_lematizado):
        doc_bow = {}

        for lema in lemas:
            lema_id = vocabulario[lema]
            lema_id_str = str(lema_id)
            doc_bow[lema_id_str] = doc_bow.get(lema_id_str,0)+1

        if doc_bow:
            num_docs +=1
            doc_path = os.path.join(doc_dir, f"doc_{i}.json")
            with open(doc_path, 'w', encoding='utf-8') as f:
                json.dump(doc_bow, f, ensure_ascii = False, indent = 2)

    print(f"Documentos creados {num_docs} documentos guardados")
    print(f"Archivos guardados en: {doc_dir}")


if __name__ == "__main__":
    procesar_subreddit(SUBREDDIT, POSTS)
