# -*- coding: utf-8 -*-
"""Light MOU: non-binding framework with a short binding core (registration, non-circumvention,
fee protection, confidentiality, compliance, law). Used where the counterparty (e.g. a large SOE)
expects a non-binding MOU and fees are agreed project by project."""


def build_light(c, ULUSOY, TERRITORY_EN, TERRITORY_ZH):
    S, SZ = c["short"]
    terr = c.get("territory", (TERRITORY_EN, TERRITORY_ZH))
    parties = [
        (f"This Memorandum of Understanding (the \"MOU\") is entered into on [date] in {c['place'][0]} by and between:",
         f"本谅解备忘录（以下简称“本备忘录”）由以下双方于[日期]在{c['place'][1]}签订："),
        ("(1) " + c["party"][0] + "; and", "（1）" + c["party"][1] + "；以及"),
        ("(2) " + ULUSOY["en"] + ".", "（2）" + ULUSOY["zh"] + "。"),
        (f"{S} and Ulusoy are each a \"Party\" and together the \"Parties\".", f"{SZ}与 Ulusoy 以下单称“一方”，合称“双方”。"),
    ]
    recitals = [
        ("A. " + c["recital"][0], "A. " + c["recital"][1]),
        ("B. Ulusoy is a member of the Ulusoy Group, a family-owned group founded in Türkiye in 1937, with long-standing relationships with industrial, energy and infrastructure companies in Türkiye and access to customers and projects across the Territory.",
         "B. Ulusoy 是 Ulusoy 集团的成员企业。Ulusoy 集团是一家于1937年在土耳其创立的家族企业，与土耳其的工业、能源及基础设施企业保持长期合作关系，并在合作区域内拥有客户及项目资源。"),
        (f"C. The Parties wish to set out a framework for long-term cooperation in which Ulusoy develops the market for {S}'s Products in the Territory, and to agree simple rules that protect the customers and projects Ulusoy introduces.",
         f"C. 双方希望确立长期合作框架，由 Ulusoy 在合作区域内开发{SZ}合作产品的市场，并约定保护 Ulusoy 所引荐客户及项目的简明规则。"),
        ("NOW, THEREFORE, the Parties agree as follows:", "为此，双方达成如下约定："),
    ]
    cl = []
    cl.append(("1. Purpose", "第一条 目的", [
        (f"1.1 This MOU records the Parties' intention to cooperate in developing the market for {S}'s Products in the Territory. Except as stated in Clause 13, it does not oblige either Party to enter into any contract.",
         f"1.1 本备忘录记录双方在合作区域内共同开发{SZ}合作产品市场的意向。除第十三条另有规定外，本备忘录不使任何一方负有订立任何合同的义务。")]))
    cl.append(("2. Scope", "第二条 合作范围", [
        (f"2.1 Products. \"Products\" means {c['products'][0]}.", f"2.1 合作产品。“合作产品”指{c['products'][1]}。"),
        (f"2.2 Territory. \"Territory\" means {terr[0]}.", f"2.2 合作区域。“合作区域”指{terr[1]}。"),
        (f"2.3 Non-exclusive. This MOU is non-exclusive. Each Party may cooperate with other parties, subject to Clauses 5 to 7. Clauses 5 to 7 also apply to {S}'s affiliates, and {S} shall procure that they comply with them.",
         f"2.3 非排他。本备忘录为非排他性安排。双方均可与其他方合作，但须遵守第五条至第七条。第五条至第七条同样适用于{SZ}的关联公司，{SZ}应促使其关联公司遵守。"),
    ]))
    cl.append(("3. Roles of the Parties", "第三条 双方职责", [
        (f"3.1 Ulusoy intends to {c['ulusoy_roles'][0]}.", f"3.1 Ulusoy 拟{c['ulusoy_roles'][1]}。"),
        (f"3.2 {S} intends to {c['party_roles'][0]}.", f"3.2 {SZ}拟{c['party_roles'][1]}。"),
        ("3.3 Each Party acts as an independent contractor. Neither Party may bind the other without prior written consent.", "3.3 双方均为独立的合同主体。未经对方事先书面同意，任何一方均无权约束对方。"),
    ]))
    cl.append(("4. Cooperation and Project Agreements", "第四条 合作及项目协议", [
        (f"4.1 The Parties intend to develop the cooperation in stages: market development, first orders, and a long-term presence in the Territory, and will discuss in good faith {c['definitive'][0]} within six (6) months of signing this MOU.",
         f"4.1 双方拟分阶段推进合作：市场开发、首批订单及在合作区域内的长期布局，并将在本备忘录签署后六（6）个月内本着诚信原则商谈{c['definitive'][1]}。"),
        (f"4.2 Project agreements. For each Registered Opportunity that proceeds, the Parties will sign a project agreement (for example a service agreement, or a tripartite agreement with the customer or contractor) setting out Ulusoy's services and its fee. The Parties will agree the project agreement before {S} submits its binding offer to the customer.",
         f"4.2 项目协议。对于每个推进中的登记项目，双方将签订项目协议（例如服务协议，或与客户或总包商签订的三方协议），约定 Ulusoy 的服务内容及服务费。双方将在{SZ}向客户提交有约束力的报价之前商定该项目协议。"),
        ("4.3 Ulusoy's fee is consideration for genuine market-development, sales-support and coordination services, is agreed in writing for each project, and is paid only to Ulusoy's bank account against Ulusoy's invoice.",
         "4.3 Ulusoy 的服务费系其提供真实的市场开发、销售支持及协调服务的对价，逐个项目书面约定，并凭 Ulusoy 开具的发票仅支付至 Ulusoy 的银行账户。"),
        ("4.4 Where the Parties have signed or sign a separate agreement for a specific project, that agreement prevails for that project and no fee is payable twice for the same contract.",
         "4.4 如双方已经或将要就某一具体项目签订单独协议，该协议对该项目优先适用，同一合同不重复支付服务费。"),
        (f"4.5 {S} intends to treat Ulusoy as a preferred partner for market development in Türkiye and to discuss with Ulusoy first before appointing another representative for the Products in Türkiye.",
         f"4.5 {SZ}拟将 Ulusoy 作为其在土耳其市场开发方面的优先合作伙伴，并在为合作产品于土耳其指定其他代表之前首先与 Ulusoy 进行商谈。"),
    ]))
    cl.append(("5. Registration of Opportunities", "第五条 项目登记", [
        (f"5.1 Ulusoy may register any customer or project in the Territory (a \"Registered Opportunity\") by written notice (including email) to {S}'s contact person, stating the customer, the project and the Products of interest (see Annex B).",
         f"5.1 Ulusoy 可通过向{SZ}联系人发出书面通知（包括电子邮件）登记合作区域内的任何客户或项目（“登记项目”），注明客户、项目及意向合作产品（见附件B）。"),
        (f"5.2 {S} shall confirm or reject the registration within ten (10) working days. If {S} does not reply within that period, the registration is deemed accepted. {S} may reject a registration only if, before the notice, it was already in active discussions with that customer on the same project, and shall say so in writing.",
         f"5.2 {SZ}应在十（10）个工作日内确认或拒绝登记。如{SZ}在该期限内未答复，视为接受登记。{SZ}仅可在通知之前已就同一项目与该客户进行实质性洽谈的情况下拒绝登记，并应书面说明。"),
        ("5.3 A Registered Opportunity covers the customer and its affiliates for the project named in the notice, including its later phases, expansions and related service agreements.",
         "5.3 登记项目涵盖该客户及其关联公司在通知所列项目上的合作，包括该项目后续阶段、扩建及相关服务协议。"),
        ("5.4 A registration is protected for twenty-four (24) months from acceptance and is renewed for further twelve (12) month periods while discussions, offers or orders with the customer continue.",
         "5.4 登记自接受之日起受保护二十四（24）个月，并在与该客户的洽谈、报价或订单持续期间续期，每次续期十二（12）个月。"),
        (f"5.5 Introductions before signing. Any customer or project that Ulusoy introduced to {S} in writing (including by email or messaging) before signing becomes a Registered Opportunity when Ulusoy confirms it by notice within thirty (30) days of signing.",
         f"5.5 签署前的引荐。Ulusoy 在本备忘录签署前以书面形式（包括电子邮件或即时通讯）向{SZ}引荐的任何客户或项目，经 Ulusoy 在签署后三十（30）日内发出通知确认后即成为登记项目。"),
        ("5.6 Purchases of Products for a Registered Opportunity through an EPC contractor, developer, investor or affiliate of the customer are treated as purchases by the Registered Opportunity.",
         "5.6 通过 EPC 总包商、开发商、投资方或客户关联公司为登记项目采购合作产品，视为登记项目的采购。"),
    ]))
    cl.append(("6. Non-Circumvention", "第六条 不规避", [
        (f"6.1 {S} shall not, directly or indirectly (including through its affiliates or other agents), negotiate or contract with a Registered Opportunity except together with Ulusoy or with Ulusoy's written consent.",
         f"6.1 未经 Ulusoy 参与或书面同意，{SZ}不得直接或间接（包括通过其关联公司或其他代理）与登记项目进行谈判或签约。"),
        (f"6.2 Any enquiry that {S} receives from a Registered Opportunity shall be passed to Ulusoy within five (5) working days.",
         f"6.2 {SZ}收到登记项目的任何询价，应在五（5）个工作日内转交 Ulusoy。"),
        (f"6.3 {S} shall not use information received from Ulusoy to approach any customer independently.", f"6.3 {SZ}不得利用从 Ulusoy 获得的信息独立接触任何客户。"),
    ]))
    cl.append(("7. Protection of Ulusoy's Fee", "第七条 Ulusoy 服务费的保障", [
        (f"7.1 If {S} or its affiliates sign a contract with a Registered Opportunity in breach of Clause 6, or without a project agreement under Clause 4.2, Ulusoy is entitled to a fee on that contract not lower than the fee agreed between the Parties for comparable projects.",
         f"7.1 如{SZ}或其关联公司违反第六条，或未依第4.2条签订项目协议而与登记项目签订合同，Ulusoy 有权就该合同获得服务费，且不低于双方就同类项目约定的服务费。"),
        ("7.2 Clauses 5 to 7 continue to apply to Registered Opportunities for twelve (12) months after this MOU expires or is terminated.",
         "7.2 本备忘录期满或终止后十二（12）个月内，第五条至第七条继续适用于登记项目。"),
    ]))
    cl.append(("8. First Joint Actions", "第八条 首批合作行动", [(f"8.{i+1} " + en, f"8.{i+1} " + zh) for i, (en, zh) in enumerate(c["actions"])]))
    cl.append(("9. Costs and Exhibitions", "第九条 费用及展会", [
        ("9.1 Each Party bears its own costs, unless agreed otherwise in writing.", "9.1 除另有书面约定外，双方各自承担己方费用。"),
        ("9.2 The Parties intend to exhibit the Products jointly at a relevant trade fair in the Territory within the first year and to share the cost of the booth (space rental, stand construction and booth services) equally. Personnel and travel costs remain with each Party.",
         "9.2 双方拟在第一年内共同参加合作区域内的相关展会展示合作产品，并平均分担展位费用（场地租金、展台搭建及展位服务）。人员及差旅费用由各方自行承担。"),
    ]))
    cl.append(("10. Confidentiality", "第十条 保密", [
        ("10.1 Each Party keeps confidential all non-public information received from the other, including customer, project and pricing information, and uses it only for this cooperation. Customer information provided by Ulusoy remains Ulusoy's confidential information. This obligation continues for three (3) years after expiry or termination.",
         "10.1 双方应对从对方获得的所有非公开信息（包括客户、项目及价格信息）予以保密，并仅为本合作之目的使用。Ulusoy 提供的客户信息始终属于 Ulusoy 的保密信息。本义务在本备忘录期满或终止后继续有效三（3）年。")]))
    cl.append(("11. Compliance", "第十一条 合规", [
        ("11.1 Each Party complies with all applicable laws, including anti-bribery, export control, sanctions and competition laws, and shall not offer or pay anything of value to any official or customer employee to obtain business.",
         "11.1 双方应遵守所有适用法律，包括反贿赂、出口管制、制裁及竞争法律，且不得为获取业务向任何公职人员或客户员工提供或支付任何有价物。")]))
    cl.append(("12. Names and Intellectual Property", "第十二条 名称及知识产权", [
        ("12.1 Neither Party uses the other's name or logo, or announces this MOU publicly, without prior written consent. Each Party keeps its intellectual property.",
         "12.1 未经对方事先书面同意，任何一方不得使用对方名称或标识，亦不得公开宣布本备忘录。双方各自保留其知识产权。"),
        (f"12.2 {S} remains responsible for its Products and their delivery, quality and performance.", f"12.2 {SZ}对其合作产品及其交付、质量和性能负责。"),
    ]))
    cl.append(("13. Legal Effect", "第十三条 法律效力", [
        ("13.1 This MOU is a statement of intent. Only Clauses 2.3, 4.3, 4.4, 5, 6, 7, 10, 11, 12, 13, 14, 15 and 16 are legally binding.",
         "13.1 本备忘录为意向性文件。仅第2.3条、第4.3条、第4.4条及第五条、第六条、第七条、第十条、第十一条、第十二条、第十三条、第十四条、第十五条及第十六条具有法律约束力。")]))
    cl.append(("14. Term", "第十四条 期限", [
        ("14.1 This MOU takes effect on signing and remains in force for three (3) years, renewing automatically for one (1) year periods unless either Party gives ninety (90) days' written notice. Either Party may terminate it on ninety (90) days' written notice.",
         "14.1 本备忘录自签署之日起生效，有效期三（3）年；除非任何一方提前九十（90）日书面通知，否则自动续期，每次续期一（1）年。任何一方可提前九十（90）日书面通知终止本备忘录。"),
        ("14.2 Clauses 5 to 7 (for the period in Clause 7.2), 10 and 15 survive expiry or termination.", "14.2 第五条至第七条（在第7.2条规定的期限内）、第十条及第十五条在本备忘录期满或终止后继续有效。"),
    ]))
    cl.append(("15. Governing Law and Disputes", "第十五条 适用法律及争议解决", [
        ("15.1 This MOU is governed by the laws of Hong Kong SAR.", "15.1 本备忘录适用中华人民共和国香港特别行政区法律。"),
        ("15.2 Disputes not resolved by friendly consultation within thirty (30) days are finally settled by arbitration administered by the Hong Kong International Arbitration Centre under its rules. The seat is Hong Kong and the language is English.",
         "15.2 争议如在三十（30）日内未能友好协商解决，应提交香港国际仲裁中心按其规则进行最终仲裁。仲裁地为香港，仲裁语言为英文。"),
    ]))
    cl.append(("16. Language, Counterparts and Notices", "第十六条 语言、文本及通知", [
        ("16.1 This MOU is made in English and Chinese. In case of inconsistency, the English version prevails.", "16.1 本备忘录以英文和中文书就。如两种文本存在不一致，以英文文本为准。"),
        ("16.2 This MOU is signed in two (2) originals; scanned signatures are valid. Notices, including registration notices, may be given by email to the contact persons named under Clause 8 (until then, to the signatories) and are effective on the day they are sent.",
         "16.2 本备忘录一式两（2）份；扫描签字同样有效。通知（包括登记通知）可通过电子邮件发送至依第八条指定的联系人（在指定前发送至签署人），并于发送当日生效。"),
    ]))
    annex = [("ANNEX A — Registered Opportunities at signing", "附件A——签署时的登记项目")] + [(f"{i+1}. " + en, f"{i+1}. " + zh) for i, (en, zh) in enumerate(c["annex"])]
    annex_b = [("ANNEX B — Registration notice (minimum content)", "附件B——登记通知（最低内容）"),
               ("Customer name and group; project and location; Products of interest; expected timing; Ulusoy contact; date of notice.",
                "客户名称及所属集团；项目及所在地；意向合作产品；预计时间；Ulusoy 联系人；通知日期。")]
    return dict(file=c["file"], title=("MEMORANDUM OF UNDERSTANDING", "谅解备忘录"), subtitle=c["subtitle"], parties=parties, recitals=recitals,
                clauses=cl, annex=annex, annex_b=annex_b, sign=[c["sign"], ("ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.", "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.")], short=S)
