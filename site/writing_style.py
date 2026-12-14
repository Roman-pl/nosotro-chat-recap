"""Render only stable, reviewed aggregates; never publish source messages."""
from pathlib import Path
import json

def apply_writing_style(html):
    stats = json.loads(Path(__file__).with_name("verified-writing-styles.json").read_text(encoding="utf-8"))
    data = json.dumps(stats, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    start = html.index("function chatterPortrait(u){")
    end = html.index("function buildStorySlides(u){", start)
    old = html[start:end]
    cut = old.index(" const labels=")
    keep = old.index(" if(row.topics?.length)")
    ret = old.index(" return content.length?", keep)
    footer = old[ret:old.index("\n}", ret)]
    existing = footer.partition('<h3>Как общается в чате</h3>')[2].partition('</div>')[0]
    assert existing.startswith('<ul class="chatter-portrait">')
    replacement = (
        "const verifiedWritingStyles=" + data + ";\n" + old[:cut]
        + """ const observations=Object.hasOwn(verifiedWritingStyles,u.name)?verifiedWritingStyles[u.name]:[];
 const style=observations.length?`<h3>Как пишет</h3><ul class="chatter-portrait">${observations.map(([label,details])=>`<li><b>${esc(label)}.</b> ${esc(details)}</li>`).join('')}</ul>`:'';
"""
        + old[keep:ret]
        + """ const communication=content.length?`<h3>Как общается в чате</h3>""" + existing + """`:'';
 return style||communication?`<div class="story-slide">${style}${communication}</div>`:'';
}
"""
    )
    html = html[:start] + replacement + html[end:]
    assert "Выраженной манеры по этим признакам не видно" not in html
    assert len(stats)==51 and all(1<=len(lines)<=2 for lines in stats.values())
    return html
