from .extractors import load_document
from .groq_client import GroqLLMClient
from .models import UnifiedDocument


class AnalysisPipeline:
    def __init__(self) -> None:
        self.llm = GroqLLMClient()

    def process_file(self, path: str) -> dict:
        doc: UnifiedDocument = load_document(path)

        summary = self.llm.summarize_document(doc)
        keypoints = self.llm.extract_keypoints(doc)

        return {
            "filename": doc.filename,
            "doc_type": doc.doc_type,
            "summary": summary,
            "keypoints": keypoints,
            "markdown": doc.to_markdown(),
            "text_preview": doc.text[:2000],
            "sections": [
                {"title": s.title, "content": s.content}
                for s in doc.sections
            ],
        }
