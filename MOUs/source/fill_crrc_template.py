# -*- coding: utf-8 -*-
"""Fills CRRC Zhuzhou Institute's own MOU template (shared by CRRC) with Ulusoy's details and a small set of
Ulusoy additions. Produces a clean copy and a copy with Ulusoy's changes highlighted (for CRRC's legal review).
Usage: python3 fill_crrc_template.py <template.docx> <out_dir>"""
import copy, re, sys
import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.shared import RGBColor, Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC, OUT = sys.argv[1], sys.argv[2]
PH = re.compile(r"(\[[^\]]*\]|\*\*[^*]+\*\*)")
UL = "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş."
ADDR_EN = "Levent Mah. Şefik Sk. No:1, Levent, Beşiktaş, İstanbul, Türkiye"
ADDR_ZH = "土耳其伊斯坦布尔省贝西克塔什区勒文特街区 Şefik 街1号（Levent Mah. Şefik Sk. No:1, Levent, Beşiktaş, İstanbul, Türkiye）"


def write(p, text, mark):
    """Replace paragraph text, keeping the first run's formatting. **x** = bold, [x] = red placeholder."""
    base = p.runs[0] if p.runs else None
    rpr = copy.deepcopy(base._element.rPr) if base is not None and base._element.rPr is not None else None
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    for piece in PH.split(text):
        if not piece:
            continue
        bold = piece.startswith("**")
        t = piece[2:-2] if bold else piece
        r = p.add_run(t)
        if rpr is not None:
            r._element.insert(0, copy.deepcopy(rpr))
        r.bold = True if bold else (None if rpr is None else r.bold and False or None)
        if bold:
            r.bold = True
        r.font.underline = None
        if t.startswith("[") and t.endswith("]"):
            r.font.color.rgb = RGBColor(0xD0, 0x00, 0x00); r.bold = True
        if mark:
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW


def after(p, text, mark):
    n = copy.deepcopy(p._p)
    p._p.addnext(n)
    q = docx.text.paragraph.Paragraph(n, p._parent)
    write(q, text, mark)
    return q


def delete(p):
    p._p.getparent().remove(p._p)


