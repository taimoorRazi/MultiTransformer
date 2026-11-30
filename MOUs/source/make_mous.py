# -*- coding: utf-8 -*-
"""Builds the four bilingual (EN | ZH) Ulusoy MOUs as DOCX and PDF."""
import html, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mou_templates import build, COMPANIES, TERRITORY_EN, TERRITORY_ZH
import re
from docx.enum.text import WD_COLOR_INDEX
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = "/home/user/MultiTransformer/MOUs/"
S = "/tmp/claude-0/-home-user-MultiTransformer/781dfe07-793a-5a60-ad45-b2b15a87b96b/scratchpad/mous/"
DRAFT = ("DRAFT FOR DISCUSSION", "讨论稿")
NAVY, BLUE, MUTED = "0F2B45", "1C6EA8", "5B6B7C"
SIGN_LINES = [("Signature", "签字"), ("Name", "姓名"), ("Title", "职务"), ("Date", "日期"), ("Company seal", "公司盖章")]
WITNESS = ("IN WITNESS WHEREOF, the Parties have signed this MOU by their duly authorised representatives on the date first written above.",
           "兹此为证，双方已由其正式授权代表于文首所载日期签署本备忘录。")
os.makedirs(OUT, exist_ok=True); os.makedirs(S, exist_ok=True); os.makedirs(OUT + "review/", exist_ok=True)
REVIEW = False
LIT = [TERRITORY_EN, TERRITORY_ZH, "within six (6) months of signing this MOU", "签署后六（6）个月内",
  "shall first offer that appointment to Ulusoy on the same terms", "应首先以相同条件向 Ulusoy 提供该指定",
  "confirm the registration within ten (10) working days", "应在十（10）个工作日内确认登记",
  "protected for twenty-four (24) months from acceptance", "automatically renewed for further twelve (12) month periods",
  "登记自接受之日起受保护二十四（24）个月", "每次续期十二（12）个月",
  "twenty-four (24) months after expiry or termination of this MOU", "本备忘录因任何原因期满或终止后二十四（24）个月",
  "one percent (1%) per month", "每月百分之一（1%）", "more than five percent (5%)", "少付超过百分之五（5%）",
  "survives for five (5) years", "继续有效五（5）年", "for twelve (12) months after", "其后十二（12）个月内",
  "limited to the remuneration it received in the preceding twelve (12) months", "以其在此前十二（12）个月内收到的报酬为限",
  "remains in force for three (3) years", "有效期三（3）年", "ninety (90) days' written notice", "提前九十（90）日书面通知",
  "the laws of Hong Kong SAR", "中华人民共和国香港特别行政区法律", "Hong Kong International Arbitration Centre", "香港国际仲裁中心",
  "Ulusoy is free to cooperate with other manufacturers and suppliers, including competitors", "Ulusoy 可在合作区域内外自由与其他制造商及供应商（包括竞争对手）开展合作",
  "not less than [●]% of the after-sales service revenue", "不低于[●]%的分成",
  "AIMS shall first offer Ulusoy the role of local implementation partner", "AIMS 应优先向 Ulusoy 提供本地实施合作伙伴",
  "right of first refusal to be appointed as AILU's distributor in Türkiye", "被指定为艾录土耳其经销商的优先权",
  "samples free of charge", "免费提供", "within five (5) working days of request", "在收到请求后五（5）个工作日内",
  "within ten (10) working days of request", "在收到请求后十（10）个工作日内", "within fifteen (15) days of receipt", "在收款后十五（15）日内",
  "The seat is Hong Kong and the language is English", "仲裁地为香港，仲裁语言为英文",
  "the English version prevails", "以英文文本为准", "Commission is paid in USD", "佣金以美元支付",
  "Ulusoy shall respond within thirty (30) days", "Ulusoy 应在三十（30）日内答复",
  "within thirty (30) days of signing", "在签署后三十（30）日内",
  "within five (5) working days and handled jointly", "应在五（5）个工作日内转交 Ulusoy",
  "the customer and its affiliates, for all of their projects and plants in the Territory", "该客户及其关联公司在合作区域内涉及合作产品的全部项目及工厂",
  "Prices offered for Registered Opportunities shall be no less favourable than those", "为登记项目提供的价格不得劣于",
  "increases the payment so that Ulusoy receives the full amount", "应增加付款金额，使 Ulusoy 实际收到的金额等于未扣除时应收的全额",
  "Ulusoy may transfer this MOU to any company of the Ulusoy Group by notice", "Ulusoy 可通过通知将本备忘录转让给 Ulusoy 集团的任何公司",
  "the cost of the booth (space rental, stand construction and booth services) is shared equally between the Parties", "展位费用（场地租金、展台搭建及展位服务）由双方平均分担",
  "exhibits the Products at least once a year at a relevant trade fair in the Territory", "每年至少一次在合作区域内的相关展会上展示合作产品",
  "The sharing of the costs of these exhibitions will be agreed in the definitive agreement", "该等展会费用的分担方式将在正式协议中约定",
  "the full remuneration that Ulusoy would have earned", "全部报酬",
  "regardless of any earlier contact between AILU and those customers", "无论艾录此前是否与该等客户有过接触",
  "Such purchases carry no commission", "该等采购不产生佣金",
  "prices and terms no less favourable than those offered to its best comparable customers in the Territory", "不劣于其向合作区域内最优同类客户所提供的价格及条件",
  "prices no less favourable than those offered to any other distributor or trading partner in the Territory", "不得劣于其向合作区域内任何其他经销商或贸易伙伴提供的价格",
  "and firm offers within the deadline of the relevant tender", "并在相关招标截止日期前提供正式报价",
  "on every service payment for the full duration of that agreement, including any extension, even after this MOU expires or terminates", "按该协议全部期限（包括任何延期）内的每笔服务付款支付，即使本备忘录已期满或终止",
  "converted into USD at the exchange rate on the date of the customer payment or, at Ulusoy's choice, paid in the contract currency", "按客户付款当日的汇率折算为美元支付；或经 Ulusoy 选择，以合同币种支付",
  "confirm or reject the registration within ten (10) working days", "应在十（10）个工作日内确认或拒绝登记",
  
  "protected for twenty-four (24) months from acceptance", "renewed for further twelve (12) month periods",
  "The Parties will agree the project agreement before CRRC Wind submits its binding offer to the customer", "双方将在中车风电向客户提交有约束力的报价之前商定该项目协议",
  "not lower than the fee agreed between the Parties for comparable projects", "不低于双方就同类项目约定的服务费",
  "for twelve (12) months after this MOU expires or is terminated", "本备忘录期满或终止后十二（12）个月内",
  "continues for three (3) years after expiry or termination", "继续有效三（3）年",
  "within the first year and to share the cost of the booth (space rental, stand construction and booth services) equally", "在第一年内共同参加合作区域内的相关展会展示合作产品，并平均分担展位费用",
  "discuss with Ulusoy first before appointing another representative for the Products in Türkiye", "在为合作产品于土耳其指定其他代表之前首先与 Ulusoy 进行商谈",
  "within six (6) months of signing this MOU", "签署后六（6）个月内",
  "Only Clauses 2, 4.3, 4.4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15 and 16 are legally binding", "仅第二条、第4.3条、第4.4条及第五条、第六条、第七条、第九条、第十条、第十一条、第十二条、第十三条、第十四条、第十五条及第十六条具有法律约束力",
  "TBEA shall first discuss the appointment with Ulusoy in good faith for thirty (30) days", "应首先与 Ulusoy 本着诚信原则进行为期三十（30）日的协商",
  "the commission under Clause 7.2 applies to the price of the Products and services supplied by TBEA and its affiliates", "第7.2条项下的佣金适用于特变电工及其关联公司所供产品及服务的价款",
  "is paid together with the last payment before that retention, and does not wait for its release", "随该扣留前的最后一笔付款一并支付，无需等待该款项释放",
  "host customer factory visits and audits in China at its own cost", "自费接待客户赴华参观工厂及审核",
  "Each Party bears its own taxes", "双方各自承担其税款"]
