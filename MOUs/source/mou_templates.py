# -*- coding: utf-8 -*-
"""Ulusoy MOU templates (EN | ZH), customised per counterparty. Ulusoy-favourable drafting."""

ULUSOY = {
    "en": "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş., a joint-stock company organised under the laws of the Republic of Türkiye, with its registered address at Levent Mah. Şefik Sk. No:1, Levent, Beşiktaş, İstanbul, Türkiye, a member of the Ulusoy Group (\"Ulusoy\")",
    "zh": "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.，一家依据土耳其共和国法律设立的股份有限公司，注册地址为土耳其伊斯坦布尔贝西克塔什区勒文特 Şefik 街1号，系 Ulusoy 集团成员企业（以下简称“Ulusoy”）",
}

TERRITORY_EN = ("the Republic of Türkiye as the primary market, together with the Balkans (including Bulgaria, North Macedonia, Serbia, Romania, Greece and Albania), "
                "the Middle East and Gulf, and Central Asia and the Caucasus")
TERRITORY_ZH = "以土耳其共和国为主要市场，并包括巴尔干地区（含保加利亚、北马其顿、塞尔维亚、罗马尼亚、希腊和阿尔巴尼亚）、中东及海湾地区，以及中亚和高加索地区"

COMPANIES = {
"CRRC": dict(
    file="Ulusoy - CRRC - MOU (EN + ZH)",
    short=("CRRC", "中车"),
    light=True,
    party=("CRRC WIND POWER [full legal name to be confirmed], a company organised under the laws of the People's Republic of China, with its registered address at [address] (\"CRRC\")",
           "中车风电[完整法定名称待确认]，一家依据中华人民共和国法律设立的公司，注册地址为[地址]（以下简称“中车”）"),
    sign=("CRRC WIND POWER [full legal name]", "中车风电[完整法定名称]"),
    place=("[Zhuzhou, China]", "[中国株洲]"),
    subtitle=("on Cooperation in Renewable Energy Market Development\nin Türkiye and the Region", "关于在土耳其及周边地区开展可再生能源市场开发合作"),
    recital=("CRRC designs and manufactures wind turbines and key turbine components and, together with its affiliates, supplies solar inverters, battery energy storage systems, power conversion systems, prefabricated substations, hydrogen power supplies and related services.",
             "中车从事风力发电机组及关键部件的设计与制造，并与其关联公司共同提供光伏逆变器、电池储能系统、储能变流器、预制舱式变电站、制氢电源及相关服务。"),
    products=("(a) wind turbines, key components, installation supervision, operation and maintenance services and spare parts; (b) solar inverters and PV medium-voltage stations; (c) battery energy storage systems, power conversion systems and energy management systems; (d) prefabricated substations; (e) hydrogen power supplies; and (f) any other CRRC products later offered in the Territory",
              "（a）风力发电机组、关键部件、安装指导、运维服务及备品备件；（b）光伏逆变器及光伏中压箱变；（c）电池储能系统、储能变流器及能量管理系统；（d）预制舱式变电站；（e）制氢电源；以及（f）此后在合作区域内提供的任何其他中车产品"),
    party_roles=("provide product platforms, technical documentation and engineering support; prepare indicative technical and commercial offers for Registered Opportunities within ten (10) working days of request, and firm offers within the deadline of the relevant tender; provide type certificates, grid-code compliance documents, power curves, references and bankability documents; support access to Chinese export credit and project financing where available; host customer visits to factories and operating wind farms; and designate a contact team for the Territory",
                 "提供产品平台、技术资料及工程支持；在收到请求后十（10）个工作日内为登记项目编制技术及商务指导性报价，并在相关招标截止日期前提供正式报价；提供型式认证证书、并网合规文件、功率曲线、业绩证明及项目融资所需文件；在可行时协助获取中国出口信贷及项目融资；接待客户参观工厂及运行中的风电场；并为合作区域指定对接团队"),
    ulusoy_roles=("identify and develop projects and customer accounts; map decision-makers and procurement timing; introduce and coordinate EPC contractors, local partners and logistics providers; coordinate CRRC's teams with customers; support tenders and negotiations; and provide market and competitor information",
                  "识别并开发项目及客户；梳理客户决策人及采购时间安排；引荐并协调 EPC 总包商、本地合作伙伴及物流服务商；协调中车团队与客户的对接；支持投标及商务谈判；并提供市场及竞争对手信息"),
    actions=[("Within two (2) weeks of signing, each Party names its contact persons.", "本备忘录签署后两（2）周内，双方各自指定联系人。"),
             ("Within thirty (30) days of signing, Ulusoy shares its priority markets and first target opportunities, and CRRC indicates the turbine platforms and products suited to them.", "本备忘录签署后三十（30）日内，Ulusoy 提出其重点市场及首批目标项目，中车说明与之相适应的风机平台及产品。"),
             ("The Parties hold a working session within sixty (60) days of signing to agree a joint plan for the Territory.", "双方在本备忘录签署后六十（60）日内召开工作会议，商定合作区域的联合计划。")],
    special=[("Separate project agreements. Where the Parties sign a separate agreement for a specific project, that agreement prevails for that project and no remuneration is payable twice for the same contract. Nothing in this MOU reduces Ulusoy's rights under any such agreement.",
              "单项项目协议。如双方就某一具体项目另行签订协议，该协议对该项目优先适用，同一合同不重复支付报酬。本备忘录不减损 Ulusoy 在任何该等协议项下的权利。"),
             ("Long-term service agreements. For operation and maintenance, long-term service and availability agreements with a Registered Opportunity, Ulusoy's remuneration is paid on every service payment for the full duration of that agreement, including any extension, even after this MOU expires or terminates.",
              "长期服务协议。对于与登记项目签订的运维、长期服务及可利用率保证协议，Ulusoy 的报酬按该协议全部期限（包括任何延期）内的每笔服务付款支付，即使本备忘录已期满或终止。")],
    extra7=[("Currency. Where a customer contract is priced in a currency other than USD, the commission is calculated in that currency and converted into USD at the exchange rate on the date of the customer payment or, at Ulusoy's choice, paid in the contract currency.",
             "币种。如客户合同以美元以外的币种计价，佣金按该币种计算，并按客户付款当日的汇率折算为美元支付；或经 Ulusoy 选择，以合同币种支付。")],
    definitive=("a representation agreement for the Territory", "合作区域代理协议"),
    rates=("[●]", "[●]"),
    annex=[("No opportunities listed at signing. Customers and projects introduced before signing are registered under Clause 5.5; further opportunities are added by registration notice.", "签署时未列明项目。签署前已引荐的客户及项目依第5.5条登记；其他项目通过登记通知补充。")],
),
"TBEA": dict(
    file="Ulusoy - TBEA - MOU (EN + ZH)",
    short=("TBEA", "特变电工"),
    party=("TBEA CO., LTD. (特变电工股份有限公司), a company organised under the laws of the People's Republic of China, with its registered address at [address] (\"TBEA\")",
           "特变电工股份有限公司（TBEA CO., LTD.），一家依据中华人民共和国法律设立的公司，注册地址为[地址]（以下简称“特变电工”）"),
    sign=("TBEA CO., LTD.", "特变电工股份有限公司"),
    place=("[Hengyang, China]", "[中国衡阳]"),
    subtitle=("on Cooperation in Energy and Grid Market Development\nin Türkiye and the Region", "关于在土耳其及周边地区开展能源与电网市场开发合作"),
    recital=("TBEA manufactures power and distribution transformers, switchgear and gas-insulated switchgear, cables and conductors, solar inverters and battery storage systems, and delivers substation and power-plant projects including on an EPC basis.",
             "特变电工从事电力变压器及配电变压器、开关设备及气体绝缘开关设备、电线电缆、光伏逆变器及储能系统的制造，并以包括 EPC 在内的方式承接变电站及电站项目。"),
    products=("(a) power, distribution and dry-type transformers and reactors; (b) switchgear, gas-insulated switchgear and protection systems; (c) cables and conductors; (d) prefabricated and mobile substations; (e) solar inverters, battery energy storage systems and power conversion systems; (f) substation, transmission and power-plant projects including EPC; and (g) any other TBEA products later offered in the Territory",
              "（a）电力变压器、配电变压器、干式变压器及电抗器；（b）开关设备、气体绝缘开关设备及保护系统；（c）电线电缆；（d）预制舱式及移动式变电站；（e）光伏逆变器、电池储能系统及储能变流器；（f）包括 EPC 在内的变电站、输电及电站项目；以及（g）此后在合作区域内提供的任何其他特变电工产品"),
    party_roles=("provide product and project documentation, references and engineering support; prepare indicative technical and commercial offers for Registered Opportunities within ten (10) working days of request, and firm offers within the deadline of the relevant tender; support qualification with utilities and developers; host customer factory visits and audits in China at its own cost (international travel is agreed per project); and designate a contact team for the Territory",
                 "提供产品及项目资料、业绩证明及工程支持；在收到请求后十（10）个工作日内为登记项目编制技术及商务指导性报价，并在相关招标截止日期前提供正式报价；支持在电力公司及开发商处的资格认证；自费接待客户赴华参观工厂及审核（国际差旅费用逐个项目约定）；并为合作区域指定对接团队"),
    ulusoy_roles=("identify and develop projects and customer accounts with developers, EPC contractors, utilities and industrial groups; map decision-makers and procurement timing; coordinate TBEA's teams with customers; support tenders and negotiations; and provide market, tender and competitor information",
                  "识别并开发开发商、EPC 总包商、电力公司及工业集团的项目及客户；梳理客户决策人及采购时间安排；协调特变电工团队与客户的对接；支持投标及商务谈判；并提供市场、招标及竞争对手信息"),
    actions=[("Within two (2) weeks of signing, each Party names its contact persons.", "本备忘录签署后两（2）周内，双方各自指定联系人。"),
             ("Within thirty (30) days of signing, Ulusoy shares its priority markets and first target opportunities, and TBEA indicates its supply scope and interest.", "本备忘录签署后三十（30）日内，Ulusoy 提出其重点市场及首批目标项目，特变电工说明其供货范围及意向。"),
             ("The Parties hold a working session within sixty (60) days of signing to agree a joint plan for the Territory.", "双方在本备忘录签署后六十（60）日内召开工作会议，商定合作区域的联合计划。")],
    special=[("Projects already presented. Projects that Ulusoy presented to TBEA before signing, including by letter or presentation, become Registered Opportunities when Ulusoy confirms them by notice under Clause 5.6, with protection counted from the date they were first presented.",
              "已介绍项目。Ulusoy 在本备忘录签署前已通过函件或演示文件向特变电工介绍的项目，经 Ulusoy 依第5.6条发出通知确认后即成为登记项目，保护期自首次介绍之日起计算。"),
             ("TBEA subsidiaries. This MOU covers the Products of TBEA's subsidiaries, including TBEA Hengyang Transformer Co., Ltd., TBEA Shenyang Transformer Group Co., Ltd., TBEA Xinjiang Sunoasis Co., Ltd. and TBEA's cable companies [list to be confirmed]. TBEA shall procure that they comply with this MOU.",
              "特变电工子公司。本备忘录涵盖特变电工子公司的产品，包括特变电工衡阳变压器有限公司、特变电工沈阳变压器集团有限公司、特变电工新疆新能源股份有限公司及特变电工电缆企业[名单待确认]。特变电工应促使上述子公司遵守本备忘录。")],
    extra7=[("EPC contracts. Where TBEA acts as EPC or turnkey contractor, the commission under Clause 7.2 applies to the price of the Products and services supplied by TBEA and its affiliates; the remuneration on the remaining scope (civil works and third-party equipment) is agreed for each project.",
             "EPC 合同。如特变电工作为 EPC 或交钥匙总包方，第7.2条项下的佣金适用于特变电工及其关联公司所供产品及服务的价款；其余范围（土建工程及第三方设备）的报酬逐个项目约定。"),
            ("Retention. Commission on any part of the price retained by the customer as retention or performance security is paid together with the last payment before that retention, and does not wait for its release.",
             "质保金。客户作为质保金或履约担保而扣留的价款部分，其对应佣金随该扣留前的最后一笔付款一并支付，无需等待该款项释放。")],
    heads={"9": ("9. Costs", "第九条 费用")},
    over={"9.2": None, "9.3": None,
          "4.2": ("4.2 Right of first negotiation. During the term of this MOU, before appointing any other agent, representative or distributor for the Products in Türkiye, TBEA shall first discuss the appointment with Ulusoy in good faith for thirty (30) days.",
                  "4.2 优先协商权。在本备忘录有效期内，特变电工在为合作产品于土耳其指定任何其他代理商、代表或经销商之前，应首先与 Ulusoy 本着诚信原则进行为期三十（30）日的协商。"),
          "6.4": ("6.4 TBEA shall not split, re-route or restructure any contract, or shift price between products and services, to reduce Ulusoy's remuneration.",
                  "6.4 特变电工不得为减少 Ulusoy 的报酬而拆分、转移或重组任何合同，或在产品与服务之间转移价格。"),
          "7.6": ("7.6 If TBEA breaches Clause 6, it shall pay Ulusoy the full remuneration that Ulusoy would have earned on the contracts concerned, without prejudice to other remedies.",
                  "7.6 如特变电工违反第六条，应向 Ulusoy 支付其就相关合同本应获得的全部报酬，且不影响其他救济。"),
          "7.8": ("7.8 Each Party bears its own taxes. If TBEA is required by law to withhold tax from a payment to Ulusoy, it shall provide the official tax receipts so that Ulusoy can claim a credit, including under the double taxation agreement between China and Türkiye.",
                  "7.8 双方各自承担其税款。如法律要求特变电工从向 Ulusoy 支付的款项中代扣税款，特变电工应提供正式完税凭证，以便 Ulusoy 申请抵免，包括依据中国与土耳其之间的避免双重征税协定申请抵免。"),
          "12.2": ("12.2 During the term and for twelve (12) months after, neither Party shall actively solicit for employment any employee of the other Party involved in this cooperation without the other Party's written consent.",
                   "12.2 在本备忘录有效期内及其后十二（12）个月内，未经对方书面同意，任何一方不得主动招揽对方参与本合作的任何员工。"),
          "12.3": ("12.3 Liability. TBEA is responsible for its Products, their delivery, quality and performance, and indemnifies Ulusoy against third-party claims relating to them. Neither Party is liable to the other for indirect or consequential loss.",
                   "12.3 责任。特变电工对其合作产品及其交付、质量和性能负责，并就与之相关的第三方索赔使 Ulusoy 免受损失。任何一方均不对另一方的间接或后果性损失承担责任。"),
          "12.4": ("12.4 Assignment. Either Party may transfer this MOU to a company of its group by notice. Any other transfer requires the other Party's written consent.",
                   "12.4 转让。任何一方可通过通知将本备忘录转让给其集团内公司。其他任何转让须经对方书面同意。")},
    definitive=("a representation agreement for the Territory", "合作区域代理协议"),
    rates=("[●]", "[●]"),
    annex=[("No opportunities listed at signing. Projects already presented and customers introduced before signing are registered under Clauses 4.4 and 5.6; further opportunities are added by registration notice.",
            "签署时未列明项目。已介绍的项目及签署前已引荐的客户依第4.4条及第5.6条登记；其他项目通过登记通知补充。")],
),
"AIMS": dict(
    file="Ulusoy - AIMS - MOU (EN + ZH)",
    short=("AIMS", "科大智联"),
    party=("AIMS TECHNOLOGY CO., LTD. (科大智能物联技术股份有限公司), a company organised under the laws of the People's Republic of China, with its registered address at 6F-7F, Building A1, Zhong'an Chuanggu, No. 900 Wangjiang West Road, Shushan District, Hefei, Anhui Province, China (\"AIMS\")",
           "科大智能物联技术股份有限公司（AIMS TECHNOLOGY CO., LTD.），一家依据中华人民共和国法律设立的公司，注册地址为中国安徽省合肥市蜀山区望江西路900号中安创谷A1栋6-7层（以下简称“AIMS”）"),
    sign=("AIMS TECHNOLOGY CO., LTD.", "科大智能物联技术股份有限公司"),
    place=("[Shanghai, China]", "[中国上海]"),
    subtitle=("on Cooperation in Smart Factory and Intralogistics Solutions\nin Türkiye and the Region", "关于在土耳其及周边地区开展智能工厂及智能物流解决方案合作"),
    recital=("AIMS designs and delivers intelligent manufacturing solutions, including automated storage and retrieval systems, RGVs, AGVs, robotic workstations, warehouse, logistics and manufacturing execution software, and AI-based process and energy optimisation, with particular experience in transformer and power-equipment plants.",
             "AIMS 从事智能制造解决方案的设计与交付，包括自动化立体仓库、RGV、AGV、机器人工作站、仓储、物流及制造执行软件，以及基于人工智能的工艺与能耗优化，尤其在变压器及电力设备工厂领域具有丰富经验。"),
    products=("(a) automated storage and retrieval systems, RGVs, AGVs, conveyors and loading and unloading systems; (b) robotic and automated workstations and vision inspection; (c) AIMS-MOS, WMS, WCS, LES, uRMS, MES, APS and related software; (d) process and energy optimisation systems for furnaces and process lines; (e) solution engineering, implementation and after-sales services; and (f) any other AIMS products and services later offered in the Territory",
              "（a）自动化立体仓库、RGV、AGV、输送及装卸系统；（b）机器人及自动化工作站与视觉检测；（c）AIMS-MOS、WMS、WCS、LES、uRMS、MES、APS 及相关软件；（d）用于加热炉及工艺产线的工艺与能耗优化系统；（e）解决方案设计、项目实施及售后服务；以及（f）此后在合作区域内提供的任何其他 AIMS 产品及服务"),
    party_roles=("analyse customer needs and prepare concepts, layouts, calculations and proposals for Registered Opportunities; provide equipment, software and engineering; lead implementation and commissioning; provide remote support; and designate a solution and project contact for the Territory",
                 "分析客户需求，并为登记项目编制方案、布局、计算及建议书；提供设备、软件及工程服务；主导项目实施及调试；提供远程支持；并为合作区域指定解决方案及项目对接人"),
    ulusoy_roles=("identify and develop projects and customer accounts; organise customer meetings and site surveys; coordinate local installation, subcontractors and logistics; provide first-line local service, spare-parts support and training; offer heavy-load AGVs where suitable; and provide market and competitor information",
                  "识别并开发项目及客户；组织客户会议及现场调研；协调本地安装、分包商及物流；提供本地一线服务、备件支持及培训；在适用时提供重载 AGV；并提供市场及竞争对手信息"),
    actions=[("Within two (2) weeks of signing, each Party names its contact persons.", "本备忘录签署后两（2）周内，双方各自指定联系人。"),
             ("The Parties select the first Registered Opportunity and agree dates for a joint site survey in Türkiye.", "双方选定首个登记项目，并商定在土耳其开展联合现场调研的日期。"),
             ("AIMS provides English marketing materials, case studies and videos for use with customers in the Territory.", "AIMS 提供英文宣传资料、案例及视频，供在合作区域内向客户介绍使用。")],
    special=[("Local implementation and service partner. For Registered Opportunities, AIMS shall first offer Ulusoy the role of local implementation partner (installation coordination, local subcontracting and site support) and first-line after-sales service partner, on terms to be agreed in good faith. In any case Ulusoy receives not less than [●]% of the after-sales service revenue from Registered Opportunities, as part of its remuneration under Clause 7.",
              "本地实施及服务合作伙伴。对于登记项目，AIMS 应优先向 Ulusoy 提供本地实施合作伙伴（安装协调、本地分包及现场支持）及一线售后服务合作伙伴的角色，具体条款由双方本着诚信原则商定。在任何情况下，Ulusoy 获得登记项目售后服务收入不低于[●]%的分成，作为第七条项下报酬的一部分。")],
    definitive=("a representation and local implementation partner agreement for the Territory", "合作区域代理及本地实施合作伙伴协议"),
    rates=("[●]", "[●]"),
    annex=[("No opportunities listed at signing. Customers introduced before signing are registered under Clause 5.6; further opportunities are added by registration notice.", "签署时未列明项目。签署前已引荐的客户依第5.6条登记；其他项目通过登记通知补充。")],
),
"AILU": dict(
    file="Ulusoy - AILU - MOU (EN + ZH)",
    short=("AILU", "艾录"),
    party=("SHANGHAI AILU PACKAGE CO., LTD. (上海艾录包装股份有限公司), a company organised under the laws of the People's Republic of China, with its registered address at No. 88 Yangle Road, [district], Shanghai, China [to be confirmed] (\"AILU\")",
           "上海艾录包装股份有限公司（SHANGHAI AILU PACKAGE CO., LTD.），一家依据中华人民共和国法律设立的公司，注册地址为中国上海市[区]阳乐路88号[待确认]（以下简称“艾录”）"),
    sign=("SHANGHAI AILU PACKAGE CO., LTD.", "上海艾录包装股份有限公司"),
    place=("[Shanghai, China]", "[中国上海]"),
    subtitle=("on Cooperation in Market Development for Packaging,\nPacking Systems and PV Frames in Türkiye and the Region", "关于在土耳其及周边地区开展包装、包装系统及光伏边框市场开发合作"),
    recital=("AILU, together with its subsidiaries, manufactures industrial paper sacks, plastic and barrier packaging, intelligent filling and packing systems (REVOPAC), cosmetic tubes and containers (IKKO) and composite photovoltaic module frames.",
             "艾录及其子公司从事工业纸袋、塑料及高阻隔包装、智能灌装及包装系统（锐派 REVOPAC）、化妆品软管及容器（艾鲲 IKKO）以及复合材料光伏组件边框的制造。"),
    products=("(a) industrial paper sacks, including valve, square-bottom, heat-seal and sewn sacks; (b) plastic and barrier packaging and films; (c) REVOPAC filling, bagging, palletising and packing lines; (d) IKKO cosmetic, pharmaceutical and food tubes and containers; (e) composite photovoltaic module frames and other new-energy products; (f) consumer and food paper packaging; and (g) any other AILU group products later offered in the Territory",
              "（a）工业纸袋，包括阀口袋、方底袋、热封口袋及缝底袋；（b）塑料及高阻隔包装与薄膜；（c）锐派（REVOPAC）灌装、装袋、码垛及包装生产线；（d）艾鲲（IKKO）化妆品、药品及食品软管与容器；（e）复合材料光伏组件边框及其他新能源产品；（f）消费品及食品纸包装；以及（g）此后在合作区域内提供的任何其他艾录集团产品"),
    party_roles=("provide catalogues, technical data sheets, certificates and samples free of charge for customer trials; provide indicative and firm export prices in USD within five (5) working days of request; reserve production capacity for Registered Opportunities; provide technical support for qualification; and host customer visits to its plants",
                 "免费提供产品目录、技术数据表、证书及用于客户试用的样品；在收到请求后五（5）个工作日内提供以美元计价的指导价及正式出口报价；为登记项目预留产能；为产品认证提供技术支持；并接待客户参观工厂"),
    ulusoy_roles=("carry out a market study for the Territory; identify and develop customer accounts; organise samples, line trials and customer qualification; handle import, customs, warehousing and local delivery where agreed; manage claims and after-sales coordination; and provide market and competitor information",
                  "开展合作区域的市场调研；识别并开发客户；组织样品、产线试用及客户认证；在约定情况下负责进口、清关、仓储及本地配送；处理索赔及售后协调；并提供市场及竞争对手信息"),
    actions=[("Within two (2) weeks of signing, each Party names its contact persons and AILU provides catalogues, data sheets and certificates.", "本备忘录签署后两（2）周内，双方各自指定联系人，艾录提供产品目录、技术数据表及证书。"),
             ("Ulusoy completes a market study for Türkiye within about two (2) months and shares a joint entry plan with priority products and target customers.", "Ulusoy 在约两（2）个月内完成土耳其市场调研，并提交包含优先产品及目标客户的联合市场进入计划。"),
             ("AILU provides samples for the first customer trials within thirty (30) days of request.", "艾录在收到请求后三十（30）日内提供首批客户试用样品。")],
    special=[("Right to become distributor. AILU grants Ulusoy a right of first refusal to be appointed as AILU's distributor in Türkiye for any product line in the Territory. Before appointing any other distributor, agent or trading partner for Türkiye, AILU shall first offer the appointment to Ulusoy on the same terms.",
              "成为经销商的权利。艾录授予 Ulusoy 就合作区域内任何产品线被指定为艾录土耳其经销商的优先权。在指定任何其他土耳其经销商、代理商或贸易伙伴之前，艾录应首先以相同条件向 Ulusoy 提供该指定。"),
             ("AILU subsidiaries. This MOU covers the products of AILU's subsidiaries, including Shanghai Revopac Packaging Technology Co., Ltd. (REVOPAC), Shanghai IKKO New Material Technology Co., Ltd. (IKKO) and Nantong Aina New Energy Technology Co., Ltd. [legal names to be confirmed]. AILU shall procure that they comply with this MOU.",
              "艾录子公司。本备忘录涵盖艾录子公司的产品，包括上海锐派包装科技有限公司（REVOPAC）、上海艾鲲新材料科技有限公司（IKKO）及南通艾纳新能源科技有限公司[法定名称待确认]。艾录应促使上述子公司遵守本备忘录。"),
             ("AILU-referred accounts. Customers in the Territory that AILU asks Ulusoy to develop, including those listed in Part 2 of Annex A, are Registered Opportunities of Ulusoy from the date AILU refers them, regardless of any earlier contact between AILU and those customers.",
              "艾录转介客户。艾录请求 Ulusoy 开发的合作区域内客户（包括附件A第二部分所列客户），自艾录转介之日起即为 Ulusoy 的登记项目，无论艾录此前是否与该等客户有过接触。"),
             ("Distributor pricing. Where Ulusoy buys Products for resale, AILU shall sell to Ulusoy at prices no less favourable than those offered to any other distributor or trading partner in the Territory, so that Ulusoy's margin replaces the commission under Clause 7.",
              "经销价格。如 Ulusoy 采购合作产品用于转售，艾录向 Ulusoy 的售价不得劣于其向合作区域内任何其他经销商或贸易伙伴提供的价格，以 Ulusoy 的差价替代第七条项下的佣金。")],
    definitive=("a distribution agreement for agreed products in the Territory", "合作区域内约定产品的经销协议"),
    rates=("[●]", "[●]"),
    annex=[("Part 1 — Opportunities introduced by Ulusoy: none listed at signing. Customers introduced before signing are registered under Clause 5.6; further opportunities are added by registration notice.", "第一部分——Ulusoy 引荐的项目：签署时未列明。签署前已引荐的客户依第5.6条登记；其他项目通过登记通知补充。"),
           ("Part 2 — AILU-referred accounts (registered from the date of referral, 24 November 2026): Altınmarka Gıda San. ve Tic. A.Ş. (cocoa powder packaging); Omnia Nişasta (starch packaging); Mar Kimya Veteriner (milk powder packaging)", "第二部分——艾录转介客户（自转介之日即2026年11月24日起登记）：Altınmarka Gıda San. ve Tic. A.Ş.（可可粉包装）；Omnia Nişasta（淀粉包装）；Mar Kimya Veteriner（奶粉包装）")],
),
}


