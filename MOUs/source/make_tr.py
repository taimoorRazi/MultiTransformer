# -*- coding: utf-8 -*-
"""Builds internal EN | TR reading copies of the MOUs (Turkish translation for Ulusoy management).
Yellow: decision points (English phrase highlighted; the whole Turkish paragraph highlighted).
Red: placeholders still to be filled. Not for sending to counterparties."""
import html, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_mous as M
from mou_templates import build, COMPANIES
from docx import Document
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

TR_DIR = os.environ.get("TR_JSON", "/tmp/claude-0/-home-user-MultiTransformer/781dfe07-793a-5a60-ad45-b2b15a87b96b/scratchpad/tr/")
OUT = M.OUT + "Turkish/"
os.makedirs(OUT, exist_ok=True)
TOP = "INTERNAL — TURKISH READING COPY  ·  DAHİLİ — TÜRKÇE OKUMA NÜSHASI"
NOTE = ("Bu nüsha yalnızca Ulusoy içi kullanım içindir ve karşı tarafa gönderilmez. Bağlayıcı metin, karşı tarafa gönderilen İngilizce (ve Çince) metindir; "
        "çelişki halinde İngilizce metin esastır. Sarı: yönetim onayı gereken pazarlık noktaları. Kırmızı: doldurulacak alanlar.")
WITNESS_TR = "İşbu Mutabakat Zaptı, Taraflarca usulüne uygun olarak yetkilendirilmiş temsilcileri aracılığıyla yukarıda belirtilen tarihte imzalanmıştır."
SIGN_TR = ["İmza", "Ad Soyad", "Unvan", "Tarih", "Şirket kaşesi"]

_orig_segs = M.segs
FORCE = False


def segs(text):
    if FORCE:
        return [(text, True)]
    return _orig_segs(text)


M.segs = segs
M.REVIEW = True


def tr_map(k):
    en = json.load(open(TR_DIR + f"{k}_en.json"))
    tr = json.load(open(TR_DIR + f"{k}_tr.json"))
    m = {e["en"]: tr[str(e["id"])] for e in en}
    return lambda x: m[x]


def hl(en):
    return bool(M.HL.search(en))


