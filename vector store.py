import os
import pinecone
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

pinecone.init(
    api_key=os.getenv("PINECONE_API_KEY"),
    environment=os.getenv("PINECONE_ENV")
)

index_name = "marketing-content"
if index_name not in pinecone.list_indexes():
    pinecone.create_index(index_name, dimension=384)

index = pinecone.Index(index_name)
model = SentenceTransformer('all-MiniLM-L6-v2')

def add_text_to_vector_store(text):
    vector = model.encode(text).tolist()
    index.upsert([(str(hash(text)), vector, {"text": text})])

def search_similar_text(query):
    query_vector = model.encode(query).tolist()
    result = index.query(query_vector, top_k=3, include_metadata=True)
    return [match['metadata']['text'] for match in result['matches']]
