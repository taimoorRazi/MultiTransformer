# -*- coding: utf-8 -*-
"""Revises the Isken WPP three-party cooperation agreement draft (CRRC's draft) with Ulusoy's additions.
Usage: python3 revise_isken.py <source.docx> <out_dir>"""
import copy, re, sys
import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.shared import RGBColor

SRC, OUT = sys.argv[1], sys.argv[2]
PH = re.compile(r"(\[[^\]]*\])")


def write(p, text, mark):
    base = p.runs[0] if p.runs else None
    rpr = copy.deepcopy(base._element.rPr) if base is not None and base._element.rPr is not None else None
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    for piece in PH.split(text):
        if not piece:
            continue
        r = p.add_run(piece)
        if rpr is not None:
            r._element.insert(0, copy.deepcopy(rpr))
        r.font.underline = None
        if piece.startswith("[") and piece.endswith("]"):
            r.font.color.rgb = RGBColor(0xD0, 0x00, 0x00); r.bold = True
        if mark:
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW


def clone_after(anchor, model, text, mark):
    n = copy.deepcopy(model._p)
    anchor._p.addnext(n)
    q = docx.text.paragraph.Paragraph(n, anchor._parent)
    write(q, text, mark)
    return q


def chain(anchor, items, mark):
    """items: list of (model_paragraph, text)."""
    a = anchor
    for model, text in items:
        a = clone_after(a, model, text, mark)
    return a


ZH_CRRC = "中车株洲电力机车研究所有限公司（通过其风电事业部行事，以下简称“CRRC ZIC WIND”）"
EN_CRRC = "CRRC Zhuzhou Institute Co., Ltd., acting through its Wind Power Business Unit (hereinafter referred to as \"CRRC ZIC WIND\")"


