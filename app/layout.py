import re
from typing import List
from .models import Section


TITLE_REGEX = re.compile(r"^(?:[0-9IVX\.]+\s+)?[A-ZÉÈÀÙÂÊÎÔÛÄËÏÖÜÇ].{3,}$")


def split_into_sections(text: str) -> List[Section]:
    """
    Découpe le texte en sections basées sur :
    - lignes en MAJUSCULES ou type titre
    - lignes avec numérotation.
    C'est une version "light" de layout analysis.
    """
    lines = text.splitlines()
    sections: List[Section] = []
    current_title = None
    buffer: List[str] = []

    def flush_section():
        nonlocal current_title, buffer
        if buffer:
            content = "\n".join(buffer).strip()
            if content:
                sections.append(Section(title=current_title, content=content))
        current_title = None
        buffer = []

    for line in lines:
        stripped = line.strip()

        if not stripped:
            # On accumule mais sans changement
            buffer.append("")
            continue

        # Détection titre
        if TITLE_REGEX.match(stripped) and len(stripped) < 200:
            # Nouveau titre => on flush ce qu'on avait avant
            flush_section()
            current_title = stripped
        else:
            buffer.append(stripped)

    flush_section()

    # Si aucune section détectée, tout dans une seule
    if not sections:
        sections.append(Section(title=None, content=text))

    return sections
