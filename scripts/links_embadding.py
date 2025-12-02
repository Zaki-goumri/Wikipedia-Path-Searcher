from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim 


model = SentenceTransformer('all-MiniLM-L6-v2')

def get_link_embeddings(link_texts: list[str], target_embedding):
    link_embeddings = model.encode(
        link_texts,
        convert_to_tensor=True,
        show_progress_bar=False,
        batch_size=64 
    )
    similarity_scores = cos_sim(link_embeddings, target_embedding)
    return similarity_scores.flatten().tolist()