def build(mark):
    d = docx.Document(SRC)
    P = list(d.paragraphs)
    # --- Chinese part
    write(P[2], "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.（以下简称“Ulusoy”）、浙江国贸东方机电工程股份有限公司（以下简称“Orient”）与" + ZH_CRRC +
          "（以下单称“一方”，合称“三方”）就共同推进土耳其 Isken 阿达纳风电项目（装机容量约[●]兆瓦，业主为[业主法定名称]（以下简称“业主”），以下简称“本项目”），经友好讨论，达成如下协议：", mark)
    zh_main, zh_sub = P[10], P[6]
    last = chain(P[9], [(zh_sub, "3.5 如本项目因第3.2条或第3.4条终止后二十四（24）个月内在任何一方参与下重新启动，本协议重新适用。终止前已签订合同项下 Ulusoy 的服务费仍应支付；第四条至第七条在本协议终止后按其规定的期限继续有效。")], mark)
    last = chain(last, [
        (zh_main, "服务费。Ulusoy 有权就其在本协议项下提供的服务收取服务费，服务费为[●]。"),
        (zh_sub, "4.1 除三方另有书面约定外，服务费由与业主签订合同的一方支付，按其每次收到业主付款的比例，在收款后十五（15）日内凭 Ulusoy 开具的发票支付。"),
        (zh_sub, "4.2 服务费适用于就本项目与业主或其关联公司签订的每一份合同（包括变更及扩展），不因由哪一方签约而受影响。"),
        (zh_main, "不规避。在本协议有效期内及其终止后二十四（24）个月内（因第3.3条终止的除外），除与 Ulusoy 共同进行或经 Ulusoy 书面同意外，Orient 和 CRRC ZIC WIND 均不得直接或间接就本项目与业主进行谈判或签约；在该期间内就本项目签订的任何合同均适用第四条。在本协议有效期内，Ulusoy 不得就本项目推荐除 CRRC ZIC WIND 以外任何制造商的风力发电机组。"),
        (zh_main, "保密。各方应对从其他方获得的与本项目相关的所有非公开信息（包括业主及商务信息）予以保密，未经提供方书面同意不得向任何第三方披露或用于本项目以外的目的。本条在本协议终止后继续有效三（3）年。"),
        (zh_main, "适用法律及争议解决。本协议适用中华人民共和国法律。因本协议引起的争议，三方应友好协商解决；协商不成的，提交中国国际经济贸易仲裁委员会按其届时有效的仲裁规则进行仲裁，仲裁语言为英文。本协议以中英文书就，如两种文本存在不一致，以英文文本为准。"),
    ], mark)
    # --- English part
    write(P[35], "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş. (hereinafter referred to as \"Ulusoy\"), Zhejiang Guomao Orient Electromechanical Engineering Co., Ltd. "
                 "(hereinafter referred to as \"Orient\") and " + EN_CRRC + " (each a \"Party\" and together the \"Parties\"), following friendly discussions on the joint "
                 "advancement of the Isken Adana Wind Power Project in Türkiye (approximately [●] MW, owned by [owner's legal name] (the \"Owner\"), the \"Project\"), "
                 "have reached the following agreement:", mark)
    en_main, en_sub = P[43], P[39]
    last = chain(P[42], [(en_sub, "3.5\tIf the Project is revived within twenty-four (24) months after termination under Clause 3.2 or 3.4 with the participation of any Party, "
                                  "this Agreement applies again. Ulusoy's service fee on contracts signed before termination remains payable, and Clauses 4 to 7 survive "
                                  "termination for the periods stated in them.")], mark)
    chain(last, [
        (en_main, "4.\tService fee. Ulusoy is entitled to a service fee of [●] for its services under this Agreement."),
        (en_sub, "4.1\tUnless the Parties agree otherwise in writing, the service fee is paid by the Party that signs the contract with the Owner, in proportion to "
                 "each payment it receives from the Owner, within fifteen (15) days of receipt, against Ulusoy's invoice."),
        (en_sub, "4.2\tThe service fee applies to every contract signed with the Owner or its affiliates for the Project, including variations and extensions, "
                 "regardless of which Party signs it."),
        (en_main, "5.\tNon-circumvention. During the term of this Agreement and for twenty-four (24) months after its termination (other than under Clause 3.3), "
                  "Orient and CRRC ZIC WIND shall not, directly or indirectly, negotiate or contract with the Owner for the Project except together with Ulusoy "
                  "or with Ulusoy's written consent, and Clause 4 applies to any contract signed for the Project in that period. During the term of this Agreement, "
                  "Ulusoy shall not offer wind turbines of any manufacturer other than CRRC ZIC WIND for the Project."),
        (en_main, "6.\tConfidentiality. Each Party keeps confidential all non-public information received from the other Parties in relation to the Project, "
                  "including Owner and commercial information, and shall not disclose it to any third party or use it for any other purpose without the "
                  "provider's written consent. This clause survives for three (3) years after termination."),
        (en_main, "7.\tGoverning law and disputes. This Agreement is governed by the laws of the People's Republic of China. Disputes shall first be resolved by "
                  "friendly consultation and, failing that, by arbitration at the China International Economic and Trade Arbitration Commission under its rules "
                  "then in force, in the English language. This Agreement is made in Chinese and English; in case of inconsistency, the English text prevails."),
    ], mark)
    write(P[43], "8.\tThis Agreement is made in six counterparts, with each Party holding two.", mark)
    write(P[44], "9.\tMatters not covered herein shall be separately negotiated by the three Parties.", mark)
    # --- signature blocks: legal entity
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    if p.text.strip() == "中车株洲电力机车研究所有限公司风电事业部":
                        write(p, "中车株洲电力机车研究所有限公司（风电事业部）", mark)
                    elif p.text.strip() == "Wind Power Business Unit of CRRC Zhuzhou Electric Locomotive Research Institute Co., Ltd.":
                        write(p, "CRRC Zhuzhou Institute Co., Ltd. (Wind Power Business Unit)", mark)
    # English intro also named the business unit as the party; Chinese clause 3.3 text keeps "中车株洲所风电"
    return d


build(False).save(OUT + "/Isken WPP Cooperation Agreement (EN + ZH) - Ulusoy revised.docx")
build(True).save(OUT + "/Isken WPP Cooperation Agreement (EN + ZH) - Ulusoy revised - changes marked.docx")
print("ok")