LIT += ["the registration is deemed accepted if", "视为接受登记",
  "equal to the fee agreed for the most recent comparable project or, if there is none, a reasonable fee having regard to market practice in the Territory", "金额等于双方最近一次就同类项目约定的服务费；如无同类项目，则为参照合作区域市场惯例确定的合理服务费",
  "excluding any country or region subject to comprehensive United Nations, European Union, United Kingdom or United States sanctions", "但不包括受联合国、欧盟、英国或美国全面制裁的任何国家或地区",
  "for the project or plant identified in the registration notice", "在通知所列项目或工厂上的合作",
  "for the Products named in the registration notice, at all of their plants in the Territory", "在合作区域内全部工厂对通知所列合作产品的采购",
  "A registration lapses if Ulusoy has carried out no documented activity on it for twelve (12) months", "连续十二（12）个月未就某一登记项目开展任何有记录的工作，该登记失效",
  "and in any event no later than thirty-six (36) months after expiry or termination", "但无论如何不迟于本备忘录期满或终止后三十六（36）个月",
  "an amount equal to the service fee Ulusoy would have earned under this Clause 7 on the contracts concerned", "金额等于 Ulusoy 依本第七条就相关合同本应获得的服务费",
  "the service fee is [●]% of the contract value", "服务费为合同金额的[●]%",
  "excluding VAT and other sales taxes, customs duties, and freight, insurance and third-party items invoiced at cost", "但不含增值税及其他销售税、关税，以及按成本开票的运费、保险费和第三方项目",
  "is paid when that amount is released to TBEA", "于该款项释放给特变电工时支付",
  "the service fee under Clause 7.2 applies to the price of the Products and services supplied by TBEA and its Subsidiaries", "第7.2条项下的服务费适用于特变电工及其子公司所供产品及服务的价款",
  "on orders placed within twenty-four (24) months after expiry or termination of this MOU", "就本备忘录期满或终止后二十四（24）个月内下达的订单支付服务费",
  "Contracts and supply relationships existing between AILU and those customers at that date are excluded", "艾录与该等客户在该日已有的合同及供货关系不在此列",
  "the price will be no less favourable than that offered to any other distributor in the Territory for comparable volumes and terms", "其价格不得劣于艾录在合作区域内就可比数量及条件向任何其他经销商提供的价格",
  "AILU shall first offer that appointment to Ulusoy on the terms it proposes to offer the third party", "应首先按拟向第三方提出的同等条件向 Ulusoy 发出指定邀约",
  "Each Party's total liability", "the tribunal has one (1) arbitrator", "仲裁庭由一（1）名仲裁员组成",
  "within six (6) months of signing this MOU, the cost of the booth (space rental, stand construction and booth services) is shared equally", "展位费用（场地租金、展台搭建及展位服务）由双方平均分担",
  "Ulusoy shall respond within thirty (30) days", "the Ulusoy bank account stated in the relevant project agreement", "相关项目协议中载明的 Ulusoy 银行账户"]
