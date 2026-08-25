# Jour 4 - TP 4.3 | enonce : cours/jour4/06-tp03-rag-local-alerte.md | corrige source : cours/jour4/corriges/corrige-06-tp03-rag-local-alerte.md

# rag/rag_min.py
# Chaine RAG minimale : chunking par titres -> embeddings -> Qdrant (lab) -> retrieval -> generation citee.
import os
import glob

from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

client = OpenAI()  # lit OPENAI_API_KEY et OPENAI_BASE_URL depuis l'environnement
EMBED_MODEL = os.environ["EMBED_MODEL"]
CHAT_MODEL = os.environ["CHAT_MODEL"]

# Vector store : le Qdrant du lab SemiShop. Une collection PAR participant.
qdrant = QdrantClient(url=os.environ.get("QDRANT_URL", "http://localhost:6333"))
COLLECTION = "rag-inventory"


def split_markdown_by_headers(text, source, max_chars=1500, overlap_chars=150):
    # Chunking par structure : un chunk par section de titre "## ".
    # Le preambule (titre H1, date) est ignore : redondant avec les sections,
    # il polluerait le retrieval. Fichier sans "## " : garde le texte entier.
    # On garde la source (chemin fichier) sur chaque chunk pour la citation.
    # max_chars/overlap : garde-fou de taille ; calibrer selon le corpus (cf. cours 04).
    blocks, current = [], []
    for line in text.splitlines():
        if line.startswith("## "):
            if current and current[0].startswith("## "):
                blocks.append("\n".join(current))
            current = [line]
        else:
            current.append(line)
    if current and current[0].startswith("## "):
        blocks.append("\n".join(current))
    if not blocks:
        blocks = [text]

    chunks = []
    for b in blocks:
        if len(b) <= max_chars:
            chunks.append(b)
        else:
            # decoupe les gros blocs avec overlap pour ne pas couper une etape
            i = 0
            while i < len(b):
                chunks.append(b[i:i + max_chars])
                i += max_chars - overlap_chars
    return [{"text": c, "source": source} for c in chunks if c.strip()]


def embed(texts):
    # IMPORTANT : meme modele d'embeddings a l'ingestion ET au retrieval.
    resp = client.embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in resp.data]


def ingest(corpus_glob="rag/corpus/*.md"):
    docs = []
    for path in glob.glob(corpus_glob):
        with open(path, encoding="utf-8") as f:
            docs += split_markdown_by_headers(f.read(), source=path)
    vectors = embed([d["text"] for d in docs])

    # (Re)creation de la collection a la dimension du modele d'embeddings.
    if qdrant.collection_exists(COLLECTION):
        qdrant.delete_collection(COLLECTION)
    qdrant.create_collection(
        collection_name=COLLECTION,
        vectors_config=VectorParams(size=len(vectors[0]), distance=Distance.COSINE),
    )
    # Ids Qdrant : entiers (ou UUID). Le payload porte le texte et la source.
    qdrant.upsert(
        collection_name=COLLECTION,
        points=[
            PointStruct(id=i, vector=v, payload={"text": d["text"], "source": d["source"]})
            for i, (d, v) in enumerate(zip(docs, vectors))
        ],
    )
    print(f"indexe {len(docs)} chunks dans {COLLECTION}")


def retrieve(question, k=4):
    qvec = embed([question])[0]
    res = qdrant.query_points(collection_name=COLLECTION, query=qvec, limit=k)
    docs = [p.payload["text"] for p in res.points]
    sources = [p.payload["source"] for p in res.points]
    return docs, sources


SYSTEM = (
    "Tu es un assistant d'exploitation. Reponds UNIQUEMENT a partir du CONTEXTE fourni. "
    "Cite la 'source' de chaque passage utilise. "
    "Si le contexte ne couvre pas la question, reponds 'Le corpus ne couvre pas ce cas' "
    "au lieu d'inventer."
)


def answer(question, k=4):
    docs, sources = retrieve(question, k=k)
    context = "\n\n".join(f"[source: {s}]\n{d}" for d, s in zip(docs, sources))
    resp = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"CONTEXTE :\n{context}\n\nQUESTION : {question}"},
        ],
    )
    print("SOURCES RECUPEREES :", sorted(set(sources)))
    print("REPONSE :\n", resp.choices[0].message.content)


def answer_direct(question, corpus_glob="rag/corpus/*.md"):
    # ETAPE 6 : meme question SANS RAG - les 4 documents colles integralement au contexte.
    # Aucun retrieval : on mesure le cout (volume envoye) et la perte de ciblage.
    full = []
    for path in glob.glob(corpus_glob):
        with open(path, encoding="utf-8") as f:
            full.append(f"[document: {path}]\n{f.read()}")
    context = "\n\n".join(full)
    print(f"contexte direct : {len(context)} caracteres envoyes (vs top-k chunks en RAG)")
    resp = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"CONTEXTE :\n{context}\n\nQUESTION : {question}"},
        ],
    )
    print("REPONSE (sans RAG) :\n", resp.choices[0].message.content)


if __name__ == "__main__":
    question = "Alerte HighErrorRate sur inventory, p95 elevee. Que verifier ?"
    ingest()
    answer(question)
    answer_direct(question)
