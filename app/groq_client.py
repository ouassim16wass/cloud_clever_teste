from groq import Groq
from .config import settings
from .models import UnifiedDocument


class GroqLLMClient:
    def __init__(self) -> None:
        self.client = Groq(api_key=settings.groq_api_key)
        self.model = "openai/gpt-oss-120b"

    def summarize_document(self, doc: UnifiedDocument) -> str:
        prompt = (
            "Tu es un assistant qui résume des documents complexes.\n\n"
            f"Type de document : {doc.doc_type}\n"
            f"Nom du fichier : {doc.filename}\n\n"
            "Donne un résumé clair et structuré en français (10 à 15 lignes), "
            "en parlant directement du sujet (ne dis pas 'ce document').\n\n"
            f"Contenu :\n{doc.text[:8000]}"
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

    def extract_keypoints(self, doc: UnifiedDocument) -> str:
        prompt = (
            "À partir du texte suivant, liste les points clés sous forme de puces :\n"
            "- Thèmes principaux\n"
            "- Sous-thèmes\n"
            "- Données chiffrées importantes\n"
            "- Recommandations éventuelles\n\n"
            f"Contenu :\n{doc.text[:8000]}"
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
