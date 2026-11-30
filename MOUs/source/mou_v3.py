# -*- coding: utf-8 -*-
"""Balanced binding MOU (v3) — used for TBEA and AILU after the independent legal review.
Mutual boilerplate, narrower registration scope, capped tail, clear binding/non-binding split,
termination for cause, defined terms, sanctions-safe territory. Company-specific content comes from
the company dict (see keys used below)."""

TERRITORY_V3_EN = ("the Republic of Türkiye as the primary market, together with Bulgaria, North Macedonia, Serbia, Romania, Greece and Albania; "
                   "Saudi Arabia, the United Arab Emirates, Qatar, Kuwait, Oman, Bahrain, Iraq and Jordan; and Azerbaijan, Georgia, Kazakhstan, "
                   "Uzbekistan, Turkmenistan and Kyrgyzstan; excluding any country or region subject to comprehensive United Nations, European Union, "
                   "United Kingdom or United States sanctions")
TERRITORY_V3_ZH = ("以土耳其共和国为主要市场，并包括保加利亚、北马其顿、塞尔维亚、罗马尼亚、希腊和阿尔巴尼亚；沙特阿拉伯、阿拉伯联合酋长国、卡塔尔、科威特、"
                   "阿曼、巴林、伊拉克和约旦；以及阿塞拜疆、格鲁吉亚、哈萨克斯坦、乌兹别克斯坦、土库曼斯坦和吉尔吉斯斯坦；但不包括受联合国、欧盟、英国或美国全面制裁的任何国家或地区")