RX = [r"the commission is \S+% of the contract value", r"liquidated damages equal to \S+% of the contract value", r"佣金为合同金额的\S+?%", r"相当于合同金额\S+?%的违约金"]
HL = re.compile("|".join([re.escape(x) for x in sorted(LIT, key=len, reverse=True)] + RX))
NOTE = ("INTERNAL REVIEW COPY — yellow marks commercial or legal points that need Ulusoy management approval. Send the clean version, not this one.",
        "内部审阅稿——黄色标注为需 Ulusoy 管理层批准的商务或法律要点。请发送清洁版，勿发送本稿。")

PH = re.compile(r"\[[^\]]*\]")

def phs(text):
    out, i = [], 0
    for m in PH.finditer(text):
        if m.start() > i: out.append((text[i:m.start()], False))
        out.append((m.group(0), True)); i = m.end()
    if i < len(text): out.append((text[i:], False))
    return out

def segs(text):
    if not REVIEW: return [(text, False)]
    out, i = [], 0
    for m in HL.finditer(text):
        if m.start() > i: out.append((text[i:m.start()], False))
        out.append((m.group(0), True)); i = m.end()
    if i < len(text): out.append((text[i:], False))
    return out


def font(run, size=9.5, bold=False, color=None, italic=False):
    run.font.size = Pt(size); run.bold = bold; run.italic = italic; run.font.name = "Arial"
    rpr = run._element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    rf.set(qn("w:eastAsia"), "Microsoft YaHei")
    if color: run.font.color.rgb = RGBColor.from_string(color)

