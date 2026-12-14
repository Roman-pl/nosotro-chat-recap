"""Install profile-only additions after unpacking the verified base site."""
from pathlib import Path
import sys

path = Path(sys.argv[1])
html = path.read_text(encoding="utf-8")
hook = '${personTags(u.name)}</div></div><p class="story-lead">'
assert html.count(hook) == 1, "Profile opening markup changed"
badge = (
    '<span class="profile-archivist-badge" style="display:inline-flex;align-items:center;'
    'gap:.45em;margin-top:.42em;padding:.35em .65em;border:1px solid #bc883d;'
    'border-radius:999px;background:#30261d;color:#ffdc89;font-weight:650;font-size:.81em">'
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
    '<path d="M12 5.5C9 3.8 6.3 3.7 3 4.8v14c3.3-1.1 6-1 9 .7 3-1.7 5.7-1.8 9-.7v-14c-3.3-1.1-6-1-9 .7Z"'
    ' fill="#efb84c" stroke="#ffe29d" stroke-width="1.25" stroke-linejoin="round"/>'
    '<path d="M12 5.5v14M6 8.5c1.4-.2 2.5 0 3.5.4M6 11.6c1.4-.2 2.5 0 3.5.4m5 0c1-.4 2.1-.6 3.5-.4m-3.5-2.7c1-.4 2.1-.6 3.5-.4"'
    ' stroke="#835116" stroke-width="1.2" stroke-linecap="round"/>'
    '</svg><span>Архивариус чата</span></span>'
)
assert "'" not in badge and "`" not in badge
html = html.replace(hook, "${u.name==='Mad Hikki'?'" + badge + "':''}" + hook)
assert html.count("Архивариус чата") == 1
from writing_style import apply_writing_style
html = apply_writing_style(html)
with path.open("w", encoding="utf-8", newline="") as out:
    out.write(html)
