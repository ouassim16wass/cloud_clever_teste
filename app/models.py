from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


@dataclass
class Section:
    title: Optional[str]
    content: str


@dataclass
class UnifiedDocument:
    filename: str
    doc_type: str                 # pdf, docx, pptx, xlsx, html, image, audio...
    text: str                     # texte global
    sections: List[Section] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_markdown(self) -> str:
        lines = [f"# {self.filename}", ""]
        for sec in self.sections:
            if sec.title:
                lines.append(f"## {sec.title}")
            lines.append(sec.content)
            lines.append("")
        return "\n".join(lines)

    def to_json_dict(self) -> Dict[str, Any]:
        return {
            "filename": self.filename,
            "doc_type": self.doc_type,
            "metadata": self.metadata,
            "sections": [
                {"title": s.title, "content": s.content} for s in self.sections
            ],
            "text": self.text,
        }