def para(container, text, size=9.5, bold=False, color=None, align=None, after=4, before=0):
    p = container.add_paragraph() if hasattr(container, "add_paragraph") else container
    lines = text.split("\n")
    for i, line in enumerate(lines):
        r = None
        for piece0, hl in segs(line):
          for piece, red in phs(piece0):
            r = p.add_run(piece); font(r, size, bold or red, "D00000" if red else color)
            if hl:
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
                shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), "FFF176")
                r._element.get_or_add_rPr().append(shd)
        if r is not None and i < len(lines) - 1: r.add_break()
    pf = p.paragraph_format; pf.space_after = Pt(after); pf.space_before = Pt(before); pf.line_spacing = 1.15
    if align is not None: p.alignment = align
    return p

def no_borders(tbl):
    b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:val"), "nil"); b.append(x)
    tbl._tbl.tblPr.append(b)

def two_col(doc, rows, head=None):
    t = doc.add_table(rows=0, cols=2); no_borders(t); t.autofit = False
    if head:
        c = t.add_row().cells
        for j, txt in enumerate(head):
            c[j].width = Cm(8.6); c[j].paragraphs[0].text = ""
            para(c[j].paragraphs[0], txt, 10, True, BLUE, before=6, after=2)
    for en, zh in rows:
        c = t.add_row().cells
        for j, txt in enumerate((en, zh)):
            c[j].width = Cm(8.6); c[j].paragraphs[0].text = ""
            para(c[j].paragraphs[0], txt, 9.2 if j == 0 else 9.4, after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

def build_docx(d):
    doc = Document()
    for sec in doc.sections:
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        sec.left_margin = sec.right_margin = Cm(1.8); sec.top_margin = Cm(1.6); sec.bottom_margin = Cm(1.6)
        fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run(f"{d['short']} × Ulusoy — Memorandum of Understanding · {DRAFT[0]} / {DRAFT[1]}"); font(r, 7.5, color=MUTED)
    para(doc, DRAFT[0] + "  ·  " + DRAFT[1], 8.5, True, "C8102E", WD_ALIGN_PARAGRAPH.RIGHT, after=8)
    para(doc, d["title"][0], 16, True, NAVY, WD_ALIGN_PARAGRAPH.CENTER, after=2)
    para(doc, d["title"][1], 15, True, NAVY, WD_ALIGN_PARAGRAPH.CENTER, after=4)
    para(doc, d["subtitle"][0], 10.5, False, BLUE, WD_ALIGN_PARAGRAPH.CENTER, after=2)
    para(doc, d["subtitle"][1], 10.5, False, BLUE, WD_ALIGN_PARAGRAPH.CENTER, after=12)
    two_col(doc, d["parties"], ("Parties", "协议双方"))
    two_col(doc, d["recitals"], ("Background", "鉴于"))
    for h_en, h_zh, rows in d["clauses"]:
        two_col(doc, rows, (h_en, h_zh))
    two_col(doc, [WITNESS])
    t = doc.add_table(rows=1, cols=2); no_borders(t)
    for j, (en, zh) in enumerate(d["sign"]):
        c = t.rows[0].cells[j]; c.width = Cm(8.6); c.paragraphs[0].text = ""
        para(c.paragraphs[0], en, 9.5, True, NAVY, before=10, after=0)
        para(c, zh, 9.5, True, NAVY, after=10)
        for l_en, l_zh in SIGN_LINES:
            para(c, f"{l_en} / {l_zh}:", 8.5, color=MUTED, after=0, before=8)
            para(c, "_______________________________", 9.5, after=2)
    two_col(doc, d["annex"][1:], d["annex"][0])
    two_col(doc, d["annex_b"][1:], d["annex_b"][0])
    doc.save((OUT + "review/" + d["file"] + " - REVIEW" if REVIEW else OUT + d["file"]) + ".docx")


CSS = """@page{size:A4;margin:15mm 16mm 16mm 16mm}
body{font-family:"Liberation Sans",Arial,"Microsoft YaHei","WenQuanYi Zen Hei",sans-serif;color:#16293C;font-size:8.8pt;line-height:1.45}
.draft{text-align:right;color:#C8102E;font-weight:bold;font-size:8pt;letter-spacing:1pt}
h1{text-align:center;color:#0F2B45;font-size:16pt;letter-spacing:2pt;margin:6pt 0 0}
h1.zh{font-size:15pt;letter-spacing:3pt;margin:2pt 0 4pt}
.sub{text-align:center;color:#1C6EA8;font-size:10pt;margin:0 0 3pt;white-space:pre-line}
.rule{border-top:1.5px solid #1C6EA8;margin:10pt 0 6pt}
.row{display:grid;grid-template-columns:1fr 1fr;column-gap:16pt;break-inside:avoid}
.row p{margin:0 0 5pt;text-align:justify}.row .zh{font-family:"Microsoft YaHei","WenQuanYi Zen Hei",sans-serif;font-size:9pt;line-height:1.6}
.h{color:#1C6EA8;font-weight:bold;font-size:9.8pt;margin:9pt 0 3pt;break-after:avoid}
.sig{display:grid;grid-template-columns:1fr 1fr;column-gap:16pt;margin-top:14pt;break-inside:avoid}
.sig b{color:#0F2B45;display:block}.sl{color:#5B6B7C;font-size:8pt;margin-top:11pt}.ln{border-bottom:1px solid #16293C;height:16pt}
.annex{margin-top:14pt;border-top:1px solid #D9E7F4;padding-top:6pt}
mark{background:#FFF176;padding:0 1px}.ph{color:#D00000;font-weight:bold}.note{background:#FFF8D6;border:1px solid #E6C200;color:#6B4E00;font-weight:bold;padding:6pt 8pt;margin:6pt 0;font-size:8.6pt}"""

def hx(t):
    def red(x):
        return "".join(f"<span class='ph'>{html.escape(q)}</span>" if r else html.escape(q) for q, r in phs(x))
    return "".join(f"<mark>{red(p)}</mark>" if h else red(p) for p, h in segs(t))

def row(en, zh):
    return f"<div class='row'><p>{hx(en)}</p><p class='zh'>{hx(zh)}</p></div>"

def head(en, zh):
    return f"<div class='row'><div class='h'>{html.escape(en)}</div><div class='h zh'>{html.escape(zh)}</div></div>"

def build_pdf(d):
    b = [f"<div class='draft'>{DRAFT[0]} · {DRAFT[1]}</div>",  f"<h1>{d['title'][0]}</h1><h1 class='zh'>{d['title'][1]}</h1>",
         f"<div class='sub'>{html.escape(d['subtitle'][0])}</div><div class='sub'>{d['subtitle'][1]}</div><div class='rule'></div>",
         head("Parties", "协议双方")] + [row(*r) for r in d["parties"]] + [head("Background", "鉴于")] + [row(*r) for r in d["recitals"]]
    for h_en, h_zh, rows in d["clauses"]:
        b.append(f"<div style='break-inside:avoid'>{head(h_en, h_zh)}{row(*rows[0])}</div>")
        b += [row(*r) for r in rows[1:]]
    b.append(row(*WITNESS))
    sig = "<div class='sig'>"
    for en, zh in d["sign"]:
        sig += f"<div><b>{hx(en)}</b><b>{hx(zh)}</b>" + "".join(f"<div class='sl'>{a} / {z}</div><div class='ln'></div>" for a, z in SIGN_LINES) + "</div>"
    b.append(sig + "</div>")
    b.append("<div class='annex'>" + head(*d["annex"][0]) + "".join(row(*r) for r in d["annex"][1:]) + head(*d["annex_b"][0]) + "".join(row(*r) for r in d["annex_b"][1:]) + "</div>")
    hp = S + d["short"] + ("_review" if REVIEW else "") + ".html"
    open(hp, "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(b)}</body></html>")
    pdf = (OUT + "review/" + d["file"] + " - REVIEW" if REVIEW else OUT + d["file"]) + ".pdf"
    foot = f"{d['short']} × Ulusoy — MOU · Draft for discussion · <span class=pageNumber></span> / <span class=totalPages></span>"
    subprocess.run(["node", "-e", f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{hp}');await p.pdf({{path:{pdf!r},format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:`<div style="font-size:7px;color:#5B6B7C;width:100%;text-align:center;font-family:Arial">{foot}</div>`}});await b.close();}})()"""], check=True)


if __name__ == "__main__":
    for rv in (False, True):
        REVIEW = rv
        for k in COMPANIES:
            d = build(k); build_docx(d); build_pdf(d); print("built", d["file"], "review" if rv else "clean")