def two_col(doc, rows, head=None):
    global FORCE
    t = doc.add_table(rows=0, cols=2); M.no_borders(t); t.autofit = False
    if head:
        c = t.add_row().cells
        for j, txt in enumerate(head):
            c[j].width = Cm(8.6); c[j].paragraphs[0].text = ""
            FORCE = False; M.REVIEW = False
            M.para(c[j].paragraphs[0], txt, 10, True, M.BLUE, before=6, after=2)
            M.REVIEW = True
    for en, tr in rows:
        c = t.add_row().cells
        for j, txt in enumerate((en, tr)):
            c[j].width = Cm(8.6); c[j].paragraphs[0].text = ""
            FORCE = (j == 1 and hl(en))
            M.para(c[j].paragraphs[0], txt, 9.2 if j == 0 else 9.6, after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        FORCE = False


def pairs(rows, T):
    return [(r[0], T(r[0])) for r in rows]


def build_docx(k, d, T):
    global FORCE
    doc = Document()
    for sec in doc.sections:
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        sec.left_margin = sec.right_margin = Cm(1.8); sec.top_margin = Cm(1.6); sec.bottom_margin = Cm(1.6)
        fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run(f"{d['short']} × Ulusoy — Mutabakat Zaptı · Türkçe okuma nüshası (dahili)"); M.font(r, 7.5, color=M.MUTED)
    M.REVIEW = False
    M.para(doc, TOP, 8.5, True, "C8102E", WD_ALIGN_PARAGRAPH.RIGHT, after=8)
    M.para(doc, d["title"][0], 16, True, M.NAVY, WD_ALIGN_PARAGRAPH.CENTER, after=2)
    M.para(doc, "MUTABAKAT ZAPTI", 15, True, M.NAVY, WD_ALIGN_PARAGRAPH.CENTER, after=4)
    M.para(doc, d["subtitle"][0], 10.5, False, M.BLUE, WD_ALIGN_PARAGRAPH.CENTER, after=2)
    M.para(doc, T(d["subtitle"][0]), 10.5, False, M.BLUE, WD_ALIGN_PARAGRAPH.CENTER, after=8)
    M.para(doc, NOTE, 8.5, False, M.MUTED, WD_ALIGN_PARAGRAPH.CENTER, after=10)
    M.REVIEW = True
    two_col(doc, pairs(d["parties"], T), ("Parties", "Taraflar"))
    two_col(doc, pairs(d["recitals"], T), ("Background", "Giriş"))
    for h_en, _, rows in d["clauses"]:
        two_col(doc, pairs(rows, T), (h_en, T(h_en)))
    two_col(doc, [(M.WITNESS[0], WITNESS_TR)])
    t = doc.add_table(rows=1, cols=2); M.no_borders(t)
    M.REVIEW = False
    for j, (en, _) in enumerate(d["sign"]):
        c = t.rows[0].cells[j]; c.width = Cm(8.6); c.paragraphs[0].text = ""
        M.para(c.paragraphs[0], en, 9.5, True, M.NAVY, before=10, after=10)
        for (l_en, _), l_tr in zip(M.SIGN_LINES, SIGN_TR):
            M.para(c, f"{l_en} / {l_tr}:", 8.5, color=M.MUTED, after=0, before=8)
            M.para(c, "_______________________________", 9.5, after=2)
    M.REVIEW = True
    two_col(doc, pairs(d["annex"][1:], T), (d["annex"][0][0], T(d["annex"][0][0])))
    two_col(doc, pairs(d["annex_b"][1:], T), (d["annex_b"][0][0], T(d["annex_b"][0][0])))
    path = OUT + d["file"].replace("(EN + ZH)", "(EN + TR)") + " - Türkçe okuma nüshası"
    doc.save(path + ".docx")
    return path


def hx(t, force=False):
    def red(x):
        return "".join(f"<span class='ph'>{html.escape(q)}</span>" if r else html.escape(q) for q, r in M.phs(x))
    if force:
        return f"<mark>{red(t)}</mark>"
    return "".join(f"<mark>{red(p)}</mark>" if h else red(p) for p, h in _orig_segs(t))


def row(en, tr):
    return f"<div class='row'><p>{hx(en)}</p><p class='tr'>{hx(tr, hl(en))}</p></div>"


def head(en, tr):
    return f"<div class='row'><div class='h'>{html.escape(en)}</div><div class='h'>{html.escape(tr)}</div></div>"


def build_pdf(k, d, T, path):
    css = M.CSS + ".row .tr{font-size:9.2pt;line-height:1.5}.trnote{text-align:center;color:#5B6B7C;font-size:8pt;margin:4pt 30pt 6pt}"
    b = [f"<div class='draft'>{TOP}</div>", f"<h1>{d['title'][0]}</h1><h1 class='zh'>MUTABAKAT ZAPTI</h1>",
         f"<div class='sub'>{html.escape(d['subtitle'][0])}</div><div class='sub'>{html.escape(T(d['subtitle'][0]))}</div>",
         f"<div class='trnote'>{html.escape(NOTE)}</div><div class='rule'></div>",
         head("Parties", "Taraflar")] + [row(*r) for r in pairs(d["parties"], T)] + [head("Background", "Giriş")] + [row(*r) for r in pairs(d["recitals"], T)]
    for h_en, _, rows in d["clauses"]:
        pr = pairs(rows, T)
        b.append(f"<div style='break-inside:avoid'>{head(h_en, T(h_en))}{row(*pr[0])}</div>")
        b += [row(*r) for r in pr[1:]]
    b.append(row(M.WITNESS[0], WITNESS_TR))
    sig = "<div class='sig'>"
    for en, _ in d["sign"]:
        sig += f"<div><b>{hx(en)}</b>" + "".join(f"<div class='sl'>{a} / {z}</div><div class='ln'></div>" for (a, _), z in zip(M.SIGN_LINES, SIGN_TR)) + "</div>"
    b.append(sig + "</div>")
    b.append("<div class='annex'>" + head(d["annex"][0][0], T(d["annex"][0][0])) + "".join(row(*r) for r in pairs(d["annex"][1:], T))
             + head(d["annex_b"][0][0], T(d["annex_b"][0][0])) + "".join(row(*r) for r in pairs(d["annex_b"][1:], T)) + "</div>")
    hp = M.S + d["short"] + "_tr.html"
    open(hp, "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(b)}</body></html>")
    pdf = path + ".pdf"
    foot = f"{d['short']} × Ulusoy — Mutabakat Zaptı · Türkçe okuma nüshası (dahili) · <span class=pageNumber></span> / <span class=totalPages></span>"
    subprocess.run(["node", "-e", f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{hp}');await p.pdf({{path:{pdf!r},format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:`<div style="font-size:7px;color:#5B6B7C;width:100%;text-align:center;font-family:Arial">{foot}</div>`}});await b.close();}})()"""], check=True)


if __name__ == "__main__":
    for k in (sys.argv[1:] or list(COMPANIES)):
        d = build(k); T = tr_map(k)
        p = build_docx(k, d, T); build_pdf(k, d, T, p); print("built", p)