def build(key):
    c = COMPANIES[key]
    if c.get("light"):
        from mou_light import build_light
        return build_light(c, ULUSOY, TERRITORY_EN, TERRITORY_ZH)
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
        (f"C. The Parties wish to set out the framework for a long-term cooperation in which Ulusoy develops the market for {S}'s Products in the Territory, and to protect the customers and opportunities that Ulusoy introduces.",
         f"C. 双方希望确立长期合作框架，由 Ulusoy 在合作区域内开发{SZ}合作产品的市场，并保护 Ulusoy 所引荐的客户及项目机会。"),
        ("NOW, THEREFORE, the Parties agree as follows:", "为此，双方达成如下约定："),
    ]
    clauses = []
    clauses.append(("1. Purpose", "第一条 目的", [
        (f"1.1 The purpose of this MOU is to record the Parties' intention to cooperate in developing the market for {S}'s Products in the Territory, and to set out binding rules protecting the customers and opportunities introduced by Ulusoy.",
         f"1.1 本备忘录旨在记录双方在合作区域内共同开发{SZ}合作产品市场的意向，并确立保护 Ulusoy 所引荐客户及项目机会的约束性规则。")]))
    clauses.append(("2. Scope", "第二条 合作范围", [
        (f"2.1 Products. \"Products\" means {c['products'][0]}.", f"2.1 合作产品。“合作产品”指{c['products'][1]}。"),
        (f"2.2 Territory. \"Territory\" means {TERRITORY_EN}.", f"2.2 合作区域。“合作区域”指{TERRITORY_ZH}。"),
        (f"2.3 Affiliates. {S} shall procure that its affiliates comply with this MOU as if they were a Party. Products supplied by {S}'s affiliates are covered by this MOU.",
         f"2.3 关联公司。{SZ}应促使其关联公司如同本备忘录一方一样遵守本备忘录。由{SZ}关联公司提供的产品同样受本备忘录约束。"),
        ("2.4 Ulusoy's freedom to cooperate. Ulusoy is free to cooperate with other manufacturers and suppliers, including competitors, in the Territory and elsewhere. This does not breach this MOU, provided Ulusoy keeps the other Party's confidential information confidential.",
         "2.4 Ulusoy 的合作自由。Ulusoy 可在合作区域内外自由与其他制造商及供应商（包括竞争对手）开展合作。只要 Ulusoy 对另一方的保密信息予以保密，上述合作不构成对本备忘录的违反。"),
    ]))
    clauses.append(("3. Roles of the Parties", "第三条 双方职责", [
        (f"3.1 Ulusoy will {c['ulusoy_roles'][0]}.", f"3.1 Ulusoy 将{c['ulusoy_roles'][1]}。"),
        (f"3.2 {S} will {c['party_roles'][0]}.", f"3.2 {SZ}将{c['party_roles'][1]}。"),
        ("3.3 Each Party acts as an independent contractor. Neither Party may bind the other without prior written consent.", "3.3 双方均为独立的合同主体。未经对方事先书面同意，任何一方均无权约束对方。"),
    ]))
    clauses.append(("4. Staged Cooperation and Definitive Agreement", "第四条 分阶段合作及正式协议", [
        (f"4.1 The Parties intend to develop the cooperation in stages: market development, first orders, and a long-term presence in the Territory. The Parties shall negotiate in good faith and aim to sign {c['definitive'][0]} within six (6) months of signing this MOU.",
         f"4.1 双方拟分阶段推进合作：市场开发、首批订单及在合作区域内的长期布局。双方应本着诚信原则进行谈判，力争在本备忘录签署后六（6）个月内签订{c['definitive'][1]}。"),
        (f"4.2 Right of first refusal. During the term of this MOU, before appointing any other agent, representative, distributor or partner for the Products in Türkiye, {S} shall first offer that appointment to Ulusoy on the same terms. Ulusoy shall respond within thirty (30) days. If Ulusoy declines, {S} may appoint the third party only on terms no more favourable than those offered to Ulusoy; any better terms must first be offered to Ulusoy again.",
         f"4.2 优先权。在本备忘录有效期内，{SZ}在为合作产品于土耳其指定任何其他代理商、代表、经销商或合作伙伴之前，应首先以相同条件向 Ulusoy 提供该指定。Ulusoy 应在三十（30）日内答复。如 Ulusoy 拒绝，{SZ}仅可按不优于向 Ulusoy 所提条件的条件指定该第三方；任何更优条件须首先再次向 Ulusoy 提供。"),
        ("4.3 Until a definitive agreement is signed, Clauses 5 to 7 govern all opportunities registered by Ulusoy.", "4.3 在正式协议签署前，Ulusoy 登记的所有项目机会均适用第五条至第七条。"),
    ] + [(f"4.{4+i} " + en, f"4.{4+i} " + zh) for i, (en, zh) in enumerate(c["special"])]))
    clauses.append(("5. Registration of Opportunities", "第五条 项目登记", [
        (f"5.1 Ulusoy may register any customer, project or opportunity in the Territory (a \"Registered Opportunity\") by written notice (including email) to {S}'s contact person, stating the customer, the project or plant and the Products of interest.",
         f"5.1 Ulusoy 可通过向{SZ}联系人发出书面通知（包括电子邮件）登记合作区域内的任何客户、项目或机会（“登记项目”），注明客户、项目或工厂及意向合作产品。"),
        (f"5.2 {S} shall confirm the registration within ten (10) working days. If {S} does not reply within that period, the registration is deemed accepted. {S} may reject a registration only by showing, with written evidence dated before the registration notice, that it was already actively negotiating with that customer for the same project. Registrations shall not otherwise be rejected.",
         f"5.2 {SZ}应在十（10）个工作日内确认登记。如{SZ}在该期限内未答复，视为接受登记。{SZ}仅可在出示登记通知日期之前的书面证据、证明其已就同一项目与该客户进行实质性洽谈的情况下拒绝登记，除此之外不得拒绝登记。"),
        ("5.3 A Registered Opportunity covers the customer and its affiliates, for all of their projects and plants in the Territory involving the Products.", "5.3 登记项目涵盖该客户及其关联公司在合作区域内涉及合作产品的全部项目及工厂。"),
        ("5.4 A registration is protected for twenty-four (24) months from acceptance and is automatically renewed for further twelve (12) month periods while discussions, offers or orders with the customer continue.", "5.4 登记自接受之日起受保护二十四（24）个月，并在与该客户的洽谈、报价或订单持续期间自动续期，每次续期十二（12）个月。"),
        ("5.5 The opportunities listed in Annex A are Registered Opportunities from the date of signing.", "5.5 附件A所列项目自本备忘录签署之日起即为登记项目。"),
        (f"5.6 Introductions before signing. Any customer or project that Ulusoy introduced or named to {S} in writing (including by email or messaging) before signing becomes a Registered Opportunity when Ulusoy confirms it by notice within thirty (30) days of signing, with protection counted from the date of the original introduction.",
         f"5.6 签署前的引荐。Ulusoy 在本备忘录签署前以书面形式（包括电子邮件或即时通讯）向{SZ}引荐或提及的任何客户或项目，经 Ulusoy 在签署后三十（30）日内发出通知确认后即成为登记项目，保护期自最初引荐之日起计算。"),
        ("5.7 Indirect purchases. Purchases of Products for a Registered Opportunity by any EPC contractor, developer, trader, investor or affiliate of the customer are treated as purchases by the Registered Opportunity.",
         "5.7 间接采购。任何 EPC 总包商、开发商、贸易商、投资方或客户关联公司为登记项目采购合作产品，均视为登记项目的采购。"),
    ]))
    clauses.append(("6. Non-Circumvention", "第六条 不规避", [
        (f"6.1 {S} shall not, directly or indirectly (including through its affiliates, employees, other agents, distributors or partners), contact, quote, negotiate with, contract with or supply any Registered Opportunity except through or with the written consent of Ulusoy.",
         f"6.1 未经 Ulusoy 参与或书面同意，{SZ}不得直接或间接（包括通过其关联公司、员工、其他代理商、经销商或合作伙伴）联系任何登记项目，或向其报价、与其谈判、签约或供货。"),
        (f"6.2 Any enquiry that {S} receives from a Registered Opportunity shall be passed to Ulusoy within five (5) working days and handled jointly.",
         f"6.2 {SZ}收到登记项目的任何询价，应在五（5）个工作日内转交 Ulusoy，并由双方共同处理。"),
        (f"6.3 {S} shall not use information received from Ulusoy to approach any customer independently.", f"6.3 {SZ}不得利用从 Ulusoy 获得的信息独立接触任何客户。"),
        (f"6.4 {S} shall not split, re-route or restructure any contract, or shift price between products and services, to reduce Ulusoy's remuneration. Prices offered for Registered Opportunities shall be no less favourable than those {S} offers directly to comparable customers in the Territory.",
         f"6.4 {SZ}不得为减少 Ulusoy 的报酬而拆分、转移或重组任何合同，或在产品与服务之间转移价格。为登记项目提供的价格不得劣于{SZ}直接向合作区域内同类客户提供的价格。"),
    ]))
    clauses.append(("7. Remuneration of Ulusoy", "第七条 Ulusoy 的报酬", [
        (f"7.1 Ulusoy is entitled to remuneration on every contract, order, follow-on order, expansion, spare-parts sale and service agreement between {S} (or its affiliates) and a Registered Opportunity, whether or not Ulusoy signs it.",
         f"7.1 对于{SZ}（或其关联公司）与登记项目之间的每一份合同、订单、追加订单、扩建项目、备件销售及服务协议，无论 Ulusoy 是否签署，Ulusoy 均有权获得报酬。"),
        (f"7.2 The remuneration model (commission, margin or Ulusoy acting as contracting party) may be agreed for each project. Unless otherwise agreed in writing, the commission is {R}% of the contract value. \"Contract value\" means the total price payable by the customer, including all variations, spare parts and services, excluding only VAT.",
         f"7.2 报酬模式（佣金、差价或由 Ulusoy 作为签约方）可逐个项目约定。除非另有书面约定，佣金为合同金额的{R}%。“合同金额”指客户应付的全部价款，包括所有变更、备件及服务，仅不含增值税。"),
        (f"7.3 Commission is paid in USD, in proportion to each payment {S} receives from the customer, within fifteen (15) days of receipt, without set-off or deduction.",
         f"7.3 佣金以美元支付，按{SZ}每次收到客户付款的比例，在收款后十五（15）日内支付，不得抵销或扣减。"),
        (f"7.4 {S} shall inform Ulusoy of every offer, contract and payment involving a Registered Opportunity and, on request, provide copies of the relevant invoices.",
         f"7.4 {SZ}应将涉及登记项目的每份报价、合同及付款告知 Ulusoy，并应要求提供相关发票副本。"),
        ("7.5 Tail period. Ulusoy's entitlement continues for any contract signed with a Registered Opportunity until the later of the end of its protection period and twenty-four (24) months after expiry or termination of this MOU, for whatever reason.",
         "7.5 延续期。对于与登记项目签订的任何合同，Ulusoy 的报酬权利持续有效，直至其保护期届满之日与本备忘录因任何原因期满或终止后二十四（24）个月两者中较晚者。"),
        (f"7.6 If {S} breaches Clause 6, it shall pay Ulusoy the full remuneration that Ulusoy would have earned, plus liquidated damages equal to {LD}% of the contract value, which the Parties agree is a genuine pre-estimate of Ulusoy's loss, without prejudice to other remedies.",
         f"7.6 如{SZ}违反第六条，应向 Ulusoy 支付其本应获得的全部报酬，另加相当于合同金额{LD}%的违约金，双方确认该金额为对 Ulusoy 损失的合理预估，且不影响其他救济。"),
        (f"7.7 If a customer payment is reduced, waived or not collected because of an act or omission of {S}, or a contract is cancelled for reasons attributable to {S}, Ulusoy's remuneration is calculated on the full contract value.",
         f"7.7 如因{SZ}的作为或不作为导致客户付款被减少、豁免或未能收取，或因可归责于{SZ}的原因导致合同被取消，Ulusoy 的报酬按全部合同金额计算。"),
        (f"7.8 All payments to Ulusoy are made without deduction or withholding of any tax. If a deduction is required by law, {S} increases the payment so that Ulusoy receives the full amount it would have received without the deduction.",
         f"7.8 向 Ulusoy 支付的所有款项均不得扣除或代扣任何税款。如法律要求扣除，{SZ}应增加付款金额，使 Ulusoy 实际收到的金额等于未扣除时应收的全额。"),
        ("7.9 Ulusoy invoices its remuneration. Late payments bear interest at one percent (1%) per month.",
         "7.9 Ulusoy 就其报酬开具发票。逾期付款按每月百分之一（1%）计收利息。"),
        (f"7.10 Once a year, Ulusoy may have an independent auditor check {S}'s records relating to Registered Opportunities. If an underpayment of more than five percent (5%) is found, {S} pays the cost of the audit.",
         f"7.10 Ulusoy 每年可委托独立审计师核查{SZ}与登记项目相关的记录。如发现少付超过百分之五（5%），审计费用由{SZ}承担。"),
    ] + [(f"7.{11+i} " + en, f"7.{11+i} " + zh) for i, (en, zh) in enumerate(c.get("extra7", []))]))
    clauses.append(("8. First Joint Actions", "第八条 首批合作行动", [(f"8.{i+1} " + en, f"8.{i+1} " + zh) for i, (en, zh) in enumerate(c["actions"])]))
    clauses.append(("9. Costs and Exhibitions", "第九条 费用及展会", [
        ("9.1 Each Party bears its own costs, except as stated in this MOU. Samples, technical documentation and the travel of its own engineers are at the cost of the Party providing them.",
         "9.1 除本备忘录另有约定外，双方各自承担己方费用。样品、技术资料及己方工程师的差旅费用由提供方承担。"),
        (f"9.2 Exhibitions before the definitive agreement. If the Parties jointly exhibit the Products at a trade fair in the Territory before the definitive agreement is signed (and in any case within six (6) months of signing this MOU), the cost of the booth (space rental, stand construction and booth services) is shared equally between the Parties. Personnel, travel and accommodation costs remain with each Party under Clause 9.1.",
         f"9.2 正式协议签署前的展会。如双方在正式协议签署前（且无论如何在本备忘录签署后六（6）个月内）在合作区域内共同参加展会展示合作产品，展位费用（场地租金、展台搭建及展位服务）由双方平均分担。人员、差旅及住宿费用依第9.1条由各方自行承担。"),
        (f"9.3 Exhibitions after the definitive agreement. The definitive agreement will provide that Ulusoy, as {S}'s agent or distributor in the Territory, exhibits the Products at least once a year at a relevant trade fair in the Territory. The sharing of the costs of these exhibitions will be agreed in the definitive agreement.",
         f"9.3 正式协议签署后的展会。正式协议将约定，Ulusoy 作为{SZ}在合作区域内的代理商或经销商，每年至少一次在合作区域内的相关展会上展示合作产品。该等展会费用的分担方式将在正式协议中约定。")]))
    clauses.append(("10. Confidentiality", "第十条 保密", [
        ("10.1 Each Party keeps confidential all non-public information received from the other, including customer, project and pricing information, and uses it only for this MOU. Customer information provided by Ulusoy remains Ulusoy's confidential information. This obligation survives for five (5) years after expiry or termination.",
         "10.1 双方应对从对方获得的所有非公开信息（包括客户、项目及价格信息）予以保密，并仅为本备忘录之目的使用。Ulusoy 提供的客户信息始终属于 Ulusoy 的保密信息。本义务在本备忘录期满或终止后继续有效五（5）年。")]))
    clauses.append(("11. Compliance", "第十一条 合规", [
        ("11.1 Each Party complies with all applicable laws, including anti-bribery, export control, sanctions and competition laws.", "11.1 双方应遵守所有适用法律，包括反贿赂、出口管制、制裁及竞争法律。"),
        ("11.2 Ulusoy's remuneration is consideration for genuine market-development, sales-support and coordination services. No part of it shall be used for any improper payment.", "11.2 Ulusoy 的报酬系其提供真实的市场开发、销售支持及协调服务的对价，其任何部分均不得用于不正当付款。")]))
    clauses.append(("12. Names, Intellectual Property and Staff", "第十二条 名称、知识产权及人员", [
        ("12.1 Neither Party uses the other's name or logo, or announces this MOU publicly, without prior written consent. Each Party keeps its intellectual property.", "12.1 未经对方事先书面同意，任何一方不得使用对方名称或标识，亦不得公开宣布本备忘录。双方各自保留其知识产权。"),
        (f"12.2 During the term and for twelve (12) months after, {S} shall not employ or engage any employee of Ulusoy involved in this cooperation without Ulusoy's written consent.",
         f"12.2 在本备忘录有效期内及其后十二（12）个月内，未经 Ulusoy 书面同意，{SZ}不得雇用或聘用参与本合作的任何 Ulusoy 员工。"),
        (f"12.3 Liability. {S} alone is responsible for its Products, their delivery, quality and performance, and indemnifies Ulusoy against any claim relating to them. Ulusoy's total liability under this MOU is limited to the remuneration it received in the preceding twelve (12) months.",
         f"12.3 责任。{SZ}独自对其合作产品及其交付、质量和性能负责，并就与之相关的任何索赔使 Ulusoy 免受损失。Ulusoy 在本备忘录项下的全部责任以其在此前十二（12）个月内收到的报酬为限。"),
        (f"12.4 Assignment. Ulusoy may transfer this MOU to any company of the Ulusoy Group by notice. {S} may not transfer it without Ulusoy's written consent. A change of control of {S} does not affect Ulusoy's rights.",
         f"12.4 转让。Ulusoy 可通过通知将本备忘录转让给 Ulusoy 集团的任何公司。未经 Ulusoy 书面同意，{SZ}不得转让本备忘录。{SZ}控制权的变更不影响 Ulusoy 的权利。"),
    ]))
    clauses.append(("13. Legal Effect", "第十三条 法律效力", [
        ("13.1 Clauses 1 to 4 and 8 are a statement of intent, except Clauses 2.3, 2.4, 4.2, 4.3 and the special provisions of Clause 4, which are legally binding. Clauses 5, 6, 7, 9, 10, 11, 12, 13, 14, 15 and 16 are legally binding.",
         "13.1 第一条至第四条及第八条为意向性条款，但第2.3条、第2.4条、第4.2条、第4.3条及第四条中的特别约定具有法律约束力。第五条、第六条、第七条、第九条、第十条、第十一条、第十二条、第十三条、第十四条、第十五条及第十六条具有法律约束力。")]))
    clauses.append(("14. Term and Termination", "第十四条 期限及终止", [
        ("14.1 This MOU takes effect on signing and remains in force for three (3) years, renewing automatically for further one (1) year periods unless either Party gives ninety (90) days' written notice.", "14.1 本备忘录自签署之日起生效，有效期三（3）年；除非任何一方提前九十（90）日书面通知，否则自动续期，每次续期一（1）年。"),
        ("14.2 Either Party may terminate this MOU on ninety (90) days' written notice. Clauses 5, 6, 7, 10, 12 and 15 survive expiry or termination for the periods stated in them.", "14.2 任何一方可提前九十（90）日书面通知终止本备忘录。第五条、第六条、第七条、第十条、第十二条及第十五条在本备忘录期满或终止后按其规定的期限继续有效。"),
    ]))
    clauses.append(("15. Governing Law and Disputes", "第十五条 适用法律及争议解决", [
        ("15.1 This MOU is governed by the laws of Hong Kong SAR.", "15.1 本备忘录适用中华人民共和国香港特别行政区法律。"),
        ("15.2 Disputes not resolved by consultation within thirty (30) days are finally settled by arbitration administered by the Hong Kong International Arbitration Centre under its rules. The seat is Hong Kong and the language is English.",
         "15.2 争议如在三十（30）日内未能协商解决，应提交香港国际仲裁中心按其规则进行最终仲裁。仲裁地为香港，仲裁语言为英文。"),
    ]))
    clauses.append(("16. Language, Counterparts and Notices", "第十六条 语言、文本及通知", [
        ("16.1 This MOU is made in English and Chinese. In case of inconsistency, the English version prevails.", "16.1 本备忘录以英文和中文书就。如两种文本存在不一致，以英文文本为准。"),
        ("16.2 This MOU is signed in two (2) originals; scanned signatures are valid. Notices, including registration notices, may be given by email to the contact persons named under Clause 8 and are effective on the day they are sent.", "16.2 本备忘录一式两（2）份；扫描签字同样有效。通知（包括登记通知）可通过电子邮件发送至依第八条指定的联系人，并于发送当日生效。"),
    ]))
    over, heads = c.get("over", {}), c.get("heads", {})
    if over or heads:
        cl2 = []
        for h_en, h_zh, rows in clauses:
            num = h_en.split(".")[0]
            if num in heads:
                h_en, h_zh = heads[num]
            rr = []
            for en, zh in rows:
                k = en.split(" ")[0]
                if k in over:
                    if over[k] is None:
                        continue
                    en, zh = over[k]
                rr.append((en, zh))
            cl2.append((h_en, h_zh, rr))
        clauses = cl2
    annex = [("ANNEX A — Registered Opportunities at signing", "附件A——签署时的登记项目")] + [(f"{i+1}. " + en, f"{i+1}. " + zh) for i, (en, zh) in enumerate(c["annex"])]
    annex_b = [("ANNEX B — Registration notice (minimum content)", "附件B——登记通知（最低内容）"),
               ("Customer name and group; plant or project and location; Products of interest; expected timing; Ulusoy contact; date of notice.",
                "客户名称及所属集团；工厂或项目及所在地；意向合作产品；预计时间；Ulusoy 联系人；通知日期。")]
    return dict(file=c["file"], title=("MEMORANDUM OF UNDERSTANDING", "谅解备忘录"), subtitle=c["subtitle"], parties=parties, recitals=recitals,
                clauses=clauses, annex=annex, annex_b=annex_b, sign=[c["sign"], ("ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.", "ULUSOY ROBOTİK VE TEKNOLOJİLERİ A.Ş.")], short=S)