def build_v3(c, ULUSOY):
    S, SZ = c["short"]
    R, LD = c["rates"]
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
        (f"C. The Parties wish to set out the framework for a long-term cooperation in which Ulusoy develops the market for {S}'s Products in the Territory, and to protect fairly the customers and opportunities that Ulusoy introduces.",
         f"C. 双方希望确立长期合作框架，由 Ulusoy 在合作区域内开发{SZ}合作产品的市场，并公平保护 Ulusoy 所引荐的客户及项目机会。"),
        ("NOW, THEREFORE, the Parties agree as follows:", "为此，双方达成如下约定："),
    ]
    cl = []
    cl.append(("1. Purpose", "第一条 目的", [
        (f"1.1 The purpose of this MOU is to record the Parties' intention to cooperate in developing the market for {S}'s Products in the Territory, and to set out the binding rules listed in Clause 13 that protect the customers and opportunities introduced by Ulusoy.",
         f"1.1 本备忘录旨在记录双方在合作区域内共同开发{SZ}合作产品市场的意向，并确立第十三条所列、保护 Ulusoy 所引荐客户及项目机会的约束性规则。")]))
    cl.append(("2. Scope and Definitions", "第二条 合作范围及定义", [
        (f"2.1 Products. \"Products\" means {c['products'][0]}.", f"2.1 合作产品。“合作产品”指{c['products'][1]}。"),
        (f"2.2 Territory. \"Territory\" means {TERRITORY_V3_EN}.", f"2.2 合作区域。“合作区域”指{TERRITORY_V3_ZH}。"),
        (f"2.3 Subsidiaries. \"Subsidiary\" means a company that a Party directly or indirectly controls through more than fifty percent (50%) of the voting rights or the right to appoint the majority of its board. {c['subs'][0]} {S} shall procure that its Subsidiaries comply with Clauses 5 to 7, and Products supplied by them are covered by this MOU.",
         f"2.3 子公司。“子公司”指一方通过持有百分之五十（50%）以上表决权或有权任命其董事会多数成员而直接或间接控制的公司。{c['subs'][1]}{SZ}应促使其子公司遵守第五条至第七条，其子公司提供的产品亦属本备忘录项下的合作产品。"),
        ("2.4 \"Ulusoy Group\" means Ulusoy and any company controlling, controlled by or under common control with Ulusoy.",
         "2.4 “Ulusoy 集团”指 Ulusoy 以及控制 Ulusoy、受 Ulusoy 控制或与 Ulusoy 受共同控制的任何公司。"),
        (f"2.5 Ulusoy's freedom to cooperate. Ulusoy is free to cooperate with other manufacturers and suppliers, including competitors, in the Territory and elsewhere, provided it keeps {S}'s confidential information confidential and complies with Clause 3.4(c).",
         f"2.5 Ulusoy 的合作自由。Ulusoy 可在合作区域内外自由与其他制造商及供应商（包括竞争对手）开展合作，但应对{SZ}的保密信息予以保密，并遵守第3.4条（c）项。"),
    ]))
    cl.append(("3. Roles of the Parties", "第三条 双方职责", [
        (f"3.1 Ulusoy will {c['ulusoy_roles'][0]}.", f"3.1 Ulusoy 将{c['ulusoy_roles'][1]}。"),
        (f"3.2 {S} will {c['party_roles'][0]}.", f"3.2 {SZ}将{c['party_roles'][1]}。"),
        ("3.3 Each Party acts as an independent contractor. Neither Party may make any commitment on behalf of the other or bind the other without its prior written consent.",
         "3.3 双方均为独立的合同当事方。未经对方事先书面同意，任何一方均无权代表对方作出任何承诺或使对方承担任何义务。"),
        (f"3.4 Ulusoy's commitments. Ulusoy shall (a) act diligently and in good faith on Registered Opportunities; (b) make no statement about the Products beyond {S}'s written materials; (c) inform {S} if it offers a competing product to the same Registered Opportunity; and (d) report to {S} on each Registered Opportunity at least once every quarter.",
         f"3.4 Ulusoy 的承诺。Ulusoy 应（a）勤勉、诚信地推进登记项目；（b）不就合作产品作出超出{SZ}书面资料范围的任何陈述；（c）如向同一登记项目提供竞争产品，应告知{SZ}；以及（d）至少每季度向{SZ}报告各登记项目的进展。"),
    ]))
    c4 = [
        (f"4.1 The Parties intend to develop the cooperation in stages: market development, first orders, and a long-term presence in the Territory. The Parties shall negotiate in good faith and aim to sign {c['definitive'][0]} within six (6) months of signing this MOU.",
         f"4.1 双方拟分阶段推进合作：市场开发、首批订单及在合作区域内的长期布局。双方应本着诚信原则进行谈判，力争在本备忘录签署后六（6）个月内签订{c['definitive'][1]}。"),
        c["priority"],
        ("4.3 Until a definitive agreement is signed, Clauses 5 to 7 govern all opportunities registered by Ulusoy. Registered Opportunities remain protected under the definitive agreement unless it expressly provides otherwise.",
         "4.3 在正式协议签署前，Ulusoy 登记的所有项目机会均适用第五条至第七条。除正式协议另有明确约定外，登记项目在正式协议项下继续受到保护。"),
    ] + [(f"4.{4+i} " + en, f"4.{4+i} " + zh) for i, (en, zh) in enumerate(c.get("special", []))]
    cl.append(("4. Staged Cooperation and Definitive Agreement", "第四条 分阶段合作及正式协议", c4))
    cl.append(("5. Registration of Opportunities", "第五条 项目登记", [
        (f"5.1 Ulusoy may register any customer, project or opportunity in the Territory (a \"Registered Opportunity\") by written notice (including email) to {S}'s contact person, stating at least the information listed in Annex B.",
         f"5.1 Ulusoy 可通过向{SZ}联系人发出书面通知（包括电子邮件）登记合作区域内的任何客户、项目或机会（“登记项目”），通知应至少载明附件B所列信息。"),
        (f"5.2 {S} shall confirm or reject the registration within ten (10) working days of receipt. If {S} has not replied, Ulusoy may send a reminder, and the registration is deemed accepted if {S} does not reply within five (5) working days of the reminder. {S} may reject a registration only if (a) it or its Subsidiary was already in active discussions with that customer on the same project before the notice, shown by written evidence dated before the notice, or (b) the customer is served for the Products by a representative {S} appointed before the date of this MOU. {S} shall give its reasons in writing.",
         f"5.2 {SZ}应在收到登记通知后十（10）个工作日内确认或拒绝登记。如{SZ}未予答复，Ulusoy 可发出催告；如{SZ}在收到催告后五（5）个工作日内仍未答复，视为接受登记。{SZ}仅可在下列情形下拒绝登记：（a）在通知之前，{SZ}或其子公司已就同一项目与该客户进行洽谈，并有日期早于通知的书面证据证明；或（b）该客户的合作产品业务由{SZ}在本备忘录签署日之前指定的代表负责。{SZ}应书面说明理由。"),
        ("5.3 " + c["reg_scope"][0], "5.3 " + c["reg_scope"][1]),
        ("5.4 A registration is protected for twenty-four (24) months from acceptance and is extended automatically for further twelve (12) month periods while discussions, offers or orders with the customer continue. A registration lapses if Ulusoy has carried out no documented activity on it for twelve (12) months.",
         "5.4 登记项目的保护期为自登记被接受之日起二十四（24）个月；在与该客户的洽谈、报价或订单持续期间，保护期自动延长，每次延长十二（12）个月。如 Ulusoy 连续十二（12）个月未就某一登记项目开展任何有记录的工作，该登记失效。"),
        ("5.5 The opportunities listed in Annex A are Registered Opportunities from the date of signing.", "5.5 附件A所列项目自本备忘录签署之日起即为登记项目。"),
        (f"5.6 Introductions before signing. Any customer or project that Ulusoy introduced to {S} in writing (including by letter, presentation, email or messaging) before signing becomes a Registered Opportunity when Ulusoy confirms it by notice within thirty (30) days of signing, subject to Clause 5.2. For the purposes of Clause 5.2(a), the registration is treated as made on the date of the original introduction.",
         f"5.6 签署前的引荐。Ulusoy 在本备忘录签署前以书面形式（包括函件、演示文件、电子邮件或即时通讯）向{SZ}引荐的任何客户或项目，经 Ulusoy 在签署后三十（30）日内发出通知确认后即成为登记项目，但须适用第5.2条。就第5.2条（a）项而言，该登记视为于最初引荐之日作出。"),
        (f"5.7 Indirect purchases. Purchases of Products for a Registered Opportunity by an EPC contractor, developer, trader, investor or affiliate of the customer are treated as purchases by the Registered Opportunity where {S} knows, or should reasonably know, that the Products are for the Registered Opportunity.",
         f"5.7 间接采购。如{SZ}知道或理应知道合作产品系用于登记项目，则 EPC 总包商、开发商、贸易商、投资方或客户关联公司为登记项目采购合作产品，视为登记项目的采购。"),
    ]))
    cl.append(("6. Non-Circumvention", "第六条 不规避", [
        (f"6.1 {S} shall not, directly or through its Subsidiaries or anyone acting on its instructions, solicit, quote, negotiate or contract with a Registered Opportunity within the scope of its registration, except through Ulusoy or with Ulusoy's written consent.",
         f"6.1 除通过 Ulusoy 进行或经 Ulusoy 书面同意外，{SZ}不得直接或通过其子公司或任何按其指示行事的人，在登记范围内向登记项目进行招揽、报价、谈判或签约。"),
        (f"6.2 {S} may respond to a public tender, or to an enquiry it did not solicit from a Registered Opportunity, provided it notifies Ulusoy within five (5) working days and involves Ulusoy in handling it. Clause 7 applies to any resulting contract.",
         f"6.2 {SZ}可响应公开招标或登记项目主动提出的询价，但应在五（5）个工作日内通知 Ulusoy 并邀请 Ulusoy 参与处理。由此签订的任何合同均适用第七条。"),
        (f"6.3 {S} shall not use information received from Ulusoy to approach any customer independently.", f"6.3 {SZ}不得利用从 Ulusoy 获得的信息独立接触任何客户。"),
        (f"6.4 {S} shall not split, re-route or restructure any contract, or shift price between products and services, to reduce Ulusoy's service fee.",
         f"6.4 {SZ}不得为减少 Ulusoy 的服务费而拆分、转移或重组任何合同，或在产品与服务之间转移价格。"),
    ]))
    c7 = [
        (f"7.1 Ulusoy is entitled to a service fee on every contract, order, follow-on order, expansion, spare-parts sale and service agreement between {S} (or its Subsidiaries) and a Registered Opportunity within the scope of its registration, whether or not Ulusoy signs it.",
         f"7.1 对于{SZ}（或其子公司）与登记项目在登记范围内签订的每一份合同、订单、追加订单、扩建项目、备件销售及服务协议，无论 Ulusoy 是否签署，Ulusoy 均有权收取服务费。"),
        (f"7.2 The remuneration model (service fee, resale margin or Ulusoy acting as contracting party) may be agreed for each project. Unless otherwise agreed in writing, the service fee is {R}% of the contract value. \"Contract value\" means the price payable by the customer for the Products and related services, including variations, spare parts and services, excluding VAT and other sales taxes, customs duties, and freight, insurance and third-party items invoiced at cost.",
         f"7.2 报酬模式（服务费、购销差价或由 Ulusoy 作为签约方）可逐个项目约定。除非另有书面约定，服务费为合同金额的{R}%。“合同金额”指客户就合作产品及相关服务应付的价款，包括变更、备件及服务，但不含增值税及其他销售税、关税，以及按成本开票的运费、保险费和第三方项目。"),
        (f"7.3 The service fee is paid in USD, in proportion to each payment {S} receives from the customer, within fifteen (15) days of receipt, without set-off or deduction except tax withholding required by law under Clause 7.8.",
         f"7.3 服务费以美元支付，按{SZ}每次收到客户付款的比例，在收款后十五（15）日内支付，除依第7.8条依法代扣的税款外，不得抵销或扣减。"),
        (f"7.4 {S} shall inform Ulusoy of every offer, contract and payment involving a Registered Opportunity and, on request, provide copies of the relevant invoices.",
         f"7.4 {SZ}应将涉及登记项目的每份报价、合同及付款告知 Ulusoy，并应要求提供相关发票副本。"),
        (f"7.5 Tail period. Ulusoy's entitlement continues for contracts signed with a Registered Opportunity until the later of the end of its protection period and twenty-four (24) months after expiry or termination of this MOU, and in any event no later than thirty-six (36) months after expiry or termination. This Clause 7.5 does not apply if {S} terminates this MOU for Ulusoy's breach of Clause 11.",
         f"7.5 后续保护期。对于与登记项目签订的合同，Ulusoy 的报酬权利持续至该登记项目保护期届满之日与本备忘录期满或终止后二十四（24）个月两者中较晚者，但无论如何不迟于本备忘录期满或终止后三十六（36）个月。如{SZ}因 Ulusoy 违反第十一条而终止本备忘录，本第7.5条不适用。"),
        (f"7.6 If {S} breaches Clause 6, it shall pay Ulusoy, as liquidated damages, an amount equal to the service fee Ulusoy would have earned under this Clause 7 on the contracts concerned. The Parties agree that this amount is proportionate to Ulusoy's legitimate interest in protecting its customer relationships and market-development investment.",
         f"7.6 如{SZ}违反第六条，应向 Ulusoy 支付违约金，金额等于 Ulusoy 依本第七条就相关合同本应获得的服务费。双方确认该金额与 Ulusoy 保护其客户关系及市场开发投入的正当利益相称。"),
        (f"7.7 If a customer payment is reduced, waived or not collected because of an act or omission of {S}, or a contract is cancelled for reasons attributable to {S}, Ulusoy's service fee is calculated on the full contract value.",
         f"7.7 如因{SZ}的作为或不作为导致客户付款被减少、豁免或未能收取，或因可归责于{SZ}的原因导致合同被取消，Ulusoy 的服务费按全部合同金额计算。"),
        (f"7.8 Each Party bears its own taxes. If {S} is required by law to withhold tax from a payment to Ulusoy, it shall provide the official tax receipts so that Ulusoy can claim a credit, including under the double taxation agreement between China and Türkiye.",
         f"7.8 双方各自承担其税款。如法律要求{SZ}从向 Ulusoy 支付的款项中代扣税款，{SZ}应提供正式完税凭证，以便 Ulusoy 申请抵免，包括依据中国与土耳其之间的避免双重征税协定申请抵免。"),
        ("7.9 Ulusoy invoices its service fee. Late payments bear interest at one percent (1%) per month.",
         "7.9 Ulusoy 就其服务费开具发票。逾期付款按每月百分之一（1%）计收利息。"),
        (f"7.10 Once a year, Ulusoy may have an independent auditor check {S}'s records relating to Registered Opportunities, on reasonable notice and during business hours. If an underpayment of more than five percent (5%) is found, {S} pays the cost of the audit.",
         f"7.10 Ulusoy 每年可在合理通知后于工作时间内委托独立审计师核查{SZ}与登记项目相关的记录。如发现少付超过百分之五（5%），审计费用由{SZ}承担。"),
    ] + [(f"7.{11+i} " + en, f"7.{11+i} " + zh) for i, (en, zh) in enumerate(c.get("extra7", []))]
    cl.append(("7. Service Fee of Ulusoy", "第七条 Ulusoy 的服务费", c7))
    cl.append(("8. First Joint Actions", "第八条 首批合作行动", [(f"8.{i+1} " + en, f"8.{i+1} " + zh) for i, (en, zh) in enumerate(c["actions"])]))
    c9 = [("9.1 Each Party bears its own costs, except as stated in this MOU. Samples, technical documentation and the travel of its own staff are at the cost of the Party providing them.",
           "9.1 除本备忘录另有约定外，双方各自承担己方费用。样品、技术资料及己方人员的差旅费用由提供方承担。")]
    if c.get("exhibitions"):
        c9 += [("9.2 Exhibitions. For trade fairs in the Territory at which the Parties jointly exhibit the Products within six (6) months of signing this MOU, the cost of the booth (space rental, stand construction and booth services) is shared equally. Personnel, travel and accommodation costs remain with each Party.",
                "9.2 展会。对于双方在本备忘录签署后六（6）个月内在合作区域内共同参展展示合作产品的展会，展位费用（场地租金、展台搭建及展位服务）由双方平均分担。人员、差旅及住宿费用由各方自行承担。"),
               (f"9.3 The Parties intend that the definitive agreement will provide for Ulusoy to exhibit the Products at least once a year at a relevant trade fair in the Territory, with the sharing of costs agreed in it. This Clause 9.3 is a statement of intent.",
                f"9.3 双方拟在正式协议中约定，Ulusoy 每年至少一次在合作区域内的相关展会上展示合作产品，费用分担方式在正式协议中约定。本第9.3条为意向性条款。")]
    cl.append(("9. Costs and Exhibitions" if c.get("exhibitions") else "9. Costs", "第九条 费用及展会" if c.get("exhibitions") else "第九条 费用", c9))
    cl.append(("10. Confidentiality", "第十条 保密", [
        ("10.1 Each Party keeps confidential all non-public information received from the other, including customer, project and pricing information, and uses it only for this MOU. Customer information provided by Ulusoy remains Ulusoy's confidential information. This obligation survives for five (5) years after expiry or termination.",
         "10.1 双方应对从对方获得的所有非公开信息（包括客户、项目及价格信息）予以保密，并仅为本备忘录之目的使用。Ulusoy 提供的客户信息始终属于 Ulusoy 的保密信息。本义务在本备忘录期满或终止后继续有效五（5）年。")]))
    cl.append(("11. Compliance", "第十一条 合规", [
        ("11.1 Each Party complies with all applicable laws, including anti-bribery, export control, sanctions and competition laws, and shall not offer or pay anything of value to any official or customer employee to obtain business.",
         "11.1 双方应遵守所有适用法律，包括反贿赂、出口管制、制裁及竞争法律，且不得为获取业务向任何公职人员或客户员工提供或支付任何有价物。"),
        ("11.2 Ulusoy's service fee is consideration for genuine market-development, sales-support and coordination services and is paid only to Ulusoy's bank account against Ulusoy's invoice. No part of it shall be used for any improper payment.",
         "11.2 Ulusoy 的服务费系其提供真实的市场开发、销售支持及协调服务的对价，凭 Ulusoy 开具的发票仅支付至 Ulusoy 的银行账户，其任何部分均不得用于不正当付款。")]))
    cl.append(("12. Names, Staff, Liability and Assignment", "第十二条 名称、人员、责任及转让", [
        ("12.1 Neither Party uses the other's name or logo, or announces this MOU publicly, without prior written consent. Each Party keeps its intellectual property.",
         "12.1 未经对方事先书面同意，任何一方不得使用对方名称或标识，亦不得公开宣布本备忘录。双方各自保留其知识产权。"),
        ("12.2 During the term and for twelve (12) months after, neither Party shall actively solicit for employment any employee of the other Party involved in this cooperation without the other Party's written consent.",
         "12.2 在本备忘录有效期内及其后十二（12）个月内，未经对方书面同意，任何一方不得主动招聘或劝诱对方参与本合作的任何员工。"),
        (f"12.3 Liability. Each Party is responsible for its own obligations. {S} is responsible for its Products and their design, delivery, quality and performance, and Ulusoy is responsible for the services it performs{c['ulusoy_services'][0]}; each indemnifies the other against third-party claims to the extent caused by its Products or services. Neither Party is liable to the other for indirect or consequential loss; this does not limit the service fee payable under Clause 7.",
         f"12.3 责任。双方各自对其义务负责。{SZ}对其合作产品及其设计、交付、质量和性能负责，Ulusoy 对其提供的服务{c['ulusoy_services'][1]}负责；就因其产品或服务引起的第三方索赔，各方应在相应范围内使另一方免受损失。任何一方均不对另一方的间接或后果性损失承担责任；但这不限制依第七条应付的服务费。"),
        ("12.4 Assignment. Either Party may transfer this MOU to a company of its group by notice. Any other transfer requires the other Party's written consent.",
         "12.4 转让。任何一方可通过通知将本备忘录转让给其集团内公司。其他任何转让须经对方书面同意。"),
    ]))
    cl.append(("13. Legal Effect", "第十三条 法律效力", [
        ("13.1 Clauses 1, 3.1, 3.2, 4.1, 8 and 9.3 (if any) are statements of intent and are not legally binding. All other provisions of this MOU are legally binding. Each Party confirms that its signatory is authorised to sign this MOU, including its binding provisions.",
         "13.1 第一条、第3.1条、第3.2条、第4.1条、第八条及第9.3条（如有）为意向性条款，不具有法律约束力。本备忘录的其他所有条款均具有法律约束力。各方确认其签署人已获授权签署本备忘录（包括其中具有约束力的条款）。")]))
    cl.append(("14. Term and Termination", "第十四条 期限及终止", [
        ("14.1 This MOU takes effect on signing and remains in force for three (3) years. It renews automatically for further one (1) year periods unless either Party gives written notice of non-renewal at least ninety (90) days before expiry.",
         "14.1 本备忘录自签署之日起生效，有效期三（3）年。除非任何一方于期满前至少九十（90）日书面通知对方不再续期，否则本备忘录自动续期，每次一（1）年。"),
        ("14.2 Either Party may terminate this MOU on ninety (90) days' written notice.", "14.2 任何一方可提前九十（90）日书面通知终止本备忘录。"),
        ("14.3 Either Party may terminate this MOU immediately by written notice if the other Party breaches Clause 11, commits a material breach not remedied within thirty (30) days of notice, or becomes insolvent.",
         "14.3 如另一方违反第十一条、发生重大违约且在收到通知后三十（30）日内未予纠正，或陷入破产，任何一方可书面通知立即终止本备忘录。"),
        ("14.4 Clauses 5, 6 and 7 survive for the period in Clause 7.5, and Clause 7 thereafter for service fees already accrued; Clause 10 survives for five (5) years; Clauses 11, 12, 15 and 16 survive expiry or termination.",
         "14.4 第五条、第六条及第七条在第7.5条规定的期限内继续有效，其后第七条就已产生的服务费继续有效；第十条继续有效五（5）年；第十一条、第十二条、第十五条及第十六条在本备忘录期满或终止后继续有效。"),
    ]))
    cl.append(("15. Governing Law and Disputes", "第十五条 适用法律及争议解决", [
        ("15.1 This MOU, including this Clause 15, is governed by the laws of Hong Kong SAR.", "15.1 本备忘录（包括本第十五条）适用中华人民共和国香港特别行政区法律。"),
        ("15.2 Any dispute not resolved by friendly consultation within thirty (30) days after notice of the dispute is finally settled by arbitration administered by the Hong Kong International Arbitration Centre under the HKIAC Administered Arbitration Rules in force when the Notice of Arbitration is submitted. The seat is Hong Kong, the tribunal has one (1) arbitrator and the language is English.",
         "15.2 争议如在争议通知发出后三十（30）日内未能友好协商解决，应提交香港国际仲裁中心，按照提交仲裁通知时有效的《香港国际仲裁中心机构仲裁规则》进行仲裁。仲裁地为香港，仲裁庭由一（1）名仲裁员组成，仲裁语言为英文。仲裁裁决是终局的，对双方均有约束力。"),
    ]))
    cl.append(("16. Language, Notices and General", "第十六条 语言、通知及一般条款", [
        ("16.1 This MOU is made in English and Chinese. In case of inconsistency, the English version prevails.", "16.1 本备忘录以英文和中文书就。如两种文本存在不一致，以英文文本为准。"),
        ("16.2 This MOU is signed in two (2) originals; scanned signature pages are valid. Notices, including registration notices, may be given by email to the contact persons named under Clause 8 (until then, to the signatories) and take effect on the next working day after sending, unless the sender receives a non-delivery message.",
         "16.2 本备忘录一式两（2）份；签字页扫描件与原件具有同等效力。通知（包括登记通知）可通过电子邮件发送至依第八条指定的联系人（在指定前发送至签署人），并于发送后的下一个工作日生效，但发送方收到退信通知的除外。"),
        ("16.3 This MOU is the entire agreement of the Parties on its subject and may be amended only in writing signed by both Parties. No third party has any right to enforce it.",
         "16.3 本备忘录构成双方就其标的达成的完整协议，仅可经双方签署书面文件予以修改。任何第三方均无权强制执行本备忘录。"),
    ]))
    annex = [("ANNEX A — Registered Opportunities at signing", "附件A——签署时的登记项目")] + [(f"{i+1}. " + en if len(c["annex"]) > 1 else en, f"{i+1}. " + zh if len(c["annex"]) > 1 else zh) for i, (en, zh) in enumerate(c["annex"])]
    annex_b = [("ANNEX B — Registration notice (minimum content)", "附件B——登记通知（最低内容）"),
               ("Customer name and group; project or plant and location; Products of interest; expected timing; Ulusoy contact; date of notice.",
                "客户名称及所属集团；项目或工厂及所在地；意向合作产品；预计时间；Ulusoy 联系人；通知日期。")]
    sub = (c["subtitle"][0] + "\n(This MOU contains legally binding provisions — see Clause 13.)", c["subtitle"][1] + "\n（本备忘录含有具有法律约束力的条款，见第十三条。）")
    return dict(file=c["file"], title=("MEMORANDUM OF UNDERSTANDING", "谅解备忘录"), subtitle=sub, parties=parties, recitals=recitals,
                clauses=cl, annex=annex, annex_b=annex_b, sign=[c["sign"], ("ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.", "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.")], short=S)
