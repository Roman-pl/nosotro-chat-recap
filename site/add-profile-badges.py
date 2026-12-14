"""Install profile-only additions after unpacking the verified base site."""
from pathlib import Path
import sys
from writing_style import apply_writing_style

path = Path(sys.argv[1])
html = path.read_text(encoding="utf-8")
edits = (
    (
        "const statuetteShapes={",
        """const statuetteShapes={
 book:'<path d="M32 17c-5-5-12-7-21-5v28c9-2 16 0 21 5 5-5 12-7 21-5V12c-9-2-16 0-21 5Z"/><path d="M32 17v28M17 18c4-.2 7 1 10 3m-10 5c4-.2 7 1 10 3m-10 5c4-.2 7 1 10 3m10-16c3-2 6-3 10-3m-10 11c3-2 6-3 10-3m-10 11c3-2 6-3 10-3"/>' ,""",
    ),
    (
        "function statuetteKind(label){",
        "function statuetteKind(label){if(label==='Архивариус чата')return 'book';",
    ),
    (
        " const messageCounts=D.mediaByAuthor[u.name]",
        " if(u.name==='Mad Hikki')mainTitles.push({label:'Архивариус чата',value:'',category:'main'});\n const messageCounts=D.mediaByAuthor[u.name]",
    ),
)
for old,new in edits:
    assert html.count(old)==1, f"Unexpected layout: {old}"
    html=html.replace(old,new,1)
assert "profile-archivist-badge" not in html
html=apply_writing_style(html)
with path.open("w", encoding="utf-8", newline="") as out:
    out.write(html)