def build(mark):
    d = docx.Document(SRC)
    P = list(d.paragraphs)
    E = {}  # index -> new text (all are Ulusoy changes)
    E[5] = UL
    E[6] = "（土耳其 Ulusoy 集团成员企业）"
    E[29] = f"**{UL}** (hereinafter referred to as “**Party B**”), a company duly established and existing under the laws of the Republic of Türkiye with business registration (MERSİS) number [MERSİS no.] and business address at {ADDR_EN}."
    E[30] = f"**{UL}**（以下称“**乙方**”），是一家依据土耳其共和国法律注册成立并有效存续的公司，商业登记（MERSİS）编号为[MERSİS 编号]，注册地址为{ADDR_ZH}。"
    E[32] = f"CRRC Zhuzhou Institute Co., Ltd and {UL} hereinafter collectively referred to as the “Parties” or each of them as a “Party”."
    E[33] = f"中车株洲电力机车研究所有限公司和 {UL} 在下文合称为“双方”，并分别称为“一方”。"
    E[37] = ("The Parties, leveraging their respective strengths, intend to cooperate comprehensively in wind power, solar, energy storage and other new-energy "
             "projects in Türkiye and the surrounding region (including the Balkans, the Middle East and Gulf, and Central Asia and the Caucasus), including but not "
             "limited to: (1) Party B identifying, developing and introducing wind power and new-energy projects and customers in that region to Party A; "
             "(2) Party A providing wind turbines, key components and related new-energy products, technical solutions and services for those projects; and "
             "(3) the Parties jointly promoting tenders, commercial negotiations and project implementation.")
    E[38] = "双方发挥各自优势，重点围绕土耳其及周边地区（包括巴尔干、中东及海湾、中亚及高加索地区）的风电、光伏、储能及其他新能源项目等领域进行全面合作，合作内容包括但不限于："
    E[39] = ("（1）乙方在上述区域内识别、开发并向甲方推荐风电及新能源项目和客户；（2）甲方为上述项目提供风力发电机组、关键部件及相关新能源产品、技术方案和服务；"
             "（3）双方共同推动项目投标、商务谈判及项目落地。")
    E[44] = ("1.2 After the Parties enter into the MOU, the commercial negotiation will be timely commenced on the projects listed in Annex 1 based on the demands and the progress "
             "of overseas projects. The Parties currently estimate the timeline for the key milestones for the projects and form relevant attachments. A project introduced by "
             "Party B is added to Annex 1 upon written confirmation (including by email) by both Parties.")
    E[45] = "1.2 双方在本备忘录签订后，视海外项目需要和进展情况，适时启动备忘录附件列表（附件一）所列项目的工作。双方将预计附件项目工作的关键时间节点及安排表，并形成相关附件。乙方引荐的项目经双方书面（包括电子邮件）确认后，即纳入附件一。"
    E[48] = ("1.3.1 Party B is responsible for identifying and developing projects and customers in Türkiye and the surrounding region, coordinating with customers, developers, "
             "EPC contractors and local partners, and supporting tenders and commercial negotiations.")
    E[49] = "1.3.1 乙方负责在土耳其及周边地区识别并开发项目及客户，协调客户、开发商、EPC 总包商及本地合作伙伴，并支持项目投标及商务谈判。"
    E[50] = "1.3.2 Party A shall provide support in terms of market brand, supply chain, technical solutions and offers, and other aspects."
    E[51] = "1.3.2 甲方提供市场品牌、供应链、技术方案及报价等方面的支撑。"
    E[87] = f"If to {UL}:"
    E[88] = f"Address: {ADDR_EN}"
    E[89] = "Name of the contact person: [name]"
    E[90] = "Email of the contact person: [email]"
    E[91] = UL
    E[92] = "地址：土耳其伊斯坦布尔省贝西克塔什区勒文特街区 Şefik 街1号"
    E[93] = "电话：[电话]"
    E[94] = "联系人：[姓名]"
    E[95] = "邮箱：[邮箱]"
    E[96] = "**EXCLUSIVITY 排他性**"
    E[98] = ("6.1 Until the signing of the definitive agreement for the relevant project, and in any case during the term of this MOU, Party B shall not offer wind turbines "
             "of any manufacturer other than Party A for the projects listed in Annex 1, and shall not enter into talks or negotiations with any other wind turbine "
             "manufacturer on those projects.")
    E[99] = ("6.1 直至相关项目正式协议签署之日，且无论如何在本备忘录有效期内，乙方不得就附件一所列项目推荐除甲方以外任何制造商的风力发电机组，亦不得就该等项目与任何其他风电机组制造商进行讨论或谈判。")
    for i, t in E.items():
        write(P[i], t, mark)
    # new paragraphs (inserted after existing ones; process bottom-up so indices stay valid)
    q = after(P[99], "6.2 During the term of this MOU and for twelve (12) months after its expiry or termination, Party A shall not, directly or through its affiliates or "
                     "other agents, negotiate or contract with the customers or developers of the projects listed in Annex 1 in relation to those projects, except together "
                     "with Party B or with Party B's written consent.", mark)
    q = after(q, "6.2 在本备忘录有效期内及其期满或终止后十二（12）个月内，除与乙方共同进行或经乙方书面同意外，甲方不得直接或通过其关联公司或其他代理，就附件一所列项目与该等项目的客户或开发商进行谈判或签约。", mark)
    q = after(q, "6.3 This clause 6 applies to wind turbines only and does not restrict Party B from cooperating with other suppliers for other products (such as transformers, "
                 "substations or cables).", mark)
    after(q, "6.3 本第6条仅适用于风力发电机组，不限制乙方就其他产品（如变压器、变电站或电缆）与其他供应商开展合作。", mark)
    q = after(P[51], "1.4 For each project in Annex 1 that proceeds, the Parties will sign a separate agreement setting out Party B's scope of services and service fee "
                     "before Party A submits its binding offer to the customer.", mark)
    after(q, "1.4 对于附件一中推进的每个项目，双方将在甲方向客户提交有约束力的报价之前另行签订协议，约定乙方的服务内容及服务费。", mark)
    delete(P[97])  # template drafting note (exclusivity)
    # signature table: Party B name
    cell = d.tables[0].rows[0].cells[1]
    write(cell.paragraphs[0], UL, mark)
    # Annex 1 (referred to in 1.2 but missing from the template)
    body = d.element.body
    pb = OxmlElement("w:p"); r = OxmlElement("w:r"); br = OxmlElement("w:br"); br.set(qn("w:type"), "page"); r.append(br); pb.append(r)
    body.insert(len(body) - 1, pb)
    h = d.add_paragraph(); rr = h.add_run("Annex 1 – Project List  附件一 项目清单"); rr.bold = True; rr.font.size = Pt(12); rr.font.name = "Times New Roman"
    if mark: rr.font.highlight_color = WD_COLOR_INDEX.YELLOW
    n = d.add_paragraph(); rn = n.add_run("Projects introduced by Party B and confirmed in writing (including by email) by both Parties under clause 1.2. "
                                          "乙方引荐并经双方依第1.2条书面（包括电子邮件）确认的项目。"); rn.font.size = Pt(11); rn.font.name = "Times New Roman"
    if mark: rn.font.highlight_color = WD_COLOR_INDEX.YELLOW
    t = d.add_table(rows=4, cols=6)
    try:
        t.style = "Table Grid"
    except Exception:
        pass
    hdr = ["No. 序号", "Project 项目", "Country 国家", "Products 产品", "Date introduced 引荐日期", "Confirmed by 确认方式"]
    for j, x in enumerate(hdr):
        c = t.rows[0].cells[j]; c.paragraphs[0].text = ""; rh = c.paragraphs[0].add_run(x); rh.bold = True; rh.font.size = Pt(9.5)
    for i in range(1, 4):
        t.rows[i].cells[0].paragraphs[0].add_run(str(i)).font.size = Pt(9.5)
    # borders in case "Table Grid" is missing
    tblPr = t._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:val"), "single"); x.set(qn("w:sz"), "4"); x.set(qn("w:color"), "808080"); b.append(x)
    tblPr.append(b)
    return d


build(False).save(OUT + "/Ulusoy - CRRC - MOU (CRRC template, EN + ZH).docx")
build(True).save(OUT + "/Ulusoy - CRRC - MOU (CRRC template, EN + ZH) - Ulusoy changes marked.docx")
print("ok")
