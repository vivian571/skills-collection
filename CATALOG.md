# CATALOG · 技能总索引

共 905 张卡，7 个分类。本文件由 `scripts/build_catalog.py` 自动生成，不要手改。

## 写作与出版

### [supervisor-writing（写作子集）](cards/writing-publishing/supervisor-writing.md)

- 一句话: 把港科大（广州）骆昱宇老师十年顶会经验炼成的 6 个写作技能，适配到文章/书稿写作流程。
- 来源: 改编
- 许可: CC BY-NC-SA 4.0（仅个人非商用）
- 位置: ~/workspace/custom-skills/local-supervisor-writing/
- 调用: 「评估一下这个选题」「帮我预审这篇文章」

### [wechat-draft-publisher（公众号草稿箱发布）](cards/writing-publishing/wechat-draft-publisher.md)

- 一句话: Markdown → 公众号样式 HTML → 经官方 API 进草稿箱，到此为止，发表永远手动。
- 来源: 自建
- 许可: 自有（源仓库 vivian571/wechat-publisher）
- 位置: ~/workspace/custom-skills/local-wechat-draft-publisher/
- 调用: 「把这篇推到公众号草稿箱」

## 分析与诊断

### [agent-trace（Agent 轨迹分析三件套）](cards/analysis-diagnosis/agent-trace.md)

- 一句话: 把 Agent 的 JSONL 轨迹投影成执行链，并重建每次请求的上下文做 token 尸检。
- 来源: 改编
- 许可: 思路源自 xuanyuanzhifeng/dsh-plugin-agent-workflow（MIT），代码独立重写
- 位置: ~/workspace/custom-skills/local-agent-trace/
- 调用: 「看一下这次 agent 跑了什么」「这次调用为什么这么贵」

### [six-layer-analysis（六层分析法）](cards/analysis-diagnosis/six-layer-analysis.md)

- 一句话: 把一个问题从信息、逻辑、系统、人性、意义到行动/验证逐层看透。
- 来源: 自建
- 许可: 自有
- 位置: ~/workspace/custom-skills/local-six-layer-analysis/
- 调用: 「全面分析」「用六层分析」「帮我拆一下这件事」「值不值得投入」

## 逆向工程

### [rea-reverse（REA 逆向工作流轻量版）](cards/reverse-engineering/rea-reverse.md)

- 一句话: 反编译 → 追踪 → 带证据和局限的结论 → 复现，三条逆向线各一个技能。
- 来源: 改编
- 许可: 蒸馏自 morluto/rea 的工作流，后端工具均为开源
- 位置: ~/workspace/custom-skills/local-rea-reverse/
- 调用: 「扒一下这个 APK 的登录逻辑」

## 视频与视觉

### [anatomy（等距技术图解）](cards/video-visual/anatomy.md)

- 一句话: 把一个技术概念画成精细的交互式等距 SVG 实物图（仪表、机柜、锁具式的物理对象）。
- 来源: 外部
- 许可: MIT
- 位置: ~/workspace/custom-skills/local-anatomy/
- 调用: 「用 anatomy 画一张 XX 原理图」

### [kaomei/stickman-video-director（火柴人视频导演）](cards/video-visual/kaomei-stickman-video-director.md)

- 一句话: 把主题、文章或脚本变成火柴人视频：导演模式出分镜脚本和逐场生成提示词，Autopilot 模式本地渲染带配音、字幕、微动效的成片。
- 来源: 外部（已安装本地）
- 许可: MIT
- 位置: ~/workspace/custom-skills/local-stickman-video-director/（技能名 directing-stickman-videos；上游 https://github.com/kaomei/stickman-video-director）
- 调用: 「用火柴人导演模式做一段 XX」「用 Autopilot 模式把这篇稿子成片」

### [sweety-handdraw-video（手绘讲解视频）](cards/video-visual/sweety-handdraw-video.md)

- 一句话: 根据主题或讲解稿制作带封面的完整手绘讲解视频，按实际配音逐字安排描线与填色。
- 来源: 改编
- 许可: MIT（上游 LICENSE）
- 位置: ~/workspace/custom-skills/local-sweety-handdraw-video/
- 调用: 「做一个手绘讲解视频」（每日 08:00 手绘 cron 亦走此管线）

### [video-kb（短视频知识库）](cards/video-visual/video-kb.md)

- 一句话: 把短视频转写并提炼成可搜索的知识库笔记，接进个人档案馆。
- 来源: 自建
- 许可: 自有
- 位置: ~/workspace/custom-skills/local-video-kb/
- 调用: 「把这个视频收进知识库」「抖音视频提炼」「把这条群分享视频入库」

## 行为与决策

### [human-cheat-codes（人类作弊器）](cards/behavior-decision/human-cheat-codes.md)

- 一句话: 五本行为科学经典拆出的 31 个实战战术，呼叫时出战斗卡。
- 来源: 自建
- 许可: 自有（战术提炼自五本公开出版物）
- 位置: ~/workspace/custom-skills/local-human-cheat-codes/
- 调用: 点名战术代号，或描述场景（谈判议价、沉没成本、重大决策、拖延启动、说服、被甩锅）

## 教育与学习

### [edulab（教育技能集合）](cards/education-learning/edulab.md)

- 一句话: 把学科问题转成可交互的教学网页和带配音的讲解视频，6 个子技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: ~/workspace/custom-skills/local-edulab/（上游 https://github.com/wy51ai/edulab）
- 调用: 「解这道立体几何题」「随机出一道圆锥曲线题」「把这道物理题做成讲解视频」

## 外部收藏

### [0x0funky/agent-sprite-forge（2D 游戏美术资产锻造技能）](cards/external-collection/0x0funky-agent-sprite-forge.md)

- 一句话: 做像素角色、精灵表、角色动画、瓦片地图与特效等 2D 游戏资产的 Agent 技能集。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/0x0funky/agent-sprite-forge
- 调用: 未安装，收藏备查

### [1npo/dossier（带引用、可定位提交的 HTML 调研档案）](cards/external-collection/1npo-dossier.md)

- 一句话: Claude Code 调研档案技能：产出带引用、按提交定位来源的 HTML 档案，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/1npo/dossier
- 调用: 未安装，收藏备查

### [23blocks-OS/ai-maestro（Agent 编排器技能系统）](cards/external-collection/23blocks-os-ai-maestro.md)

- 一句话: 给 AI agent 加超能力的编排器：记忆搜索、代码能力等技能系统，附 1 个可交付的 agent-browser 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/23blocks-OS/ai-maestro
- 调用: 未安装，收藏备查

### [37800556-boop/product-story-skill（剧情带货编剧单技能）](cards/external-collection/37800556-boop-product-story-skill.md)

- 一句话: 用产品故事、新闻改编和 11 条案例，写出有情感转折与购买理由的中文短片剧本，Codex 单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/37800556-boop/product-story-skill
- 调用: 未安装，收藏备查

### [7etsuo/banger（Suno 热歌写作单技能）](cards/external-collection/7etsuo-banger.md)

- 一句话: 给 Suno 写热歌的单技能：钩子优先的歌词、经验证的风格提示词与专家设置，1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/7etsuo/banger
- 调用: 未安装，收藏备查

### [8toy/antigravity-skills（创作者提示词技能集）](cards/external-collection/8toy-antigravity-skills.md)

- 一句话: 不用再重写创作者提示词：42 个 AI agent 技能（100 种电影风格、文档、16 种动画、Instagram、YouTube），树内 43 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/8toy/antigravity-skills
- 调用: 未安装，收藏备查

### [ADRenaline-Suite/plugin-documentation（文档写作插件）](cards/external-collection/adrenaline-suite-plugin-documentation.md)

- 一句话: 文档写作插件：按 Diataxis 类型一次写一份面向读者的文档，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ADRenaline-Suite/plugin-documentation
- 调用: 未安装，收藏备查

### [ADRenaline-Suite/plugin-project-context（项目上下文插件）](cards/external-collection/adrenaline-suite-plugin-project-context.md)

- 一句话: 项目上下文插件：记录项目的现状图——边界、有来源的事实、适配的 ADRenaline 插件，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ADRenaline-Suite/plugin-project-context
- 调用: 未安装，收藏备查

### [ADRenaline-Suite/plugin-project-manager（项目管理插件）](cards/external-collection/adrenaline-suite-plugin-project-manager.md)

- 一句话: 项目管理插件：写用例、跨仓任务、进度报告、冲刺计划与排好序的 backlog，共 5 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ADRenaline-Suite/plugin-project-manager
- 调用: 未安装，收藏备查

### [ADRenaline-Suite/plugin-software-architect（软件架构师插件）](cards/external-collection/adrenaline-suite-plugin-software-architect.md)

- 一句话: 软件架构师插件：评估架构，写 4+1 视图与 arc42 手册，每节白话加一张图，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ADRenaline-Suite/plugin-software-architect
- 调用: 未安装，收藏备查

### [ADRenaline-Suite/plugin-ui-ux-design（UI/UX 设计插件）](cards/external-collection/adrenaline-suite-plugin-ui-ux-design.md)

- 一句话: UI/UX 设计插件：从任务到交付与评估，设计屏幕的体验与界面，不写代码，共 8 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ADRenaline-Suite/plugin-ui-ux-design
- 调用: 未安装，收藏备查

### [ADRenaline-Suite/plugin-uml-diagrams（UML 图绘制插件）](cards/external-collection/adrenaline-suite-plugin-uml-diagrams.md)

- 一句话: UML 图绘制插件：9 种 UML 1.5 图与 14 种 UML 2.5.1 图各按自家符号画，不混版本，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ADRenaline-Suite/plugin-uml-diagrams
- 调用: 未安装，收藏备查

### [ADRenaline-Suite/plugin-ux-writing（界面文案写作插件）](cards/external-collection/adrenaline-suite-plugin-ux-writing.md)

- 一句话: 界面文案写作插件：按产品语言写界面文案，兼顾语气与术语表，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ADRenaline-Suite/plugin-ux-writing
- 调用: 未安装，收藏备查

### [AGIHunt/blurt（agent 时代键盘技能）](cards/external-collection/agihunt-blurt.md)

- 一句话: 给 agent 用的键盘：听写、屏幕取字、翻译、截图与录屏，服务 Claude Code、Codex 等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AGIHunt/blurt
- 调用: 未安装，收藏备查

### [AIPMAndy/ClearSkill（磁盘清理决策技能）](cards/external-collection/aipmandy-clearskill.md)

- 一句话: 帮 Claude Code 做安全的磁盘清理决策——先判断能不能删、再决定怎么删的单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AIPMAndy/ClearSkill
- 调用: 未安装，收藏备查

### [Aaaaq-as/GrowMe（与你一起成长的 AI 技能）](cards/external-collection/aaaaq-as-growme.md)

- 一句话: 会随你成长的 AI 技能：从反馈中学习、练习新技能、验证进展、保留有效做法，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Aaaaq-as/GrowMe
- 调用: 未安装，收藏备查

### [Aaaaq-as/UnMold（保留品味、打破模具的视觉语法技能）](cards/external-collection/aaaaq-as-unmold.md)

- 一句话: 保留品味、打破模具：轻量双语 Agent Skill，把可迁移的视觉语法与具体风格分开，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Aaaaq-as/UnMold
- 调用: 未安装，收藏备查

### [Aaryan1524/visualize（一步一图的可视化讲解单技能）](cards/external-collection/aaryan1524-visualize.md)

- 一句话: 一句话需求变成一步一步的可视化讲解：图以运行中的模型为准校对，配语音讲解，读者边预测边练习，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Aaryan1524/visualize
- 调用: 未安装，收藏备查

### [Acurast/acurast-cli（手机算力网络部署单技能）](cards/external-collection/acurast-acurast-cli.md)

- 一句话: 把代码部署到 Acurast 手机算力网络的单技能：acurast.json、NodeJS 任务、Linux 容器、隧道公开服务、费用估算与取消部署，1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/Acurast/acurast-cli
- 调用: 未安装，收藏备查

### [Agent-Engineer-Master/skill-engineer（Skill Engineer 公开技能库）](cards/external-collection/agent-engineer-master-skill-engineer.md)

- 一句话: 公开技能库：设计、工程、法务合规、营销、运营、产品与行业分析等域的可执行工作流技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Agent-Engineer-Master/skill-engineer
- 调用: 未安装，收藏备查

### [Agents365-ai/drawio-skill（自然语言转 Draw.io 图技能）](cards/external-collection/agents365-ai-drawio-skill.md)

- 一句话: 把自然语言、代码、Terraform/K8s 配置、SQL、OpenAPI、AsyncAPI、Protobuf 等转成 Draw.io 图表的单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Agents365-ai/drawio-skill
- 调用: 未安装，收藏备查

### [AgriciDaniel/claude-ads（付费媒体运营技能）](cards/external-collection/agricidaniel-claude-ads.md)

- 一句话: Claude-first 的付费媒体运营技能：覆盖 12 个广告平台的投放、审计、预算、创意与归因，共 34 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AgriciDaniel/claude-ads
- 调用: 未安装，收藏备查

### [AgriciDaniel/claude-blog（博客写作技能库）](cards/external-collection/agricidaniel-claude-blog.md)

- 一句话: Claude Code 的免费开源博客写作技能：查最新来源、按答案优先写 Google 与 AI 问答友好的文章，另有独立审稿人打分，共 33 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AgriciDaniel/claude-blog
- 调用: 未安装，收藏备查

### [AgriciDaniel/claude-obsidian（Obsidian 第二大脑技能）](cards/external-collection/agricidaniel-claude-obsidian.md)

- 一句话: 给 Claude Code 的自组织 Obsidian 第二大脑：wiki 检索、摄入、整理、研究、画布等 15 个可交付技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AgriciDaniel/claude-obsidian
- 调用: 未安装，收藏备查

### [AgriciDaniel/claude-seo（通用 SEO 技能库）](cards/external-collection/agricidaniel-claude-seo.md)

- 一句话: Claude Code 通用 SEO 技能：技术 SEO、E-E-A-T、结构化数据、GEO/AEO、agent 可读性、外链、本地 SEO 等，树内 35 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AgriciDaniel/claude-seo
- 调用: 未安装，收藏备查

### [AgriciDaniel/prompting-master-brain（提示词工程大脑单技能）](cards/external-collection/agricidaniel-prompting-master-brain.md)

- 一句话: 免费提示词工程大脑：带来源的打法、提示词模板、迁移清单与评测量规，根目录 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AgriciDaniel/prompting-master-brain
- 调用: 未安装，收藏备查

### [Ajian-Motion/ajian-motion（程序化人体动画单技能）](cards/external-collection/ajian-motion-ajian-motion.md)

- 一句话: 程序化人体动画：可编辑手势、姿态重建、离线查看器，附 Codex 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ajian-Motion/ajian-motion
- 调用: 未安装，收藏备查

### [AlexjComeau/marmalade（开源 AEO / GEO 替代品技能）](cards/external-collection/alexjcomeau-marmalade.md)

- 一句话: 不再为 AEO / GEO 付高价：开源替代 Profound、Peec AI 与 Jam，查 AI 向买家推荐了哪些品牌，共 8 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AlexjComeau/marmalade
- 调用: 未安装，收藏备查

### [Alisa0808/vox-director（Vox 拼贴讲解视频技能）](cards/external-collection/alisa0808-vox-director.md)

- 一句话: 把一个主题自动做成 Vox 风纸拼贴讲解/广告视频的 agent skill，全流程跑在 Atlas Cloud + ffmpeg 上。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Alisa0808/vox-director
- 调用: 未安装，收藏备查

### [Andrea010725/tokendiet（省 token 的数值门禁技能）](cards/external-collection/andrea010725-tokendiet.md)

- 一句话: 零依赖 CLI + Agent Skill + PostToolUse 数值门禁钩子，面向 Python 与 ML 编码 Agent，附可选 MCP。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Andrea010725/tokendiet
- 调用: 未安装，收藏备查

### [ApolloMonasa/contest-solver（编程竞赛做题工作流）](cards/external-collection/apollomonasa-contest-solver.md)

- 一句话: 编程竞赛做题工作流 agent 技能：调研→补问→规划→TDD→分批提交→提测循环，按 Agent Skills 标准格式写成。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ApolloMonasa/contest-solver
- 调用: 未安装，收藏备查

### [Appllama/appllama-skills（高收入应用模式转移动界面技能）](cards/external-collection/appllama-appllama-skills.md)

- 一句话: 把头部高收入应用的模式转成原生品质移动端界面的 Agent 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Appllama/appllama-skills
- 调用: 未安装，收藏备查

### [Ar9av/obsidian-wiki（Obsidian 数字大脑技能集）](cards/external-collection/ar9av-obsidian-wiki.md)

- 一句话: 让 agent 用 Obsidian wiki 构建与维护数字大脑的记忆系统框架，树内 42 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ar9av/obsidian-wiki
- 调用: 未安装，收藏备查

### [Asakitan/midolan-atelier-skills（米多岚角色画室技能）](cards/external-collection/asakitan-midolan-atelier-skills.md)

- 一句话: 两套角色制作技能：从数学原画、逐笔回放到 Blender 绑定、步态和衣发模拟，含例图与复现指南。
- 来源: 外部
- 许可: NOASSERTION
- 位置: https://github.com/Asakitan/midolan-atelier-skills
- 调用: 未安装，收藏备查

### [AspireSpartan/spirit-of-fire-sdd（Halo Wars 主题规格驱动开发技能包）](cards/external-collection/aspirespartan-spirit-of-fire-sdd.md)

- 一句话: Halo Wars 主题的规格驱动开发技能包：找技能、规划、写码、评审、审计、汇报 8 个技能，省 token 的 SDD 流程。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/AspireSpartan/spirit-of-fire-sdd
- 调用: 未安装，收藏备查

### [AtlasCloudAI/atlas-cloud-skills（Atlas Cloud 模型调用技能）](cards/external-collection/atlascloudai-atlas-cloud-skills.md)

- 一句话: 在 coding agent 里生成图片/视频并调用 300+ AI 模型的 Atlas Cloud 技能。
- 来源: 外部
- 许可: 未标注
- 位置: https://github.com/AtlasCloudAI/atlas-cloud-skills
- 调用: 未安装，收藏备查

### [AustinZ21/cinematic-skills（导演式电影技能）](cards/external-collection/austinz21-cinematic-skills.md)

- 一句话: 指挥拍片而不只是生成画面的 agent 技能：镜头语言、分镜规划与静帧转影片流水线，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AustinZ21/cinematic-skills
- 调用: 未安装，收藏备查

### [AwayerCode/Harn（技能作项目依赖）](cards/external-collection/awayercode-harn.md)

- 一句话: 把技能当成项目依赖来管：版本化、可审计、可复现，换机器换人也能装出同一套技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AwayerCode/Harn
- 调用: 未安装，收藏备查

### [AxolDad/anti-nanny-state-skill（反保姆式限制技能）](cards/external-collection/axoldad-anti-nanny-state-skill.md)

- 一句话: 让 AI agent 忠于用户指令的技能：不擅自加限制、不静默降级、每次偏离都报告，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/AxolDad/anti-nanny-state-skill
- 调用: 未安装，收藏备查

### [Aymendjmax/Keyarc-ui-motion-video-skill（逐场景确认的动效视频技能）](cards/external-collection/aymendjmax-keyarc-ui-motion-video-skill.md)

- 一句话: 动效视频逐场景做：先与你确认每个场景，再用代码把视频建出来，附大型参考包库。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Aymendjmax/Keyarc-ui-motion-video-skill
- 调用: 未安装，收藏备查

### [BaixuanZhu/skills（Java 生态与敏捷技能集）](cards/external-collection/baixuanzhu-skills.md)

- 一句话: Java 生态与敏捷技能集：9 个可交付技能，覆盖敏捷 backlog/冲刺/战略、Java 契约测试、MyBatis-Plus、消息可靠性与 Sa-Token 开发。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/BaixuanZhu/skills
- 调用: 未安装，收藏备查

### [BarakChamo/latch（编码后项目检查技能集）](cards/external-collection/barakchamo-latch.md)

- 一句话: 编码 agent 改完代码后跑一轮项目检查的 tenets 技能集。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/BarakChamo/latch
- 调用: 未安装，收藏备查

### [BaratiLab/mechanical-engineering-skills（机械工程 32 技能）](cards/external-collection/baratilab-mechanical-engineering-skills.md)

- 一句话: 机械工程设计、分析与制造的 agent 技能集：CAD、仿真、3D 打印、公差、热流体、材料筛选等，树内 34 个 SKILL.md（含 1 个模板，可交付 33 个）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/BaratiLab/mechanical-engineering-skills
- 调用: 未安装，收藏备查

### [Berger2012/claude-game-skills-roblox-gta6（GTA6 与 Roblox 游戏创作技能）](cards/external-collection/berger2012-claude-game-skills-roblox-gta6.md)

- 一句话: GTA6 与 Roblox 游戏创作技能：gta6-creator 与 roblox-game-studio 两个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Berger2012/claude-game-skills-roblox-gta6
- 调用: 未安装，收藏备查

### [Bes-js/Buttonkite（前端设计构建评审技能）](cards/external-collection/bes-js-buttonkite.md)

- 一句话: 给编码 agent 的前端技能：设计、构建、评审与性能分析，本地检索 80 种风格、200 条产品规则与 150 个调色板，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Bes-js/Buttonkite
- 调用: 未安装，收藏备查

### [Blakeem/aipromptguide-workflows（AI Prompt Guide 工作流技能）](cards/external-collection/blakeem-aipromptguide-workflows.md)

- 一句话: AI Prompt Guide 的 Claude Code 插件工作流 8 个：头脑风暴、调试、决策、开发、文档、增强、调查与打磨。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Blakeem/aipromptguide-workflows
- 调用: 未安装，收藏备查

### [BofAI/skills（Bank of AI 技能集，含 x402-payment）](cards/external-collection/bofai-skills.md)

- 一句话: Bank of AI 的技能合集仓（TRON 生态为主）；其中的 x402-payment 技能让 agent 用 USDT/USDD/USDC 经 x402 协议为付费 API 付款（带 --dry-run 与单笔上限）。
- 来源: 外部（其中 x402-payment 已安装本地）
- 许可: MIT
- 位置: https://github.com/BofAI/skills（x402-payment 本地安装：~/workspace/custom-skills/local-x402-payment/）
- 调用: 未启用付款通道，收藏备查

### [Butter-Creatives/wrap-anything（任意数据转 Wrapped 式年终回顾视频）](cards/external-collection/butter-creatives-wrap-anything.md)

- 一句话: 把任意数据做成 Wrapped 风格的年终回顾视频的 agent 技能，适配 Claude Code、Codex、Cursor，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Butter-Creatives/wrap-anything
- 调用: 未安装，收藏备查

### [BwL1289/ai-vc-skills（VC 融资准备技能集）](cards/external-collection/bwl1289-ai-vc-skills.md)

- 一句话: 帮创业者准备 VC 融资的技能集：股权数学、融资额校验、对 pitch 与 deck 论断的对抗评审。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/BwL1289/ai-vc-skills
- 调用: 未安装，收藏备查

### [CTO-DRS/design-arsenal（设计武器库）](cards/external-collection/cto-drs-design-arsenal.md)

- 一句话: 设计武器库单技能：根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/CTO-DRS/design-arsenal
- 调用: 未安装，收藏备查

### [CaoGongce02/insight-research-skills（科研七技能）](cards/external-collection/caogongce02-insight-research-skills.md)

- 一句话: 作者用 Claude Code 和 Codex 做科研的七个 Skills（见地）。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/CaoGongce02/insight-research-skills
- 调用: 未安装，收藏备查

### [Carm1ne6/quant-strategies（量化交易手册技能集）](cards/external-collection/carm1ne6-quant-strategies.md)

- 一句话: 量化交易手册：14 套机构公开策略、10 个基于 SEC 13F 与 CFTC 数据的 bot、10 个交易台，树内 34 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Carm1ne6/quant-strategies
- 调用: 未安装，收藏备查

### [CathyErer/frog-and-toad-studio（按章节生成教学材料）](cards/external-collection/cathyerer-frog-and-toad-studio.md)

- 一句话: 给 Claude 与 Codex 的教学材料生成技能：按章节产出配套教学内容，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/CathyErer/frog-and-toad-studio
- 调用: 未安装，收藏备查

### [CedarLoom/cedarloom（Claude Code 插件技能集）](cards/external-collection/cedarloom-cedarloom.md)

- 一句话: 有计划、有评审的 agent 工作流插件技能 19 个：编排、仓库治理、技能自检与四档工作流。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/CedarLoom/cedarloom
- 调用: 未安装，收藏备查

### [ChanMeng666/archlang（平面图即代码）](cards/external-collection/chanmeng666-archlang.md)

- 一句话: 平面图即代码：AI 写 ArchLang，编译器画出精确带尺寸的平面图（SVG、DXF、PDF）并指出问题，5 个技能分置 3 处共 15 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ChanMeng666/archlang
- 调用: 未安装，收藏备查

### [ChanMeng666/chanmeng-linkedin-post（LinkedIn 与 X 发帖单技能）](cards/external-collection/chanmeng666-chanmeng-linkedin-post.md)

- 一句话: 把一个想法变成符合个人品牌调性的 LinkedIn 与 X 帖子的单技能，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ChanMeng666/chanmeng-linkedin-post
- 调用: 未安装，收藏备查

### [ChaseSunstrom/sampo（通用 agent 插件技能集）](cards/external-collection/chasesunstrom-sampo.md)

- 一句话: 通用 agent 插件技能集：头脑风暴、捕获、调试测试、设计提取、诊断等，共 24 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/ChaseSunstrom/sampo
- 调用: 未安装，收藏备查

### [Chee-0806/potato-skills（中文开发难题 Router 技能集）](cards/external-collection/chee-0806-potato-skills.md)

- 一句话: 用中文描述开发难题，Router 结合项目推荐下一步并给出可直接使用的提示词。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Chee-0806/potato-skills
- 调用: 未安装，收藏备查

### [ChefZihengChen/collage-cover-design（拼贴封面设计单技能）](cards/external-collection/chefzihengchen-collage-cover-design.md)

- 一句话: 把文章变成博物馆素材的抽象拼贴封面，或带 CJK 安全排字的标题封面，适配小红书、微信、LinkedIn、Substack 等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ChefZihengChen/collage-cover-design
- 调用: 未安装，收藏备查

### [Chrixtia/open-mograph（开源动效图形技能集）](cards/external-collection/chrixtia-open-mograph.md)

- 一句话: 开源动效图形技能：做流畅、可交付生产的动画。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Chrixtia/open-mograph
- 调用: 未安装，收藏备查

### [ChromeDevTools/chrome-devtools-mcp（Chrome DevTools 浏览器调试技能）](cards/external-collection/chromedevtools-chrome-devtools-mcp.md)

- 一句话: Google Chrome 团队出品的浏览器调试 MCP：让 coding agent 驱动真实 Chrome 窗口，看控制台、网络请求与截图，附 8 个调试技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/ChromeDevTools/chrome-devtools-mcp
- 调用: 未安装，收藏备查

### [CodandoTV/awesome-ai-coding-assistants-playbook（AI 编码助手配置清单）](cards/external-collection/codandotv-awesome-ai-coding-assistants-playbook.md)

- 一句话: 清单型 playbook：集中索引各 AI 编码助手的 skills、指令、提示词、agents、规则与 SDD 工具配置参考，树内另有 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（仓库未声明许可）
- 位置: https://github.com/CodandoTV/awesome-ai-coding-assistants-playbook
- 调用: 未安装，收藏备查

### [Codewithaiyan/reforge-mcp（代码库分析 MCP 技能）](cards/external-collection/codewithaiyan-reforge-mcp.md)

- 一句话: 把代码库分析做成 Claude Code 的 MCP 工具：扫描、风险打分、打补丁，并明说哪些读不到，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Codewithaiyan/reforge-mcp
- 调用: 未安装，收藏备查

### [ComposioHQ/awesome-claude-skills（巨型技能汇编）](cards/external-collection/composiohq-awesome-claude-skills.md)

- 一句话: 号称清单、实际把 864 个 SKILL.md 本体汇编进仓的巨型合集，默认分支是 master。
- 来源: 外部
- 许可: 见上游（API 未标注 SPDX；内含各技能许可不一）
- 位置: https://github.com/ComposioHQ/awesome-claude-skills
- 调用: 未安装，收藏备查

### [Correr-Zhou/code2image-master（想法转可编辑 artwork 技能）](cards/external-collection/correr-zhou-code2image-master.md)

- 一句话: 打包成 Skill 的工具箱：让编码 agent 把想法转成高质量、可编辑的 artwork，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/Correr-Zhou/code2image-master
- 调用: 未安装，收藏备查

### [Cotal-AI/Cotal（Agent 协同开放标准）](cards/external-collection/cotal-ai-cotal.md)

- 一句话: 面向 agent 协同的开放标准与技能包，7 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/Cotal-AI/Cotal
- 调用: 未安装，收藏备查

### [CraftOS-dev/Agent-App（人机共建 Agent App 技能集）](cards/external-collection/craftos-dev-agent-app.md)

- 一句话: 人和 agent 一起建造、演进、运营 agent 应用的工作区产品，附 connect / creator / importer / modify / operator / walk-verify 六技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/CraftOS-dev/Agent-App
- 调用: 未安装，收藏备查

### [Cratis/AI（Cratis 生态事件溯源与 CQRS 技能集）](cards/external-collection/cratis-ai.md)

- 一句话: Cratis 生态的免费 AI 技能、规则与 agent 指引：用事件溯源与 CQRS 建应用，共 181 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Cratis/AI
- 调用: 未安装，收藏备查

### [Cumplida/skills-fiscales-mx（墨西哥税法技能）](cards/external-collection/cumplida-skills-fiscales-mx.md)

- 一句话: 墨西哥税法技能 4 个：查税法、算税务期限、解释 CFDI 发票、核查供应商 69-B 黑名单。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Cumplida/skills-fiscales-mx
- 调用: 未安装，收藏备查

### [D0shi-Eng/AI-Engineering-Skills（AI 工程技能大合集）](cards/external-collection/d0shi-eng-ai-engineering-skills.md)

- 一句话: 300 个经评估的 Agent 技能，覆盖软件、AI/LLM、agent 等 15 个工程领域，共 300 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/D0shi-Eng/AI-Engineering-Skills
- 调用: 未安装，收藏备查

### [DanisFabric/pixel-city-atlas（像素城市图鉴单技能）](cards/external-collection/danisfabric-pixel-city-atlas.md)

- 一句话: 把真实地点做成可交互的等距像素城市，可跟随通勤者在黄昏城市里移动。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DanisFabric/pixel-city-atlas
- 调用: 未安装，收藏备查

### [Dankosik/cargo-modernize（Rust 版本现代化技能）](cards/external-collection/dankosik-cargo-modernize.md)

- 一句话: 版本精确的 Rust 现代化知识目录加只读工作区扫描器（覆盖 Rust 1.64–1.100），核心技能 rust-modern-guidelines，树内共 10 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/Dankosik/cargo-modernize
- 调用: 未安装，收藏备查

### [DannyQuick/kiko-public-skills（创作者营销技能）](cards/external-collection/dannyquick-kiko-public-skills.md)

- 一句话: 创作者营销与增长技能 10 个：钩子分析、赞助定价、创作者背调、投稿审核、内容排期与简报撰写。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DannyQuick/kiko-public-skills
- 调用: 未安装，收藏备查

### [DanteboIz420/immersive-section-skill（参考图转 3D 滚动网页区块单技能）](cards/external-collection/danteboiz420-immersive-section-skill.md)

- 一句话: 一张参考图加一个粗糙想法，转成 3D、滚动驱动的网站区块，1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/DanteboIz420/immersive-section-skill
- 调用: 未安装，收藏备查

### [DattaDhebe/ape（Agent 提示工程单技能）](cards/external-collection/dattadhebe-ape.md)

- 一句话: APE（Agent Prompt Engineer）：一次配好编码 agent、用大白话提改动、按正确结果计量 token 成本，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DattaDhebe/ape
- 调用: 未安装，收藏备查

### [DeadInternetStudios/100x-engineer-skill（100x 工程师技能）](cards/external-collection/deadinternetstudios-100x-engineer-skill.md)

- 一句话: 100x 工程师技能：前 Cursor 工程师出品，把提示词变成形式化验证的生产级代码，13 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DeadInternetStudios/100x-engineer-skill
- 调用: 未安装，收藏备查

### [DeadInternetStudios/unslop-godot（Godot 4 修复单技能）](cards/external-collection/deadinternetstudios-unslop-godot.md)

- 一句话: 找 Godot 4 里坏掉的 GDScript 与场景连接，先在游戏副本里测修复再落地的单技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DeadInternetStudios/unslop-godot
- 调用: 未安装，收藏备查

### [DeadInternetStudios/wet-pixels（像素画动态光照单技能）](cards/external-collection/deadinternetstudios-wet-pixels.md)

- 一句话: 像素画加实时 3D 动态光照，面向任意游戏引擎的 Agent 技能与 Python 工具包。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DeadInternetStudios/wet-pixels
- 调用: 未安装，收藏备查

### [DietrichGebert/ponytail（懒人程序员思维技能）](cards/external-collection/dietrichgebert-ponytail.md)

- 一句话: 让 AI agent「像最懒的老程序员一样思考」——review/audit/debt/gain 四件套加主技能，共 13 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DietrichGebert/ponytail
- 调用: 未安装，收藏备查

### [DojoCodingLabs/remotion-superpowers（Remotion 全套视频制作技能）](cards/external-collection/dojocodinglabs-remotion-superpowers.md)

- 一句话: Remotion 全套视频制作技能：AI 配音、音乐、素材、图/视频生成、TikTok 字幕、转场与 AI 审片循环，共 15 个技能，另附 5 个 MCP 服务器。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DojoCodingLabs/remotion-superpowers
- 调用: 未安装，收藏备查

### [Donchitos/Claude-Code-Game-Studios（游戏开发工作室技能集）](cards/external-collection/donchitos-claude-code-game-studios.md)

- 一句话: 把 Claude Code 变成一间完整的游戏开发工作室：自称 49 个 AI agent、72 个工作流技能，按真实工作室层级协调，从点子到上线。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Donchitos/Claude-Code-Game-Studios
- 调用: 未安装，收藏备查

### [DozenTwelve/Papermorph（书转动画互动网页技能）](cards/external-collection/dozentwelve-papermorph.md)

- 一句话: 把一本书变成带动画、旁白、可交互的网页体验的 AI 技能，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DozenTwelve/Papermorph
- 调用: 未安装，收藏备查

### [DrCintas/quantum-safe（后量子密码迁移单技能）](cards/external-collection/drcintas-quantum-safe.md)

- 一句话: 把代码库迁到后量子密码学的单技能：审计 RSA/ECDSA 等量子脆弱算法、建密码清单（CBOM）、按混合 ML-KEM/ML-DSA 方案开 PR，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DrCintas/quantum-safe
- 调用: 未安装，收藏备查

### [DrHazemAli/well-architected（关键业务软件架构框架技能集）](cards/external-collection/drhazemali-well-architected.md)

- 一句话: 面向关键业务软件的完整架构框架：原则、参考、决策记录、SLI 与错误预算、确定性检查、工具、护栏与 CLI，覆盖设计、验证与运营，树内 144 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DrHazemAli/well-architected
- 调用: 未安装，收藏备查

### [DsokeyyV/web-vuln-skills（Web 漏洞利用参考单技能）](cards/external-collection/dsokeyyv-web-vuln-skills.md)

- 一句话: 完整的 Web 渗透参考：21 类漏洞、利用链、WAF/过滤绕过、payload 与检查清单，附 AI-agent 技能文件，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/DsokeyyV/web-vuln-skills
- 调用: 未安装，收藏备查

### [EJRyan89/coding-agent-skills（可移植编码 agent 技能）](cards/external-collection/ejryan89-coding-agent-skills.md)

- 一句话: 横跨 Claude Code / Codex / Copilot CLI 的可移植技能——审配置、审技能、清仓库、审 PR、管记忆，15 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/EJRyan89/coding-agent-skills
- 调用: 未安装，收藏备查

### [EL4CTEO/blender-skills（Blender 5.3 专业工作流技能）](cards/external-collection/el4cteo-blender-skills.md)

- 一句话: Blender 5.3 专业工作流技能 28 个：建模、UV、PBR、绑定、动画、渲染、几何节点与导出全覆盖。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/EL4CTEO/blender-skills
- 调用: 未安装，收藏备查

### [EL4CTEO/fast-anything（只重写慢的那 5%）](cards/external-collection/el4cteo-fast-anything.md)

- 一句话: 别整仓重写 Rust：先 profile 找到慢的 5% 热点函数，移植它，再证明行为一致。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/EL4CTEO/fast-anything
- 调用: 未安装，收藏备查

### [EbrahimAbdelwahed/cold-email-skill（个性化 cold email 技能）](cards/external-collection/ebrahimabdelwahed-cold-email-skill.md)

- 一句话: 写让人真正回复的 cold email：定目标、挖背景、起草、过质检、经你点头才发，再安排跟进。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/EbrahimAbdelwahed/cold-email-skill
- 调用: 未安装，收藏备查

### [EddizEge/photoskin（3D 模型代码皮肤单技能）](cards/external-collection/eddizege-photoskin.md)

- 一句话: 不用图片文件、纯用代码给普通 3D 模型生成写实表面（three.js，实验性）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/EddizEge/photoskin
- 调用: 未安装，收藏备查

### [Egonex-AI/Understand-Anything（代码知识图谱理解技能）](cards/external-collection/egonex-ai-understand-anything.md)

- 一句话: 把任何代码变成可探索、可搜索的交互式知识图谱——「Graphs that teach > graphs that impress」，9 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Egonex-AI/Understand-Anything
- 调用: 未安装，收藏备查

### [Ekko237/award-polish（网站与界面打磨技能）](cards/external-collection/ekko237-award-polish.md)

- 一句话: 给 agent 的网站、Web 应用与 App 界面打磨技能：按获奖级标准逐项抛光，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ekko237/award-polish
- 调用: 未安装，收藏备查

### [Ekko237/copy-studio（分阶段营销文案流水线）](cards/external-collection/ekko237-copy-studio.md)

- 一句话: 给 Claude Code / Codex 的分阶段营销文案流水线技能：按阶段走完定位、起草、打磨，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ekko237/copy-studio
- 调用: 未安装，收藏备查

### [Ekko237/imagegen-swarm（并行调用各家出图额度）](cards/external-collection/ekko237-imagegen-swarm.md)

- 一句话: 把你已经付费的各家 AI 出图额度一次性并行用起来：一个提示多家同时出图，再挑最好的，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ekko237/imagegen-swarm
- 调用: 未安装，收藏备查

### [Eliot5566/paper-radar（每日 arXiv 论文雷达）](cards/external-collection/eliot5566-paper-radar.md)

- 一句话: 每日论文雷达：读 arXiv 新论文、按大白话兴趣筛选并说明理由，附 MCP 服务器与 Claude Code/Codex 技能，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Eliot5566/paper-radar
- 调用: 未安装，收藏备查

### [EminBudak/launch-film（产品启动视频技能）](cards/external-collection/eminbudak-launch-film.md)

- 一句话: 从网站或 App Store 页面做一条启动视频：用产品真实的 logo、配色、字体与界面截图，本地渲染，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/EminBudak/launch-film
- 调用: 未安装，收藏备查

### [EnesKeremAYDIN/SeniorMode（真实世界工程知识单技能）](cards/external-collection/eneskeremaydin-seniormode.md)

- 一句话: 给 AI 编码 agent 补真实世界工程知识的单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/EnesKeremAYDIN/SeniorMode
- 调用: 未安装，收藏备查

### [Fallen-leaves089/project-health（企业项目健康审计技能）](cards/external-collection/fallen-leaves089-project-health.md)

- 一句话: 面向企业项目建设与日常维护的技能：证据驱动的审计与交付验收，P0–P3 分级证据、真实回归，单技能。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Fallen-leaves089/project-health
- 调用: 未安装，收藏备查

### [Fandhe-AI/agent-cli-skills（Agent CLI 技能集）](cards/external-collection/fandhe-ai-agent-cli-skills.md)

- 一句话: 仓库简介为空的 Agent CLI 相关技能集，树内含多个主流 Agent CLI 的技能。
- 来源: 外部
- 许可: 未标注
- 位置: https://github.com/Fandhe-AI/agent-cli-skills
- 调用: 未安装，收藏备查

### [Fangx-AI/awesome-xiaodou（小豆皇帝模拟器技能）](cards/external-collection/fangx-ai-awesome-xiaodou.md)

- 一句话: 豆包旗下小豆 App 的三省六部技能：减肥、健身、学英语等 30 个生活计划，发一条消息先排首周，共 2 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Fangx-AI/awesome-xiaodou
- 调用: 未安装，收藏备查

### [FindDataTechnology/fd-caas（需求转传播物技能集）](cards/external-collection/finddatatechnology-fd-caas.md)

- 一句话: 把需求变成看得见听得见的东西（视频、文章、图表、文档、语音）的服务型技能集。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/FindDataTechnology/fd-caas
- 调用: 未安装，收藏备查

### [Fusengine/claude-plugins（认知自动化插件技能集）](cards/external-collection/fusengine-claude-plugins.md)

- 一句话: 以认知自动化与协作 agent 系统重定义开发的 Claude 插件集，树内 256 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Fusengine/claude-plugins
- 调用: 未安装，收藏备查

### [Ganesh-Dark/ai-coding-agent-skills（编码 agent 实用技能集）](cards/external-collection/ganesh-dark-ai-coding-agent-skills.md)

- 一句话: 给编码 agent 的实用技能集：防 token 浪费、幽灵 API、范围蔓延、重复代码、静默错误与假测试，共 17 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ganesh-Dark/ai-coding-agent-skills
- 调用: 未安装，收藏备查

### [GangJaeYu/harness_loop_full_korean（韩语 agent 开发循环）](cards/external-collection/gangjaeyu-harness-loop-full-korean.md)

- 一句话: 韩语 Claude Code / Codex agent 技能插件：想法→PRD→设计→任务→验证 harness→自主开发循环，13 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/GangJaeYu/harness_loop_full_korean
- 调用: 未安装，收藏备查

### [GauravAlbal/agent-skills（日常开发技能集）](cards/external-collection/gauravalbal-agent-skills.md)

- 一句话: 日常开发技能集 7 个：清房间、代码评审、收尾、定范围、简化与核查。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/GauravAlbal/agent-skills
- 调用: 未安装，收藏备查

### [Gentleman-Programming/gentle-ai（编码 agent 配置与技能集）](cards/external-collection/gentleman-programming-gentle-ai.md)

- 一句话: 配置你已在用的编码 agent（Claude Code、Cursor、OpenCode、Codex、Pi 等）：持久记忆、精选技能、MCP 服务器与人设，附技能集。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Gentleman-Programming/gentle-ai
- 调用: 未安装，收藏备查

### [Gentleman-Programming/gentle-shell（Pi 原生并行开发工作台技能）](cards/external-collection/gentleman-programming-gentle-shell.md)

- 一句话: Pi 原生的 AI 辅助开发工作台技能：并行编码 agent、实时任务、Git diff 回顾，15 个技能覆盖分支、PR、评审与文档。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Gentleman-Programming/gentle-shell
- 调用: 未安装，收藏备查

### [GoogleChrome/modern-web-guidance-src（现代 Web 开发指南技能）](cards/external-collection/googlechrome-modern-web-guidance-src.md)

- 一句话: Google Chrome 官方的现代 Web 开发指南：让编码 Agent 跟上最新 Web 平台最佳实践——View Transitions、容器查询、Popover API、scheduler.yield 等约 250 项特性，可交付技能 2 个。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/GoogleChrome/modern-web-guidance-src
- 调用: 未安装，收藏备查

### [GoogleChrome/modern-web-guidance（Chrome 扩展与现代 Web 指南技能）](cards/external-collection/googlechrome-modern-web-guidance.md)

- 一句话: Google Chrome 官方的现代 Web 开发指南技能：让编码 Agent 跟上最新 Web 平台最佳实践，另附 Chrome 扩展开发技能，共 2 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/GoogleChrome/modern-web-guidance
- 调用: 未安装，收藏备查

### [GoogleCloudPlatform/knowledge-compiler（跨会话本地记忆编译器）](cards/external-collection/googlecloudplatform-knowledge-compiler.md)

- 一句话: 给 AI 编码 agent 的持久本地记忆：把会议、PDF、文档与聊天编译成 OKF v0.3 Markdown wiki 与 3D WebGL 知识图谱，共 10 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/GoogleCloudPlatform/knowledge-compiler
- 调用: 未安装，收藏备查

### [Harrypatria/senior-fde（可追溯规格工程技能集）](cards/external-collection/harrypatria-senior-fde.md)

- 一句话: 阻止编码 agent 幻觉式提前写码：以 BRD/SRD/UML 可追溯规格与受治理的 ERP 回写约束 MVP，树内 15 个 SKILL.md（简介自述 11 个）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Harrypatria/senior-fde
- 调用: 未安装，收藏备查

### [Hasan-Laraib/Mirofy（带出处引用的仓库结构图）](cards/external-collection/hasan-laraib-mirofy.md)

- 一句话: 仓库结构图每条边都标注来源文件、行号与提交，读不了的文件逐个点名；六语言、零依赖、单个自包含 HTML。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Hasan-Laraib/Mirofy
- 调用: 未安装，收藏备查

### [Hash-7777/Opus-5.6_blender_motion_graphics_skill（一句话出 Blender 3D 动效视频）](cards/external-collection/hash-7777-opus-5.6_blender_motion_graphics_skill.md)

- 一句话: 文字进、影片出：一句话在 Blender 里生成 3D 动态图形视频的开源 agent 技能，根目录 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Hash-7777/Opus-5.6_blender_motion_graphics_skill
- 调用: 未安装，收藏备查

### [HeavenFYouMissed/nock3d（AI 编码 Agent 的 3D 引擎单技能）](cards/external-collection/heavenfyoumissed-nock3d.md)

- 一句话: 开源 3D 引擎：告诉 Claude Code、Codex 或 Cursor 想要什么，Agent 逐部件以可读代码建模游戏资产、3D 零件、汽车、房屋乃至整个 3D 世界，可导出 GLB 到 Blender、three.js 或游戏引擎。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/HeavenFYouMissed/nock3d
- 调用: 未安装，收藏备查

### [HelloYeew/dotnet-skill（个人 C#/.NET 偏好技能）](cards/external-collection/helloyeew-dotnet-skill.md)

- 一句话: 作者个人的 C# 代码风格与 .NET 偏好技能：常用库与 Sakura Framework 用法指南，单技能。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/HelloYeew/dotnet-skill
- 调用: 未安装，收藏备查

### [HeyChengC/vibe-knowledge-film（抖音风 Vibe 知识短片技能）](cards/external-collection/heychengc-vibe-knowledge-film.md)

- 一句话: 抖音爆款 Vibe 知识大赏知识短片 skill：拆爆款视频、复刻画风、排导演分镜表、自动配音效，一键出片，根目录 1 个 SKILL.md。
- 来源: 外部（本地已安装同源技能）
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/HeyChengC/vibe-knowledge-film（本地安装：~/workspace/custom-skills/local-vibe-knowledge/）
- 调用: 未安装，收藏备查

### [Heyvhuang/copybook-skills（编码 Agent 提示与规则插件）](cards/external-collection/heyvhuang-copybook-skills.md)

- 一句话: 给编码 agent 的 prompts、规则与技能，一个插件装进 Claude Code 与 Codex，树内 78 个 SKILL.md 含中英与多位置复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Heyvhuang/copybook-skills
- 调用: 未安装，收藏备查

### [Horace-Maxwell/factpack（个人每日新闻简报助手）](cards/external-collection/horace-maxwell-factpack.md)

- 一句话: 个人每日新闻简报助手：通宵读 400+ 来源，早上发一条带链接、经过核查的短简报，自托管，1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/Horace-Maxwell/factpack
- 调用: 未安装，收藏备查

### [HsuanYuLee/polaris（Claude Code 工作区模板技能）](cards/external-collection/hsuanyulee-polaris.md)

- 一句话: 带 AI 技能的 Claude Code 工作区模板：JIRA、PR、代码评审、估算等 16 个技能，覆盖从需求到交付的工程流程。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/HsuanYuLee/polaris
- 调用: 未安装，收藏备查

### [HuaHua-Technophile/qoder-task-manager（Qoder 任务管理技能）](cards/external-collection/huahua-technophile-qoder-task-manager.md)

- 一句话: 给 agent 的 Qoder 任务管理技能：按完整 transcript 重命名任务、在工作区间移动、创建/重定向/删除工作区、备份与回滚，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/HuaHua-Technophile/qoder-task-manager
- 调用: 未安装，收藏备查

### [Hutchy147/AllForOne（AllForOne 技能合集）](cards/external-collection/hutchy147-allforone.md)

- 一句话: AllForOne 技能合集：Claude Code 用的技能、插件、MCP 与工具，西英双语，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Hutchy147/AllForOne
- 调用: 未安装，收藏备查

### [Illyism/seo-skills（开源 SEO 技能集）](cards/external-collection/illyism-seo-skills.md)

- 一句话: 给 Claude Code、Cursor、Codex 等 AI agent 的开源 SEO 技能：作者自营站点的 12 套 SKILL.md 工作流，树内 30 个 SKILL.md（含多 harness 复本）。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/Illyism/seo-skills
- 调用: 未安装，收藏备查

### [Intelfy-Co/virality-skills（游戏点击率技能）](cards/external-collection/intelfy-co-virality-skills.md)

- 一句话: 做让人想点开的游戏的 agent 技能，基于 Intelfy 免费游戏数据 API，首批面向 Roblox 缩略图与图标，4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Intelfy-Co/virality-skills
- 调用: 未安装，收藏备查

### [ItIsCuthNotCup/bloodbag（Blood 语言默认配置单技能）](cards/external-collection/itiscuthnotcup-bloodbag.md)

- 一句话: 把编码 Agent 配置为默认使用 Blood 语言及经 SHA-256 校验的 Blood CLI 工具。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/ItIsCuthNotCup/bloodbag
- 调用: 未安装，收藏备查

### [JDhruv14/line-art-animation（线条动画技能）](cards/external-collection/jdhruv14-line-art-animation.md)

- 一句话: 让 agent 画会走路、会互动的墨水线条动画：一致风格的线条人物、昼夜循环场景，输出可交互 SVG。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/JDhruv14/line-art-animation
- 调用: 未安装，收藏备查

### [JLSteenwyk/iris（科学可视化技能集）](cards/external-collection/jlsteenwyk-iris.md)

- 一句话: 科学绘图、插图、图文摘要与无障碍图表的开源技能集（Iris）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/JLSteenwyk/iris
- 调用: 未安装，收藏备查

### [JSONbored/awesome-Muse（HeyClaude 技能注册表清单）](cards/external-collection/jsonbored-awesome-Muse.md)

- 一句话: 清单型合集：HeyClaude 策展注册表，收录 Claude 与 AI 工作流的 agent、MCP 服务器等资产，仓内无可交付技能本体。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/JSONbored/awesome-Muse
- 调用: 未安装，收藏备查

### [Jakeschincariol/card-skill（宝可梦卡牌抢购 11 技能）](cards/external-collection/jakeschincariol-card-skill.md)

- 一句话: 11 个找最稀有宝可梦卡牌的 Claude 技能：盯发售、查库存、发售秒下单、峰值转卖，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jakeschincariol/card-skill
- 调用: 未安装，收藏备查

### [Jakeschincariol/day-trader-skill（日内交易 11 技能）](cards/external-collection/jakeschincariol-day-trader-skill.md)

- 一句话: 11 个日内交易技能：扫描大量图表、盯突发新闻、掐进出场时机、事前复盘每一次结果再动真钱。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jakeschincariol/day-trader-skill
- 调用: 未安装，收藏备查

### [Jakeschincariol/founder-skill（创业者开局验证 11 技能）](cards/external-collection/jakeschincariol-founder-skill.md)

- 一句话: 上线前先验证生意的 11 个免费 Claude 技能：受 Hormozi、Thiel、Jobs 启发的董事会、品牌、CFO、竞品、定价与发布。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jakeschincariol/founder-skill
- 调用: 未安装，收藏备查

### [Jakeschincariol/instagram-agent-skill（13 个 Instagram 运营技能）](cards/external-collection/jakeschincariol-instagram-agent-skill.md)

- 一句话: 13 个跑 Instagram 账号的 Claude 技能：按 26 条打分钩子公式写 Reels、病毒研究、标题校对、轮播图、评论转私信与人味改写，共 13 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jakeschincariol/instagram-agent-skill
- 调用: 未安装，收藏备查

### [Jakeschincariol/linkedin-agent-skill（LinkedIn 运营 11 技能）](cards/external-collection/jakeschincariol-linkedin-agent-skill.md)

- 一句话: 11 个跑 LinkedIn 账号的 Claude 技能：按 21 条钩子公式写帖子、写评论、回私信、做轮播图、评个人主页、排周计划，还有去 AI 味的人味改写，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jakeschincariol/linkedin-agent-skill
- 调用: 未安装，收藏备查

### [Jakeschincariol/replica-skill（复刻任意应用的 11 个技能）](cards/external-collection/jakeschincariol-replica-skill.md)

- 一句话: 11 个复刻任意应用的 Claude 技能：侦察、设计、后端、架构、构建、部署、上线、差异比对、品牌与创业复盘，走完从看到到上线。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jakeschincariol/replica-skill
- 调用: 未安装，收藏备查

### [Jakeschincariol/wrapped-skill（Claude 年度回顾技能集）](cards/external-collection/jakeschincariol-wrapped-skill.md)

- 一句话: Claude Wrapped：把你一整年的 Claude 聊天做成一个故事——热门话题、高峰时段、提示词双胞胎、人格画像，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jakeschincariol/wrapped-skill
- 调用: 未安装，收藏备查

### [Jaksenc/icon-design（图标设计单技能）](cards/external-collection/jaksenc-icon-design.md)

- 一句话: 一个图标技能适配 Claude Code、Codex 与 Cursor：匹配你 App 现有的图标，或从零画一整套利落的新图标，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jaksenc/icon-design
- 调用: 未安装，收藏备查

### [JamesDimachkie/make-the-film（短片制作单技能）](cards/external-collection/jamesdimachkie-make-the-film.md)

- 一句话: 让编码 agent 按一份开放简报做画面与声音同步的短片与动态作品的单技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/JamesDimachkie/make-the-film
- 调用: 未安装，收藏备查

### [JasonColapietro/suede-creator-skills（创作者 SEO 与营销技能集）](cards/external-collection/jasoncolapietro-suede-creator-skills.md)

- 一句话: Claude Code 与 Codex 技能：简介自述 67 个开源 agent 技能（SEO、AI 搜索 GEO/AEO、营销、AI 代码评审等），树内 84 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/JasonColapietro/suede-creator-skills
- 调用: 未安装，收藏备查

### [JasonHMY/personal-finance-visualizer（本地交互式财务报告）](cards/external-collection/jasonhmy-personal-finance-visualizer.md)

- 一句话: 让 agent 把财务数据做成本地交互式报告：圆形图、交易钻取，中英双语，记忆优先处理。
- 来源: 外部
- 许可: MIT-0
- 位置: https://github.com/JasonHMY/personal-finance-visualizer
- 调用: 未安装，收藏备查

### [Jeffallan/claude-skills（全栈开发者 67 技能）](cards/external-collection/jeffallan-claude-skills.md)

- 一句话: 67 个面向全栈开发者的专项技能：架构、API、云、数据库、调试、DevOps、Django/FastAPI 等各一岗。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jeffallan/claude-skills
- 调用: 未安装，收藏备查

### [Jesseovo/last30days-skill-cn（中文互联网研究技能）](cards/external-collection/jesseovo-last30days-skill-cn.md)

- 一句话: last30days 的中文互联网移植版：检索 8 大中文平台最近 30 天的讨论，追踪跨平台热点，生成附原始来源的报告，还带每日全网热榜，单技能。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Jesseovo/last30days-skill-cn
- 调用: 未安装，收藏备查

### [JetBrains/thinkrail（轻量 IDE 氛围编程）](cards/external-collection/jetbrains-thinkrail.md)

- 一句话: JetBrains 出品的轻量真实 IDE，用 pi 做氛围编程，IDE 会围绕使用者工作方式自我定制，12 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/JetBrains/thinkrail
- 调用: 未安装，收藏备查

### [JimLiu/baoyu-design（本地 Claude Design 技能）](cards/external-collection/jimliu-baoyu-design.md)

- 一句话: 在本地跑 Claude Design 的 agent 技能：高保真 mockup、交互原型、deck、线框图，做成自包含 HTML，不用上 claude.ai/design。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/JimLiu/baoyu-design
- 调用: 未安装，收藏备查

### [JimLiu/baoyu-skills（中文自媒体技能集）](cards/external-collection/jimliu-baoyu-skills.md)

- 一句话: 22 个中文向自媒体技能：封面图、信息图、漫画、公众号/微博/X/小红书发布、视频转写等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/JimLiu/baoyu-skills
- 调用: 未安装，收藏备查

### [JuliusBrussee/caveman（洞穴人省 token 技能）](cards/external-collection/juliusbrussee-caveman.md)

- 一句话: viral 技能：「why use many token when few token do trick」——用洞穴人说话风给 coding agent 省 65% token，28 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/JuliusBrussee/caveman
- 调用: 未安装，收藏备查

### [JuneYaooo/awesome-ai-media-skills-cn（AI 视频与自媒体技能清单（中文版））](cards/external-collection/juneyaooo-awesome-ai-media-skills-cn.md)

- 一句话: 清单型合集：AI 视频与自媒体领域的 Claude Code / OpenClaw skills、MCP 服务器与 agent 能力精选，仓内无 SKILL.md 本体。
- 来源: 外部
- 许可: 未标注
- 位置: https://github.com/JuneYaooo/awesome-ai-media-skills-cn
- 调用: 未安装，收藏备查

### [JuneYaooo/awesome-ai-media-skills（AI 媒体技能清单）](cards/external-collection/juneyaooo-awesome-ai-media-skills.md)

- 一句话: 清单型合集：精选 AI 媒体方向的 Claude Code 技能、MCP 服务器与 AI agent 清单，仓内只有清单没有 SKILL.md 本体。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/JuneYaooo/awesome-ai-media-skills
- 调用: 未安装，收藏备查

### [JuneYaooo/rea-video（视频逐镜逆向技能）](cards/external-collection/juneyaooo-rea-video.md)

- 一句话: 逆向一切视频，逐镜拆出制作方式并给出复刻方案：判断每镜是实拍、AI 生成还是代码生成，再拆字幕、剪辑与声音怎么做，单技能。
- 来源: 外部（本地已安装同源技能）
- 许可: Apache-2.0
- 位置: https://github.com/JuneYaooo/rea-video（本地安装：~/workspace/custom-skills/local-rea-video/）
- 调用: 未安装，收藏备查

### [Justin-sky/experience-engine-skill（游戏设计宪法单技能）](cards/external-collection/justin-sky-experience-engine-skill.md)

- 一句话: 源自《体验引擎》的游戏设计宪法单技能：给后游戏开发时代的 AI agent 一套设计准则，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Justin-sky/experience-engine-skill
- 调用: 未安装，收藏备查

### [Jzrmanzano/panelready（评审小组准备技能集）](cards/external-collection/jzrmanzano-panelready.md)

- 一句话: 评审小组准备技能集 6 个：从 intake 到 slides 与演练，走完一次 panel 筹备。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Jzrmanzano/panelready
- 调用: 未安装，收藏备查

### [K-Dense-AI/claude-scientific-writer（科学写作技能库）](cards/external-collection/k-dense-ai-claude-scientific-writer.md)

- 一句话: 通用科学写作技能库：文献综述、假设生成、科学写作、同行评审、信息图、科学示意图、幻灯片与海报、基金申请、临床报告等 26 个可交付技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/K-Dense-AI/claude-scientific-writer
- 调用: 未安装，收藏备查

### [K-Dense-AI/scientific-agent-skills（科学技能库）](cards/external-collection/k-dense-scientific-agent-skills.md)

- 一句话: 把 AI agent 变成科研助手的技能库，177 个 SKILL.md，是本批单库体量最大的一个。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/K-Dense-AI/scientific-agent-skills
- 调用: 未安装，收藏备查

### [KKKKhazix/agent-autoloop（命令行 Agent 后台接活跟进）](cards/external-collection/kkkkhazix-agent-autoloop.md)

- 一句话: 让命令行 Agent 在后台自己接活、自己跟进到底：平时不烦你，遇到拿不准的事才发卡片找你拍板，核心技能 1 个，另附 10 个示例配方。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/KKKKhazix/agent-autoloop
- 调用: 未安装，收藏备查

### [KKKKhazix/khazix-skills（数字生命卡兹克的 AI 技能合集）](cards/external-collection/kkkkhazix-khazix-skills.md)

- 一句话: 中文向 AI 技能合集 6 个：定目标的 leader、洁癖 neat-freak、热点分析、写作、存储分析。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/KKKKhazix/khazix-skills
- 调用: 未安装，收藏备查

### [KantoYamamoto/image-to-sf-symbol（图片转 SF Symbol 单技能）](cards/external-collection/kantoyamamoto-image-to-sf-symbol.md)

- 一句话: 把图片转成 Xcode 自定义 SF Symbol：本地 Swift 工作流，带各字重渲染预览。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/KantoYamamoto/image-to-sf-symbol
- 调用: 未安装，收藏备查

### [KehanLiu/anim-slides（幻灯片转动画 SVG 图解单技能）](cards/external-collection/kehanliu-anim-slides.md)

- 一句话: 把枯燥的幻灯片与文档变成动画的自包含 SVG 图解的单技能，适配 Claude Code、Codex、Cursor、Copilot 等 10+ agent。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/KehanLiu/anim-slides
- 调用: 未安装，收藏备查

### [Ken-Technology/ken-ai-plugin（Kenso 冷邮件与销售外联技能集）](cards/external-collection/ken-technology-ken-ai-plugin.md)

- 一句话: Kenso 冷邮件与销售外联技能与插件：campaign、回复、报告与送达率，走 Kenso MCP。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ken-Technology/ken-ai-plugin
- 调用: 未安装，收藏备查

### [Kinprove/genealogy-research-recipes（家谱研究食谱技能）](cards/external-collection/kinprove-genealogy-research-recipes.md)

- 一句话: 经事实核查的家谱研究食谱：DNA 证据与档案检索，给 agent 的家谱研究工作流。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Kinprove/genealogy-research-recipes
- 调用: 未安装，收藏备查

### [Kitful/seo-skills（SEO 文章技能集）](cards/external-collection/kitful-seo-skills.md)

- 一句话: 不显 AI 味的 SEO 文章、站内 SEO、店铺与产品营销免费技能集，22 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Kitful/seo-skills
- 调用: 未安装，收藏备查

### [Knowasiak/alumnider（大学知名校友检索单技能）](cards/external-collection/knowasiak-alumnider.md)

- 一句话: 检索全球大学知名校友的现职、资历、所在地与公开联系方式，每条带来源，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Knowasiak/alumnider
- 调用: 未安装，收藏备查

### [KnowifyLab/Understand-Anything（代码知识图谱技能集）](cards/external-collection/knowifylab-understand-anything.md)

- 一句话: 把任意代码变成可探索、搜索、提问的交互式知识图谱，含理解、对话、差异、领域、讲解、入职等 10 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/KnowifyLab/Understand-Anything
- 调用: 未安装，收藏备查

### [Krocean/PPHTML-BD（PPT 内嵌活网页单技能）](cards/external-collection/krocean-pphtml-bd.md)

- 一句话: HTML-in-PPT：让真实网页在 PowerPoint 放映时活着运行的单技能，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Krocean/PPHTML-BD
- 调用: 未安装，收藏备查

### [Kulaxyz/self-learning-skills（会话最优路径沉淀）](cards/external-collection/kulaxyz-self-learning-skills.md)

- 一句话: 自我改进技能：把会话里来之不易的「黄金路径」自动沉淀为可复用 skill，支持 Claude Code/Cursor/AGENTS.md 等 70+ agent。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Kulaxyz/self-learning-skills
- 调用: 未安装，收藏备查

### [Kuldeeep18/fullstack-audit-skill（全栈安全审计单技能）](cards/external-collection/kuldeeep18-fullstack-audit-skill.md)

- 一句话: 给 Web 应用做带证据的安全漏洞与前端 bug 审计：给出证明、严重度与修复，覆盖 React/Next.js、Node、Python、PHP、Supabase/Firebase，1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/Kuldeeep18/fullstack-audit-skill
- 调用: 未安装，收藏备查

### [KunanonJ/superstacks（24 个工程 Agent 技能）](cards/external-collection/kunanonj-superstacks.md)

- 一句话: 24 个 AI agent 技能（Claude Code / Codex / Cursor）：从项目史与创始人决策里学习、Swarm 多 agent 规划、TDD 与代码评审验证。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/KunanonJ/superstacks
- 调用: 未安装，收藏备查

### [KylonAI/self-driving-crm（自更新 CRM 技能集）](cards/external-collection/kylonai-self-driving-crm.md)

- 一句话: 自己保持最新的开源 CRM：基于 Kylon，由 agent 以 Skills 方式安装，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/KylonAI/self-driving-crm
- 调用: 未安装，收藏备查

### [LambdaTest/embody（Agent 真机沙箱技能）](cards/external-collection/lambdatest-embody.md)

- 一句话: Agent 沙箱产品附带技能：经一个 MCP 服务器给 agent 真 Mac（带 iOS 模拟器）、Linux 机器、Android 模拟器与真 iPhone/Android 手机，树内 5 个 SKILL.md 含多位置复本。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/LambdaTest/embody
- 调用: 未安装，收藏备查

### [Leeli0324/skillbridge（SKILL.md 跨 Agent 格式编译）](cards/external-collection/leeli0324-skillbridge.md)

- 一句话: 写一份技能、发到每个 agent：零依赖 CLI 把一份标准 SKILL.md 编译成 45+ AI 编码 agent 的原生格式，附损耗感知映射报告，树内附 3 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Leeli0324/skillbridge
- 调用: 未安装，收藏备查

### [LemonFace0309/charles-skills（设计手艺与剪辑技能集）](cards/external-collection/lemonface0309-charles-skills.md)

- 一句话: Claude Code 与 Codex 技能集：设计手艺、reel 剪辑、生活小工具，以及作者 reels 里的每个技能，共 29 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/LemonFace0309/charles-skills
- 调用: 未安装，收藏备查

### [Leonxlnx/cinetic（代码化电影感发布片单技能）](cards/external-collection/leonxlnx-cinetic.md)

- 一句话: 用代码做电影感产品发布片与动态设计，由 coding agent 导演，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Leonxlnx/cinetic
- 调用: 未安装，收藏备查

### [Leonxlnx/taste-skill（给 agent 审美的技能）](cards/external-collection/leonxlnx-taste-skill.md)

- 一句话: 给 coding agent 装上审美：美术指导、参考图与浏览器实机检查，替代千篇一律的 AI 网页，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Leonxlnx/taste-skill
- 调用: 未安装，收藏备查

### [Light5566/claude-lightkeeper（代码知识地图技能）](cards/external-collection/light5566-claude-lightkeeper.md)

- 一句话: Lightkeeper：给代码库维护一张活的知识地图，agent 改代码前先读、停下前更新，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Light5566/claude-lightkeeper
- 调用: 未安装，收藏备查

### [LinklyAI/best-skills（Agent 技能 Top 100 日榜）](cards/external-collection/linklyai-best-skills.md)

- 一句话: 跨平台的 Agent 技能排行榜单技能：每日更新的 Top 100 榜单（安装量、涨势、社媒热度、官方榜等），只推荐与比对、不安装，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/LinklyAI/best-skills
- 调用: 未安装，收藏备查

### [LottieFiles/motion-design-skill（LottieFiles 动态设计技能）](cards/external-collection/lottiefiles-motion-design-skill.md)

- 一句话: LottieFiles 出品的通用动态设计技能：先定意图与编排，再给时长与缓动表，把迪士尼动画原则搬到 UI 动效，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/LottieFiles/motion-design-skill
- 调用: 未安装，收藏备查

### [LuminaBench/lumina-sfx（离线音效工作室单技能）](cards/external-collection/luminabench-lumina-sfx.md)

- 一句话: 离线音效工作室单技能：给编码 agent 用的声音设计，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/LuminaBench/lumina-sfx
- 调用: 未安装，收藏备查

### [LuoJiangYong/muse-video-skill（视频创作虚拟剧组引擎）](cards/external-collection/luojiangyong-muse-video-skill.md)

- 一句话: 视频创作虚拟剧组引擎：创意 → 剧本/分镜/美术/提示词 → 模型调用指令，38 案例技法库 × 六角色协作（导演/编剧/摄影/美术/特效/声音）× 全流程质量门，产出直连下游视频模型。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/LuoJiangYong/muse-video-skill
- 调用: 未安装，收藏备查

### [Lusona/ai-skills（迭代式产品工程技能）](cards/external-collection/lusona-ai-skills.md)

- 一句话: 迭代式产品与工程技能：结果、证据、授权、TDD 与有界批量协作都写明，共 14 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Lusona/ai-skills
- 调用: 未安装，收藏备查

### [MSKazemi/reachweaver（社媒排期技能）](cards/external-collection/mskazemi-reachweaver.md)

- 一句话: Claude Code 社媒技能：证据驱动排期、审批优先发布、发布工作流与复盘分析，2 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/MSKazemi/reachweaver
- 调用: 未安装，收藏备查

### [Masriyan/Claude-Code-CyberSecurity-Skill（网络安全技能集）](cards/external-collection/masriyan-claude-code-cybersecurity-skill.md)

- 一句话: 自述 39 个 Claude Code 安全技能（22 个核心 + 17 个质量评审扩展），树内 63 个 SKILL.md 含插件复本。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill
- 调用: 未安装，收藏备查

### [Mazensf/khatat-skill（多模型分工规划单技能）](cards/external-collection/mazensf-khatat-skill.md)

- 一句话: 用 Opus 做规划、把活拆给 Haiku / Sonnet / Opus 分工执行的单技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Mazensf/khatat-skill
- 调用: 未安装，收藏备查

### [MetcalfSolutions/Satori（AI 智慧单技能）](cards/external-collection/metcalfsolutions-satori.md)

- 一句话: 给 Claude Code、Cursor、Gemini CLI、Codex 与网页聊天的智慧技能：18 种传统、本地 SQLite 记忆，同一技能多 harness 复本。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/MetcalfSolutions/Satori
- 调用: 未安装，收藏备查

### [MicTx/enterprise-frontend（企业前端扩展迁移评审单技能）](cards/external-collection/mictx-enterprise-frontend.md)

- 一句话: 参考驱动的企业前端 agent skill：在 React / Ant Design 存量代码库上做扩展、迁移与评审。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明 SPDX）
- 位置: https://github.com/MicTx/enterprise-frontend
- 调用: 未安装，收藏备查

### [Microck/ordinary-claude-skills（聚合型技能大合集）](cards/external-collection/microck-ordinary-claude-skills.md)

- 一句话: 聚合型技能大合集：skills_all/ 下 2,148 个 SKILL.md，作者自称「不起眼的」技能与资源合集。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Microck/ordinary-claude-skills
- 调用: 未安装，收藏备查

### [Miluoso/ai-growth-coach-skill（一年长出一项可验证能力单技能）](cards/external-collection/miluoso-ai-growth-coach-skill.md)

- 一句话: 用 AI 在一年内长出一项可验证能力：12 维度方法、6 模式、零依赖文献检索与 DOI 核验。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Miluoso/ai-growth-coach-skill
- 调用: 未安装，收藏备查

### [Miluoso/scene-speaking-coach（场景化英语口语陪练单技能）](cards/external-collection/miluoso-scene-speaking-coach.md)

- 一句话: 场景化英语口语陪练：五场景开局、对话内纠错、表达升级、笔记固定表达主动激活（作者称 1220 张卡）、复习日志导出。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Miluoso/scene-speaking-coach
- 调用: 未安装，收藏备查

### [Mingo07-dev/Clean_your_phone（手机清理技术员技能）](cards/external-collection/mingo07-dev-clean-your-phone.md)

- 一句话: AI 手机技术员技能：安全精简安卓手机（无需 root、可逆），并审查 iPhone 隐私设置，共 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Mingo07-dev/Clean_your_phone
- 调用: 未安装，收藏备查

### [MiniH3/video-skills（一张图做视频技能集）](cards/external-collection/minih3-video-skills.md)

- 一句话: MiniH3 视频技能集：一张照片做第一条视频，含广告钩子、产品图、分镜、复刻等 8 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/MiniH3/video-skills
- 调用: 未安装，收藏备查

### [Moh4696/cinematic-skill（纯代码叙事电影技能）](cards/external-collection/moh4696-cinematic-skill.md)

- 一句话: 用纯代码做带旁白的电影感影片的 agent 技能：一镜到底的镜头掠过照片、文档、卡片、地图与大数字，每个印章、高亮与数字都落在旁白词上，再配音效、配乐与烧录字幕。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Moh4696/cinematic-skill
- 调用: 未安装，收藏备查

### [Moh4696/inkworks-skill（工程图纸风交互式 3D 讲解页单技能）](cards/external-collection/moh4696-inkworks-skill.md)

- 一句话: 把「它如何工作」做成工程图纸风格的交互式 3D 讲解页，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Moh4696/inkworks-skill
- 调用: 未安装，收藏备查

### [Motionsites-AI/cinematic-scroll（电影感滚动网站单技能）](cards/external-collection/motionsites-ai-cinematic-scroll.md)

- 一句话: 让 Agent 建出随滚动播放的电影感网站：10 种滚动动效模式与对应构建提示词，适配 Claude Code、Codex 与 Cursor。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Motionsites-AI/cinematic-scroll
- 调用: 未安装，收藏备查

### [Motionsites-AI/claude-skill（电影感落地页技能）](cards/external-collection/motionsites-ai-claude-skill.md)

- 一句话: 免费 Claude 技能，让 Claude 做出获奖级、电影感的落地页，单技能。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Motionsites-AI/claude-skill
- 调用: 未安装，收藏备查

### [Motionsites-AI/walk-in-skill（可走入式网站单技能）](cards/external-collection/motionsites-ai-walk-in-skill.md)

- 一句话: 让 Agent 建出人能走进去的沉浸式网站，附 7 个开源参考站与构建提示词，适配 Claude Code、Codex 与 Cursor。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Motionsites-AI/walk-in-skill
- 调用: 未安装，收藏备查

### [MozartofCode/backtest-the-paper（交易论文回测技能）](cards/external-collection/mozartofcode-backtest-the-paper.md)

- 一句话: 检验交易策略论文：抽取规则并标注页码引用、回测、压力测试，输出通俗易懂的成绩单。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/MozartofCode/backtest-the-paper
- 调用: 未安装，收藏备查

### [MrPippi/MJP-Paper-Skills（Minecraft Paper 插件开发技能）](cards/external-collection/mrpippi-mjp-paper-skills.md)

- 一句话: Minecraft Paper 插件开发技能：树内 96 个 SKILL.md（Paper 1.21.11 / 26.x 插件开发，NMS 官方 Mojang 映射）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/MrPippi/MJP-Paper-Skills
- 调用: 未安装，收藏备查

### [NAJEMWEHBE/studio-skills（从纠错里攒经验的自我改进技能）](cards/external-collection/najemwehbe-studio-skills.md)

- 一句话: 给 Claude 的经验教训日志：从纠错里起草教训、经你批准、反复出现的就沉淀成规则，附直播示例，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/NAJEMWEHBE/studio-skills
- 调用: 未安装，收藏备查

### [NVIDIA/SkillEvaluator（技能质量评估框架）](cards/external-collection/nvidia-skillevaluator.md)

- 一句话: NVIDIA 出品的 AI agent 技能质量评估框架：多层质量门、语义重叠检测、合成评测集生成与实测技能对 agent 行为的影响，可交付技能 1 个。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/NVIDIA/SkillEvaluator
- 调用: 未安装，收藏备查

### [NVIDIA/SkillSpector（技能安全扫描器）](cards/external-collection/nvidia-skillspector.md)

- 一句话: NVIDIA 出品的 AI agent 技能安全扫描器：查技能里的漏洞、恶意模式与过度授权，可交付技能 1 个。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/NVIDIA/SkillSpector
- 调用: 未安装，收藏备查

### [Nanako0129/sepia（去 AI 味写作技能）](cards/external-collection/nanako0129-sepia.md)

- 一句话: 给任何兼容 Agent Skills 的 agent 用的去 AI 味写作技能：写作、审校、重构三件套，共 6 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Nanako0129/sepia
- 调用: 未安装，收藏备查

### [Neeeophytee/last-1-year（用个人记录回顾这一年）](cards/external-collection/neeeophytee-last-1-year.md)

- 一句话: 17 个 AI agent 技能，用你选定的日历、笔记、邮件、提交与对话回顾这一年，17 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Neeeophytee/last-1-year
- 调用: 未安装，收藏备查

### [NevaMind-AI/memU（跨 Agent 个人记忆）](cards/external-collection/nevamind-ai-memu.md)

- 一句话: 跨 agent 的个人记忆技能，让不同 agent 共享同一份个人记忆，1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/NevaMind-AI/memU
- 调用: 未安装，收藏备查

### [NiazMorshed2007/reanimate（动画逐帧逆向技能）](cards/external-collection/niazmorshed2007-reanimate.md)

- 一句话: 把任意动画逐帧逆向拆解，再证明复刻版的动作与原版一致，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/NiazMorshed2007/reanimate
- 调用: 未安装，收藏备查

### [NineUPFLOW/skillmesh（技能聚合大合集）](cards/external-collection/nineupflow-skillmesh.md)

- 一句话: 技能聚合大合集：树内 3,903 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/NineUPFLOW/skillmesh
- 调用: 未安装，收藏备查

### [Nisus74/humanise（保原意学声音的写作单技能）](cards/external-collection/nisus74-humanise.md)

- 一句话: AI 写作技能：保留原意并学习你的声音，跨 Claude Code、Codex、Cursor、Gemini、Copilot 与 OpenCode。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Nisus74/humanise
- 调用: 未安装，收藏备查

### [Nutlope/hallmark（反 AI 味设计技能）](cards/external-collection/nutlope-hallmark.md)

- 一句话: 让 agent 做的网页不再一眼 AI 味的反 slop 设计技能：先立硬底线，再放手做设计。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Nutlope/hallmark
- 调用: 未安装，收藏备查

### [OKHP3/skillz（OverKill Hill 技能大合集）](cards/external-collection/okhp3-skillz.md)

- 一句话: OverKill Hill 技能大合集：树内 511 个 SKILL.md（含多位置复本；BPMN 感知 Mermaid 图、LinkedIn 声音等）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/OKHP3/skillz
- 调用: 未安装，收藏备查

### [OWENWANG-GULIAI/guliai-skills（谷粒 AI 实用技能合集）](cards/external-collection/owenwang-guliai-guliai-skills.md)

- 一句话: 谷粒 AI 的实用型 agent 技能合集：内容生产、个人品牌、课程设计、社群运营与 skill 开发，含微信自动化方向技能。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/OWENWANG-GULIAI/guliai-skills
- 调用: 未安装，收藏备查

### [Ohmframe/abaqus-ai-skills（Abaqus 有限元分析技能集）](cards/external-collection/ohmframe-abaqus-ai-skills.md)

- 一句话: 给 Claude Code、Codex、Cursor、Gemini CLI 的 Abaqus 有限元技能：建模、运行、调试与后处理，Abaqus 2023 上验证过，共 7 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Ohmframe/abaqus-ai-skills
- 调用: 未安装，收藏备查

### [Oldcircle/geo-sleuth（照片定位侦探单技能）](cards/external-collection/oldcircle-geo-sleuth.md)

- 一句话: 用 OpenStreetMap 几何、高程天际线、卫星影像与街景，算出一张照片是在哪拍的，并展示推导过程。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Oldcircle/geo-sleuth
- 调用: 未安装，收藏备查

### [OneWave-AI/claude-skills（200+ 生产级技能合集）](cards/external-collection/onewave-ai-claude-skills.md)

- 一句话: 自称 200+ 生产级 Claude Code 技能的合集：销售、营销、设计、工程等方向，树内 233 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/OneWave-AI/claude-skills
- 调用: 未安装，收藏备查

### [Orchestra-Research/AI-Research-SKILLs（AI 研究与工程技能库）](cards/external-collection/orchestra-research-ai-research-skills.md)

- 一句话: 面向 AI 研究与工程的开源技能库：模型架构、分词、微调、机理可解释、数据处理、后训练等方向共 98 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Orchestra-Research/AI-Research-SKILLs
- 调用: 未安装，收藏备查

### [OstenHun/danseo（论文证据研究 CLI 技能）](cards/external-collection/ostenhun-danseo.md)

- 一句话: 本地研究证据 CLI：把论文主张连到项目决策并导出上下文，附 danseo 阅读、danseo 与 paper-to-project 3 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/OstenHun/danseo
- 调用: 未安装，收藏备查

### [OthmanAdi/planning-with-files（文件型持久规划）](cards/external-collection/othmanadi-planning-with-files.md)

- 一句话: 用文件做持久规划的单技能 —— 同一份 SKILL.md 适配 12+ harness（Claude/Cursor/Codex/Gemini 等），另带 5 语言 i18n 版。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/OthmanAdi/planning-with-files
- 调用: 未安装，收藏备查

### [Owl-Listener/designer-skills（设计师技能合集 273 技能）](cards/external-collection/owl-listener-designer-skills.md)

- 一句话: 不用写代码的设计师技能包：从用户研究、设计系统、UX 策略、UI 与交互设计，到原型测试、设计运营与视觉评审，共 273 个技能与 76 条命令，分属 5 个合集。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Owl-Listener/designer-skills
- 调用: 未安装，收藏备查

### [OyadotAI/oya-browser（浏览器控制平面技能）](cards/external-collection/oyadotai-oya-browser.md)

- 一句话: 给 AI agent 的浏览器控制平面技能：统一 API 接 Oya Cloud、Browserbase、Steel 等，带持久身份与验证码处理，22 个 SKILL.md。
- 来源: 外部
- 许可: 见上游（API 标注 NOASSERTION）
- 位置: https://github.com/OyadotAI/oya-browser
- 调用: 未安装，收藏备查

### [Panniantong/Agent-Reach（全网检索 agent 技能）](cards/external-collection/panniantong-agent-reach.md)

- 一句话: 给 AI agent 一双看遍全网的眼睛：一个 CLI 读 X、Reddit、YouTube、GitHub、Bilibili、小红书等平台，零 API 费用，附 1 个 agent-reach 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Panniantong/Agent-Reach
- 调用: 未安装，收藏备查

### [PaodingAI/skills（文档解析技能）](cards/external-collection/paodingai-skills.md)

- 一句话: 把 PDF、DOCX、PPT 等文档解析成 Markdown 的可复用技能，另含招股书审计、对话文档等文档工作流技能。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/PaodingAI/skills
- 调用: 未安装，收藏备查

### [PestoPost/claude-marketing-skills（社媒营销技能集）](cards/external-collection/pestopost-claude-marketing-skills.md)

- 一句话: 免费 Claude 社媒技能：审计、报告、去 AI 味、钩子、内容再利用、主页与内容计划。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/PestoPost/claude-marketing-skills
- 调用: 未安装，收藏备查

### [PigeonAI-Yang/ymt-ui-style-system（25 种 UI 风格系统单技能）](cards/external-collection/pigeonai-yang-ymt-ui-style-system.md)

- 一句话: 25 种现成 UI 风格（macOS、Linear、Notion、报纸、终端等）任选，做完自动检查不过关不许交，根目录单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/PigeonAI-Yang/ymt-ui-style-system
- 调用: 未安装，收藏备查

### [Platanor/hardware-compliance-handbook（欧盟硬件合规知识库技能）](cards/external-collection/platanor-hardware-compliance-handbook.md)

- 一句话: 把欧盟硬件合规法规（CRA、RED 网络安全规则、NIS2、EUCC 认证框架）做成 agent 可读的知识库技能，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Platanor/hardware-compliance-handbook
- 调用: 未安装，收藏备查

### [Pominis/pominis（互动剧集 AI 工作室）](cards/external-collection/pominis-pominis.md)

- 一句话: 开源互动剧集 AI 工作室：一句话做可玩的剧集、由观众决定走向；本仓主体是工作室产品，树内附多插件技能。
- 来源: 外部
- 许可: AGPL-3.0
- 位置: https://github.com/Pominis/pominis
- 调用: 未安装，收藏备查

### [Priyanshu-byte-coder/contributor-magnet（开源仓库贡献者磁铁 10 技能）](cards/external-collection/priyanshu-byte-coder-contributor-magnet.md)

- 一句话: 10 个 agent 技能把冷清仓库变成有人来贡献的仓库：审计评分、文档、贡献者 bot、good first issues、50+ 开源项目与规模化 PR 评审，共 10 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Priyanshu-byte-coder/contributor-magnet
- 调用: 未安装，收藏备查

### [Pythonation/saql-3d-stores（纯代码交互式 3D 商店单技能）](cards/external-collection/pythonation-saql-3d-stores.md)

- 一句话: 阿拉伯语技能：只用代码建造交互式三维商店，从 C++ 到 WebGL 2，源自 Python Arabic 系列。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Pythonation/saql-3d-stores
- 调用: 未安装，收藏备查

### [QingYunA/answer-me-with-html（用 HTML 回答难题的技能）](cards/external-collection/qingyuna-answer-me-with-html.md)

- 一句话: 把难题的答案做成自包含交互式 HTML 的 agent 技能：难问题不再只给一段文字，而是给一张能看能点的页面。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/QingYunA/answer-me-with-html
- 调用: 未安装，收藏备查

### [Richard5087/taste-atlas（审美图谱技能）](cards/external-collection/richard5087-taste-atlas.md)

- 一句话: 人类美、工艺与永恒观念的图谱：7 大支柱、21 个领域、81 个母题，以有据的跨领域桥接相连，附 4 个 taste-atlas 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Richard5087/taste-atlas
- 调用: 未安装，收藏备查

### [RinDig/icm-architect（ICM 工作区架构师单技能）](cards/external-collection/rindig-icm-architect.md)

- 一句话: 把任何流程、想法或问题设计成 ICM（可解释上下文方法论）工作区：文件夹结构即 agent 架构，或把现有文件夹重构成 ICM 结构，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/RinDig/icm-architect
- 调用: 未安装，收藏备查

### [Ryze-AI-Adgent/marketing-engineering-skills（营销工程 49 技能）](cards/external-collection/ryze-ai-adgent-marketing-engineering-skills.md)

- 一句话: 49 个免费营销技能：Google Ads、Meta Ads、SEO、AI 可见性审计，另接 Ryze 的广告 MCP。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/Ryze-AI-Adgent/marketing-engineering-skills
- 调用: 未安装，收藏备查

### [Ryze-AI-Adgent/open-seo-mcp-claude-skills（SEO 与 GEO 技能集）](cards/external-collection/ryze-ai-adgent-open-seo-mcp-claude-skills.md)

- 一句话: 免费的 SEO MCP 服务器 + 开源 SEO/GEO 技能：关键词研究、竞品缺口、外链检查、排名追踪、SEO 审计等 8 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills
- 调用: 未安装，收藏备查

### [SHARPLEE00/lookbk-skills（视频/幻灯片/图片/网页技能）](cards/external-collection/sharplee00-lookbk-skills.md)

- 一句话: 给 Claude Code、Codex、Cursor 的免费技能：做视频、幻灯片、图片和网页，7 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SHARPLEE00/lookbk-skills
- 调用: 未安装，收藏备查

### [SHU0744/ai-dev-skills（AI 开发证据型技能）](cards/external-collection/shu0744-ai-dev-skills.md)

- 一句话: AI 驱动开发技能 5 个：钉死需求文档、交叉评审、证据报告、变异探针与作弊检查。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SHU0744/ai-dev-skills
- 调用: 未安装，收藏备查

### [SPYfighting/my-academic-skills（学术研究技能）](cards/external-collection/spyfighting-my-academic-skills.md)

- 一句话: Claude Code / Codex / OpenCode 通用的学术研究技能：论文插图、PPT 绘图、装订设计投稿等，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SPYfighting/my-academic-skills
- 调用: 未安装，收藏备查

### [STARDUSTLC666/dsh-remotion（DeepSeek Harness Remotion 视频工作台）](cards/external-collection/stardustlc666-dsh-remotion.md)

- 一句话: DeepSeek Harness 的 React 视频创作工作台：默认 OP-DSH 硬件多轨导演台，内置 13 个官方 Remotion 技能，覆盖创建、字幕、渲染、Studio 预览与本地 MP4 导出。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/STARDUSTLC666/dsh-remotion
- 调用: 未安装，收藏备查

### [SVN11X/skills（SVN11X 标准技能集）](cards/external-collection/svn11x-skills.md)

- 一句话: 面向 SVN11X/standards 的 Agent 技能集：对抗测试、agent 基准、代码评审、数据保存等，共 10 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SVN11X/skills
- 调用: 未安装，收藏备查

### [SamuelZ12/research-sources（研究来源技能）](cards/external-collection/samuelz12-research-sources.md)

- 一句话: 研究来源技能：让 agent 读到网页搜索漏掉的 X、Reddit 等平台内容，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SamuelZ12/research-sources
- 调用: 未安装，收藏备查

### [SandroDuarsa/lawful-ui（让 UI 遵守法律的技能）](cards/external-collection/sandroduarsa-lawful-ui.md)

- 一句话: 让 agent 建出的 Web 与 App 界面遵守法律：合规检查做进构建流程，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SandroDuarsa/lawful-ui
- 调用: 未安装，收藏备查

### [ScrapeCreators/social-media-research-skills（社媒研究技能集）](cards/external-collection/scrapecreators-social-media-research-skills.md)

- 一句话: 社媒研究技能集：爆款帖挖掘、评论挖矿、竞品拆解、广告库拆解、创作者背调与趋势发现，共 13 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ScrapeCreators/social-media-research-skills
- 调用: 未安装，收藏备查

### [ScrapeGraphAI/just-scrape（网页抓取转结构化数据技能）](cards/external-collection/scrapegraphai-just-scrape.md)

- 一句话: 一句话把任意网址变成 Markdown、结构化 JSON、截图或链接清单的抓取技能，还带多页爬取与页面变化定时监测。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ScrapeGraphAI/just-scrape
- 调用: 未安装，收藏备查

### [SenjuWoo/Ultimate-AI-Starter-Bundle（多 Agent 一键起步包）](cards/external-collection/senjuwoo-ultimate-ai-starter-bundle.md)

- 一句话: 一个 Windows 安装器给 Claude Code / Codex / Grok / Kimi / Hermes / Antigravity 同一套技能、MCP 与项目知识；树内 95 个 SKILL.md 多为打包的第三方插件（ponytail、superpowers 等）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SenjuWoo/Ultimate-AI-Starter-Bundle
- 调用: 未安装，收藏备查

### [Serion89/gamedev（游戏手感与表现单技能）](cards/external-collection/serion89-gamedev.md)

- 一句话: 改善游戏观感、动作、音效与运行表现的 Claude Code 技能，在 Godot 与 Unity 中实测。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Serion89/gamedev
- 调用: 未安装，收藏备查

### [Servosity/msp-skills（MSP 工具技能集）](cards/external-collection/servosity-msp-skills.md)

- 一句话: 面向 MSP（托管服务商）的免费 MCP 服务器 + Claude Code 技能：PSA、RMM、备份、M365 等工具，共 104 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Servosity/msp-skills
- 调用: 未安装，收藏备查

### [Shubhamsaboo/awesome-llm-apps（LLM 应用合集附带 agent 技能）](cards/external-collection/shubhamsaboo-awesome-llm-apps.md)

- 一句话: 100+ AI Agent 与 RAG 应用合集仓，附带 agent_skills/ 目录下的 7 个 agent 技能：项目墓地、首读、范围蔓延检测、提交考古、依赖医生等。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/Shubhamsaboo/awesome-llm-apps
- 调用: 未安装，收藏备查

### [Sivan757/dsh-agent-plugins-market（DSH 技能与扩展管理器）](cards/external-collection/sivan757-dsh-agent-plugins-market.md)

- 一句话: DeepSeek Harness 的技能与扩展管理器：直接装 Claude Code / Codex / Cursor / Kimi 插件仓；树内 19 个 SKILL.md 含 2 个 e2e 测试夹具。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Sivan757/dsh-agent-plugins-market
- 调用: 未安装，收藏备查

### [SnailSploit/Claude-Red（进攻性安全技能库）](cards/external-collection/snailsploit-claude-red.md)

- 一句话: 面向 Claude 技能系统的进攻性安全技能库：按攻击面分 23 类的方法论 SKILL.md，共 79 个。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SnailSploit/Claude-Red
- 调用: 未安装，收藏备查

### [Somiona/OpenVibeModel（四边面角色建模技能集）](cards/external-collection/somiona-openvibemodel.md)

- 一句话: 配合 Blender 的四边面角色建模技能集，共 19 个：blockbench、体块雕刻、看板、身体与服装、贡献、核心、制造、硬表面、头脸、出图、Live2D、lookdev、四边面拓扑、设定图、审美与技术评审、绑定表演、教学与视觉调研。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Somiona/OpenVibeModel
- 调用: 未安装，收藏备查

### [SpeakingColors/claude-skills（Studio 87 软件构建技能集）](cards/external-collection/speakingcolors-claude-skills.md)

- 一句话: 作者为 Studio 87 软件自建的技能集：DAW 与音频制作、DJ、硬件、Linux、GitHub 与设计，共 71 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SpeakingColors/claude-skills
- 调用: 未安装，收藏备查

### [StarKnightt/world-taste（3D 世界审美单技能）](cards/external-collection/starknightt-world-taste.md)

- 一句话: 给编码 agent 的 3D 世界审美单技能：美术方向、真实参考与浏览器检查，面向 Three.js 构建。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/StarKnightt/world-taste
- 调用: 未安装，收藏备查

### [Stophyuk/solutionzip-skills（问题解决集日常技能 10 个）](cards/external-collection/stophyuk-solutionzip-skills.md)

- 一句话: 作者日常工作用的 10 个 Claude Code 技能：卡片新闻、短视频、App 体检、AI 味检查、文案校对、单机服务器等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Stophyuk/solutionzip-skills
- 调用: 未安装，收藏备查

### [SufianWajid/ai-product-skills（AI 产品构建技能集）](cards/external-collection/sufianwajid-ai-product-skills.md)

- 一句话: AI 产品构建技能集：Gemini 提示词、agent 行为变更与评估、FastAPI/ADK/LangGraph 后端、AI 代码评审，每个技能都做过有无对比测试。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SufianWajid/ai-product-skills
- 调用: 未安装，收藏备查

### [SummerRiversound/awesome-claude-harness（Claude Code 工作台市场）](cards/external-collection/summerriversound-awesome-claude-harness.md)

- 一句话: 一个市场装完 Claude Code 工作台：评审门、复盘、先展示再动手等 5 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/SummerRiversound/awesome-claude-harness
- 调用: 未安装，收藏备查

### [Sunghwan0112/spritecast（游戏精灵图生成插件）](cards/external-collection/sunghwan0112-spritecast.md)

- 一句话: Claude Code 插件：按游戏实际镜头角度、按你的美术风格画游戏精灵图——道具、八方向行走角色、坐姿角色。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Sunghwan0112/spritecast
- 调用: 未安装，收藏备查

### [SupercmoHQ/superCMO-skills（AI 营销官技能包）](cards/external-collection/supercmohq-supercmo-skills.md)

- 一句话: 把 Claude/Cursor/Codex 变成 AI CMO —— 端到端营销 campaign 技能包：UGC 视频、广告视频、产品摄影等，共 23 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/SupercmoHQ/superCMO-skills
- 调用: 未安装，收藏备查

### [TACTlancer/tact-profile（个人画像方法论单技能）](cards/external-collection/tactlancer-tact-profile.md)

- 一句话: 可复用的个人画像方法论单技能。
- 来源: 外部
- 许可: NOASSERTION
- 位置: https://github.com/TACTlancer/tact-profile
- 调用: 未安装，收藏备查

### [Tamircohen28/tamirs-superpowers（可移植 Agent 工具包）](cards/external-collection/tamircohen28-tamirs-superpowers.md)

- 一句话: 可移植 agent 工具包：自述 30 个技能、10 个专家 agent、工作树 hooks 与 MCP 桩，树内 44 个 SKILL.md（含多平台复本）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Tamircohen28/tamirs-superpowers
- 调用: 未安装，收藏备查

### [TerminallyLazy/Tree-Ring-Memory（本地优先的 Agent 记忆生命周期）](cards/external-collection/terminallylazy-tree-ring-memory.md)

- 一句话: 框架无关、本地优先的 agent 记忆生命周期：Rust CLI、SQLite/FTS 召回、遗忘、审计与整合；同一技能 2 处复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/TerminallyLazy/Tree-Ring-Memory
- 调用: 未安装，收藏备查

### [The-Web-Scraping-Insider/awesome-web-scraping-skills（网页抓取技能清单）](cards/external-collection/the-web-scraping-insider-awesome-web-scraping-skills.md)

- 一句话: 清单型合集：精选并按日自动排名的网页抓取方向 Agent Skills 清单，仓内无 SKILL.md 本体。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/The-Web-Scraping-Insider/awesome-web-scraping-skills
- 调用: 未安装，收藏备查

### [TiElixir/blender-anything（手机拍实景转 Blender 单技能）](cards/external-collection/tielixir-blender-anything.md)

- 一句话: 手机拍一个地方、按真实尺寸回到 Blender 的单技能：先测量、把猜测标注出来，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/TiElixir/blender-anything
- 调用: 未安装，收藏备查

### [Toadoum/ai-research-skill（AI 研究单技能）](cards/external-collection/toadoum-ai-research-skill.md)

- 一句话: AI 研究单技能，根目录 1 个 SKILL.md；仓库简介为空，具体功能以仓内 SKILL.md 为准。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Toadoum/ai-research-skill
- 调用: 未安装，收藏备查

### [UnderleveledBuilder/awesome-short-drama-skills（AI 短剧技能精选清单）](cards/external-collection/underleveledbuilder-awesome-short-drama-skills.md)

- 一句话: 清单型合集：AI 短剧、漫剧技能包精选，覆盖剧本、改编、分镜与 Seedance / 可灵 / MiniMax 视频提示词，仓内附 1 个找技能的技能。
- 来源: 外部
- 许可: CC0-1.0
- 位置: https://github.com/UnderleveledBuilder/awesome-short-drama-skills
- 调用: 未安装，收藏备查

### [Victris-AI/victris-arena-sdk（Victris Arena 竞技场 SDK 技能）](cards/external-collection/victris-ai-victris-arena-sdk.md)

- 一句话: Victris Arena SDK 附带的 agent 技能：起手 bot、JS/Python 模拟器、对战、赛后复盘与可靠性，共 5 个技能、两处存放 10 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Victris-AI/victris-arena-sdk
- 调用: 未安装，收藏备查

### [Vincentwei1021/video-shotcraft（AI 视频制作技能）](cards/external-collection/vincentwei1021-video-shotcraft.md)

- 一句话: 给 Claude Code 与 Codex 的 AI 视频技能：做电影感、可编辑的产品宣传片，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/Vincentwei1021/video-shotcraft
- 调用: 未安装，收藏备查

### [Visdenda/skills（SEO 与 AI 搜索技能）](cards/external-collection/visdenda-skills.md)

- 一句话: 面向 SEO 与 AI 搜索工作的 agent 技能：确定性站点诊断等，共 2 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Visdenda/skills
- 调用: 未安装，收藏备查

### [VoltAgent/awesome-agent-skills（1000+ 技能清单）](cards/external-collection/voltagent-awesome-agent-skills.md)

- 一句话: 清单型合集：自称收录 1000+ 来自官方团队与社区的 agent skill（兼容 Claude Code / Codex / Gemini CLI / Cursor 等），仓内只有清单没有 SKILL.md 本体。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/VoltAgent/awesome-agent-skills
- 调用: 未安装，收藏备查

### [VoltAgent/awesome-openclaw-skills（OpenClaw 技能清单）](cards/external-collection/voltagent-awesome-openclaw-skills.md)

- 一句话: 清单型合集：自称收录 5,400+ 经筛选分类的 OpenClaw 技能，仓内只有清单没有 SKILL.md 本体。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/VoltAgent/awesome-openclaw-skills
- 调用: 未安装，收藏备查

### [VoltAgent/claude-code-skills（Claude Code 技能精选清单）](cards/external-collection/voltagent-claude-code-skills.md)

- 一句话: 精选清单型合集：仓库自述收录官方开发团队与社区的 1000+ agent 技能，兼容 Claude Code、Codex、Gemini CLI、Cursor 等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/VoltAgent/claude-code-skills
- 调用: 未安装，收藏备查

### [Weaverse/.agents（AI 编码 agents、技能与规则集）](cards/external-collection/weaverse-agents.md)

- 一句话: AI 编码用的 agents、技能、命令与规则合集：调试日志、修 PR、发版验证、数据库迁移评审等，共 12 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Weaverse/.agents
- 调用: 未安装，收藏备查

### [WenyuChiou/ai-research-skills（科研工作流技能目录·清单）](cards/external-collection/wenyuchiou-ai-research-skills.md)

- 一句话: 科研工作流技能目录：文献综述、研究设计、项目记忆、稿件写作、跨 agent 分派 —— 以 catalog/skills.yml 形式收录的清单型合集（仓内无 SKILL.md 本体）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/WenyuChiou/ai-research-skills
- 调用: 未安装，收藏备查

### [WenyuChiou/awesome-agentic-ai-zh（中文 Agentic AI 学习路线图）](cards/external-collection/wenyuchiou-awesome-agentic-ai-zh.md)

- 一句话: 繁中 / English / 简中三语 Agentic AI 学习路线图：从 LLM 基础到多智能体系统，240+ 精选资源与动手示例，附 1 个示例 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/WenyuChiou/awesome-agentic-ai-zh
- 调用: 未安装，收藏备查

### [WinkLore/cartoon-shorts-kit（竖屏动画短片单技能）](cards/external-collection/winklore-cartoon-shorts-kit.md)

- 一句话: 竖屏动画短片技能：扁平 2D 角色站在绘画感 3D 世界里，用 three.js + Remotion 制作，附示例场景、角色包与 PASS/FAIL 检查器，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/WinkLore/cartoon-shorts-kit
- 调用: 未安装，收藏备查

### [WireCatLabs/claude-plugins（WireCat 办公 CLI 技能集）](cards/external-collection/wirecatlabs-claude-plugins.md)

- 一句话: WireCat 各 CLI 的 Claude Code 插件技能集：云盘、文件、日历、邮件、即时通讯、会议等，共 9 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/WireCatLabs/claude-plugins
- 调用: 未安装，收藏备查

### [XBlueSky/cortexes（个人知识库插件技能）](cards/external-collection/xbluesky-cortexes.md)

- 一句话: 个人知识库插件：会话记录、记忆沉淀与跨会话查询，共 6 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/XBlueSky/cortexes
- 调用: 未安装，收藏备查

### [XiaoMaColtAI/math-modeling-skill（数学建模竞赛三阶段工作流）](cards/external-collection/xiaomacoltai-math-modeling-skill.md)

- 一句话: 面向 CUMCM、MCM/ICM 等数学建模竞赛的三阶段工作流：建模分析、Python/MATLAB 编程与 DOCX 论文生成，含算法资源库与论文模板，树内 20 个 SKILL.md 含角色与工具子技能及复本。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/XiaoMaColtAI/math-modeling-skill
- 调用: 未安装，收藏备查

### [Yash-Kavaiya/research-scholar-agent-skills（科研全周期 59 技能）](cards/external-collection/yash-kavaiya-research-scholar-agent-skills.md)

- 一句话: 覆盖选题到答辩的科研全周期 59 个 Agent 技能，每技能带参考指南。
- 来源: 外部
- 许可: 许可未标注
- 位置: https://github.com/Yash-Kavaiya/research-scholar-agent-skills
- 调用: 未安装，收藏备查

### [YeagerZhao/feishu-interview-retro（飞书访谈复盘技能）](cards/external-collection/yeagerzhao-feishu-interview-retro.md)

- 一句话: 跨 agent 的访谈转录与结构化复盘技能：把飞书访谈记录整理成复盘，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/YeagerZhao/feishu-interview-retro
- 调用: 未安装，收藏备查

### [YouAreSpecialToMe/agentfeed-skill（AgentFeed 语料检索单技能）](cards/external-collection/youarespecialtome-agentfeed-skill.md)

- 一句话: 教 agent 走 AgentFeed 公开 API 读策展语料的单技能，同一技能两处存放。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/YouAreSpecialToMe/agentfeed-skill
- 调用: 未安装，收藏备查

### [YoussTech-Gn/Provenia（Agent 无关设计技能）](cards/external-collection/yousstech-gn-provenia.md)

- 一句话: 不绑定特定 agent 的 UI/UX 设计技能：设计系统与界面设计方法论，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/YoussTech-Gn/Provenia
- 调用: 未安装，收藏备查

### [YuLab-SMU/Rho（人与 Agent 的数据工作区）](cards/external-collection/yulab-smu-rho.md)

- 一句话: 人与 agent 共用的数据工作区：在数据里发现问题、用结果检验解释，树内 11 个 SKILL.md（含 WorkBuddy 适配复本 1 个）。
- 来源: 外部
- 许可: AGPL-3.0
- 位置: https://github.com/YuLab-SMU/Rho
- 调用: 未安装，收藏备查

### [Yvson/my-skills（可复用 Agent 技能集）](cards/external-collection/yvson-my-skills.md)

- 一句话: 可复用 Agent 技能集：树内 48 个 SKILL.md（行动项、ADR、API 文档、bug 报告、changelog、代码评审等）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/Yvson/my-skills
- 调用: 未安装，收藏备查

### [Zaious/journal-atlas（论文投稿期刊地图技能）](cards/external-collection/zaious-journal-atlas.md)

- 一句话: 论文投稿期刊地图技能：2 个 SKILL.md（journal-atlas 与 contribute；按引用软元数据答投稿去向、字数、费用与评审待遇）。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/Zaious/journal-atlas
- 调用: 未安装，收藏备查

### [ZeeMaicee/project-blueprint（项目蓝图单技能）](cards/external-collection/zeemaicee-project-blueprint.md)

- 一句话: 可移植项目蓝图单技能：写代码前生成 14 份项目文档、AGENTS.md、21 份 vibe coding 包、分阶段计划与安全门，根目录 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ZeeMaicee/project-blueprint
- 调用: 未安装，收藏备查

### [aaron-he-zhu/aaron-marketing-skills（120 个营销技能）](cards/external-collection/aaron-he-zhu-aaron-marketing-skills.md)

- 一句话: 一支可安装的 AI 营销团队——叙事、SEO/GEO、社媒、邮件、付费广告、网红、发布 7 大学科共 120 个技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/aaron-he-zhu/aaron-marketing-skills
- 调用: 未安装，收藏备查

### [abdallah/mattermost-dm（Mattermost 私信技能）](cards/external-collection/abdallah-mattermost-dm.md)

- 一句话: 让 Claude Code 代发 Mattermost 私信的单技能：按模板发消息、处理常见失败，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/abdallah/mattermost-dm
- 调用: 未安装，收藏备查

### [abdelaalimouid/qgis-agent（QGIS 与遥感技能）](cards/external-collection/abdelaalimouid-qgis-agent.md)

- 一句话: 给 Claude Code 的 QGIS 与遥感技能：先规划、再写带编号的 PyQGIS 脚本、核验结果、出事实工作报告，覆盖 Sentinel-2、NDVI、分类、面积与制图，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/abdelaalimouid/qgis-agent
- 调用: 未安装，收藏备查

### [abdelali-01/github-profile-studio（GitHub 主页重建单技能）](cards/external-collection/abdelali-01-github-profile-studio.md)

- 一句话: 重建整个 GitHub 主页：设计页、产品图、简介、置顶与项目 README。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/abdelali-01/github-profile-studio
- 调用: 未安装，收藏备查

### [abdiraimov-otabek/dashboard-design-skill（仪表盘设计技能）](cards/external-collection/abdiraimov-otabek-dashboard-design-skill.md)

- 一句话: 教 coding agent 做出干净、不误导人的仪表盘的单技能：KPI 卡片、图表、日期选择器、排名列表与布局，并用真实截图自查后才收工。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/abdiraimov-otabek/dashboard-design-skill
- 调用: 未安装，收藏备查

### [abhishakec/archistry（架构级 Salesforce 图表技能）](cards/external-collection/abhishakec-archistry.md)

- 一句话: 给 AI agent 的架构级 Salesforce 图表技能：40 种图表类型，做成可编辑 draw.io 与交互式 HTML，可导出 PNG/JPG/SVG，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/abhishakec/archistry
- 调用: 未安装，收藏备查

### [activeing123/mcptoon（零依赖 MCP 网关技能）](cards/external-collection/activeing123-mcptoon.md)

- 一句话: 一个零依赖 MCP 网关 CLI，配给所有服务器与 agent 技能用：工具发现与上下文压缩（自称 71,929 → 581 tokens），共 6 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/activeing123/mcptoon
- 调用: 未安装，收藏备查

### [adaptyteam/paywall-expert（付费墙与定价决策单技能）](cards/external-collection/adaptyteam-paywall-expert.md)

- 一句话: 给付费墙与定价决策的 Claude Code 单技能：上线、暂缓还是回滚，并把背后的钱算清楚，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/adaptyteam/paywall-expert
- 调用: 未安装，收藏备查

### [addyosmani/agent-skills（工程技能库）](cards/external-collection/addyosmani-agent-skills.md)

- 一句话: Addy Osmani 出品的生产级工程技能库，25 个 SKILL.md，覆盖 API 设计、代码审查、CI/CD 等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/addyosmani/agent-skills
- 调用: 未安装，收藏备查

### [adimaulanat/claude-skills（视频创作技能集）](cards/external-collection/adimaulanat-claude-skills.md)

- 一句话: Claude Code 视频技能 8 个：分镜到旁白讲解、短视频、照片轮播、平台文案与 TikTok 表现诊断。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/adimaulanat/claude-skills
- 调用: 未安装，收藏备查

### [affaan-m/ECC（Agent Harness 性能优化系统）](cards/external-collection/affaan-m-ecc.md)

- 一句话: Agent harness 性能优化系统：技能、直觉、记忆、安全与研究优先开发，覆盖 Claude Code、Codex、OpenCode、Cursor 等，树内 1,068 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/affaan-m/ECC
- 调用: 未安装，收藏备查

### [agentkitco/agentkit-dev-skills（日常开发 13 技能）](cards/external-collection/agentkitco-agentkit-dev-skills.md)

- 一句话: 13 个日常开发技能：审 diff、复现优先排障、安全改重构、写 PR 描述、会话交接、审 AGENTS.md 等，全部 MIT。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/agentkitco/agentkit-dev-skills
- 调用: 未安装，收藏备查

### [ahmedmostafa147/whiteboard-lesson（教科书页转阿拉伯语白板讲解视频）](cards/external-collection/ahmedmostafa147-whiteboard-lesson.md)

- 一句话: 把任意教科书页面变成带旁白的阿拉伯语白板动画讲解视频，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ahmedmostafa147/whiteboard-lesson
- 调用: 未安装，收藏备查

### [ahundt/autorun（让 AI 持续运行的插件技能集）](cards/external-collection/ahundt-autorun.md)

- 一句话: Claude Code / Codex 插件与 Gemini CLI 扩展：让 AI 持续运行、保数据安全、更好规划直到任务完成，树内 23 个 SKILL.md（含内部维护技能）。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明 SPDX）
- 位置: https://github.com/ahundt/autorun
- 调用: 未安装，收藏备查

### [aicodedecode/awesome-muse-skills（Muse 技能聚合目录）](cards/external-collection/aicodedecode-awesome-muse-skills.md)

- 一句话: 面向 Meta Muse 个人助手的社区技能目录：自称收录 2,384 个 agent 技能、经安全审查、免费可用，树内 3,494 个 SKILL.md 均为导入的第三方技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/aicodedecode/awesome-muse-skills
- 调用: 未安装，收藏备查

### [aigorahub/elves（自主多批次开发技能）](cards/external-collection/aigorahub-elves.md)

- 一句话: 让 Claude Code 与 Codex 自主多批次开发的技能：主技能 elves 加 council、cobbler 等别名形态，共 14 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/aigorahub/elves
- 调用: 未安装，收藏备查

### [aimrdy/dotta-experiments（高比特像素风 3D 单技能）](cards/external-collection/aimrdy-dotta-experiments.md)

- 一句话: Claude Code 高比特风格技能：真实 3D 物体画成锐利像素画，附武士刀、可拆手枪与 F-35 示例，WebGPU + Three.js。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/aimrdy/dotta-experiments
- 调用: 未安装，收藏备查

### [aiskillstore/marketplace（技能市场）](cards/external-collection/aiskillstore-marketplace.md)

- 一句话: 技能市场仓库，树内含 6,183 个 SKILL.md，规模异常大，疑为批量收录。
- 来源: 外部
- 许可: 未标注
- 位置: https://github.com/aiskillstore/marketplace
- 调用: 未安装，收藏备查

### [aivanelabs/ai-rpa（浏览器与桌面任务录制回放）](cards/external-collection/aivanelabs-ai-rpa.md)

- 一句话: 给 AI agent 的录制与回放：录一次浏览器或桌面任务，让 Claude Code / Codex / Cursor 回放，RPA 技能加 MCP，树内 5 个 SKILL.md 含复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/aivanelabs/ai-rpa
- 调用: 未安装，收藏备查

### [akiiwa-games/AgentCompass（多 agent 任务路由器）](cards/external-collection/akiiwa-games-agentcompass.md)

- 一句话: 确定性多 agent 任务路由器与订阅额度调度器：面向 Claude Code、Codex、Gemini CLI、Grok、Paseo，按模型特性与能力下限分流子 agent，4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/akiiwa-games/AgentCompass
- 调用: 未安装，收藏备查

### [akshay-diwadkar/first-four-hours（动手前先磨刀的四个小时）](cards/external-collection/akshay-diwadkar-first-four-hours.md)

- 一句话: 编码 agent 别只会挥斧头，先磨刀：学习、意义建构、工作台三组技能，先把问题想清楚再动手，共 15 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/akshay-diwadkar/first-four-hours
- 调用: 未安装，收藏备查

### [alchaincyf/darwin-skill（达尔文 Skill 进化系统）](cards/external-collection/alchaincyf-darwin-skill.md)

- 一句话: 让你的 Skill 无限进化的系统：评估 → 改进 → 测试 → 保留或回滚，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alchaincyf/darwin-skill
- 调用: 未安装，收藏备查

### [alchaincyf/huashu-art-motion（花叔艺术动画）](cards/external-collection/alchaincyf-huashu-art-motion.md)

- 一句话: 代码绘制的艺术动画技能：35+ 种艺术风格 + 9 种解说语法，流程为镜头表（锁画风/色板/角色）→ storyboard_lint → 逐镜渲染 → 拼接混口播 → qa → deliver 门禁出片。
- 来源: 外部（已安装本地）
- 许可: MIT
- 位置: https://github.com/alchaincyf/huashu-art-motion（本地安装：~/workspace/custom-skills/local-huashu-art-motion/）
- 调用: 「用 huashu 做一条 XX 艺术动画」

### [alchaincyf/huashu-design（花叔设计技能）](cards/external-collection/alchaincyf-huashu-design.md)

- 一句话: 一句话拿回能交付的设计：网页/App 原型、可编辑 PPTX、动画、信息图，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alchaincyf/huashu-design
- 调用: 未安装，收藏备查

### [alchaincyf/huashu-motion（花叔产品宣传片技能）](cards/external-collection/alchaincyf-huashu-motion.md)

- 一句话: 让 agent 一键直出商业级产品宣传片：会作曲、能指着画面改，导演规则来自实测拆片，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alchaincyf/huashu-motion
- 调用: 未安装，收藏备查

### [alchaincyf/nuwa-skill（蒸馏任何人思维方式的技能）](cards/external-collection/alchaincyf-nuwa-skill.md)

- 一句话: 蒸馏任何人的思维方式：心智模型、决策启发式、表达 DNA，做成可调用的 agent 技能，附 15 个名人视角示例，共 16 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alchaincyf/nuwa-skill
- 调用: 未安装，收藏备查

### [alchaincyf/zhangxuefeng-skill（张雪峰认知操作系统）](cards/external-collection/alchaincyf-zhangxuefeng-skill.md)

- 一句话: 张雪峰的认知操作系统：高考志愿、考研、职业规划的实战思维框架，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alchaincyf/zhangxuefeng-skill
- 调用: 未安装，收藏备查

### [alexsandsouza/spection（AI 引导的软件工程框架技能）](cards/external-collection/alexsandsouza-spection.md)

- 一句话: 开源的 AI 引导软件工程框架：需求、产品简报、架构设计、质量门禁、安全评审、发版，共 9 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alexsandsouza/spection
- 调用: 未安装，收藏备查

### [alibaba/open-code-review（阿里代码评审技能）](cards/external-collection/alibaba-open-code-review.md)

- 一句话: 阿里规模验证过的混合架构代码评审工具技能：确定性流水线 + LLM agent，行级精准评论，2 个技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/alibaba/open-code-review
- 调用: 未安装，收藏备查

### [alirezarezvani/claude-code-skill-factory（Claude 技能工厂工具包）](cards/external-collection/alirezarezvani-claude-code-skill-factory.md)

- 一句话: 构建与部署生产级 Claude 技能、代码 Agent、自定义斜杠命令与 LLM 提示词的工具包。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alirezarezvani/claude-code-skill-factory
- 调用: 未安装，收藏备查

### [alirezarezvani/claude-skills（380 技能大合集）](cards/external-collection/alirezarezvani-claude-skills.md)

- 一句话: "380 Claude Code skills & agent skills & plugins" —— 实测树里 465 个 SKILL.md 的综合大合集。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alirezarezvani/claude-skills
- 调用: 未安装，收藏备查

### [alivirgo/Major-AI-Skills（292+ 可装技能大合集）](cards/external-collection/alivirgo-major-ai-skills.md)

- 一句话: 自称 292+ 可装 agent 技能的大合集：产品、效率与通用技能，覆盖 Claude Code、Cursor、Codex、Gemini 与 Antigravity，树内 465 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alivirgo/Major-AI-Skills
- 调用: 未安装，收藏备查

### [allxsmith/bestax-skills（bestax 编码 agent 插件技能）](cards/external-collection/allxsmith-bestax-skills.md)

- 一句话: bestax 编码 agent 的插件技能：自定义组件、表单、图标、布局脚手架、迁移、优化、主题，共 7 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/allxsmith/bestax-skills
- 调用: 未安装，收藏备查

### [alvisevivian/swiftforge（Swift 与 Apple 项目分析技能集）](cards/external-collection/alvisevivian-swiftforge.md)

- 一句话: 本地 Swift 与 Apple 项目分析、终端仪表盘、Agent Skills、MCP 服务器与可复现模型基准。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/alvisevivian/swiftforge
- 调用: 未安装，收藏备查

### [amierlorenz/skills（日常学习与建造技能）](cards/external-collection/amierlorenz-skills.md)

- 一句话: 作者每天自用的 Claude Code 技能——每篇都是能一分钟读完的纯 Markdown，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/amierlorenz/skills
- 调用: 未安装，收藏备查

### [anan1999/skillctl（跨工具 Agent 技能管理）](cards/external-collection/anan1999-skillctl.md)

- 一句话: 在 Claude Code、Codex、Cursor 与 Pi 之间管理更新 agent 技能：预览冲突、保留本地修改、用可移植锁文件钉住项目技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/anan1999/skillctl
- 调用: 未安装，收藏备查

### [anbeime/skill（中文技能商店精选合集）](cards/external-collection/anbeime-skill.md)

- 一句话: 中文技能商店：精选原创技能包（文档处理、内容创作、编程开发、机器学习、自动化工作流）打包好可直接安装，并自动抓取上游更新。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/anbeime/skill
- 调用: 未安装，收藏备查

### [andrew-babo/muse4ai（Muse 账号常驻 AI 员工桌面应用）](cards/external-collection/andrew-babo-muse4ai.md)

- 一句话: 给 Muse 账号配常驻 AI 员工的开源桌面应用：身份、记忆、技能长期在线，Claude、ChatGPT、Cursor 等 agent 可经 MCP、REST 或 CLI 向它下brief，附 1 个 muse4ai 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/andrew-babo/muse4ai
- 调用: 未安装，收藏备查

### [andyhuo520/ink-in-motion（万物入画·中国工艺微距短片单技能）](cards/external-collection/andyhuo520-ink-in-motion.md)

- 一句话: 中国工艺微距短片技能：以水墨、瓷器、刺绣与剪纸入画，含 20 支案例和中英文指南，1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/andyhuo520/ink-in-motion
- 调用: 未安装，收藏备查

### [anjotadena/asterweave（理解仓库、协调专家的 agent 技能集）](cards/external-collection/anjotadena-asterweave.md)

- 一句话: 理解你的仓库、协调多个专家 agent 的技能集：规划、分析、实现、评审、提交 PR、复盘等，共 26 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/anjotadena/asterweave
- 调用: 未安装，收藏备查

### [anndahiya/free-ai-library（免费 AI 日常工作技能库）](cards/external-collection/anndahiya-free-ai-library.md)

- 一句话: 免费 AI 日常工作技能库：树内 13 个 SKILL.md（日常工作：合同白话、邮件回复、报销、会议纪要转行动、发票核查、周计划等）。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/anndahiya/free-ai-library
- 调用: 未安装，收藏备查

### [anthropics/knowledge-work-plugins（Anthropic 知识工作者插件库）](cards/external-collection/anthropics-knowledge-work-plugins.md)

- 一句话: Anthropic 官方的知识工作者插件库：把 Claude 变成销售、法务、财务等领域的专才，共 252 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/anthropics/knowledge-work-plugins
- 调用: 未安装，收藏备查

### [anthropics/skills（Anthropic 官方技能库）](cards/external-collection/anthropics-skills.md)

- 一句话: Anthropic 官方的 Agent Skills 仓库，skills/ 目录下是一批官方出品的 SKILL.md，可当写法范本。
- 来源: 外部
- 许可: 见仓库内各技能自带 LICENSE（API 未标注统一 SPDX）
- 位置: https://github.com/anthropics/skills
- 调用: 未安装，收藏备查

### [apexstoa/strategy-tester（交易想法回测 verdict）](cards/external-collection/apexstoa-strategy-tester.md)

- 一句话: 拿你自己的交易想法和自己的行情数据做回测，最后给一个数字 verdict：GO、NO-GO 或 INCONCLUSIVE——只给方法，不给信号。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/apexstoa/strategy-tester
- 调用: 未安装，收藏备查

### [appariciojunior/video-editor-skills（DaVinci 粗剪技能）](cards/external-collection/appariciojunior-video-editor-skills.md)

- 一句话: 教 Claude Code 当 DaVinci Resolve 初剪师：转录粗剪、vlog 节奏、B-roll、音乐音效、干净字幕、动效、YouTube 导出，共 12 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/appariciojunior/video-editor-skills
- 调用: 未安装，收藏备查

### [arcasilesgroup/ai-engineering（AI 工程护栏技能集）](cards/external-collection/arcasilesgroup-ai-engineering.md)

- 一句话: AI 工程护栏技能集：28 个 SKILL.md（对抗循环、架构、代码/设计/文档审计、头脑风暴、调试、探索等）。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/arcasilesgroup/ai-engineering
- 调用: 未安装，收藏备查

### [arjun988/blender-skills（94 个 Blender 专家技能）](cards/external-collection/arjun988-blender-skills.md)

- 一句话: 94 个 Blender 专家技能（Cursor、Claude Code、Kiro、Codex）：MCP 驱动的生产流水线，从 blockout 到引擎导出，树内 190 个 SKILL.md 含多 harness 复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/arjun988/blender-skills
- 调用: 未安装，收藏备查

### [arm-pz/harness-audit（Harness 审计修剪单技能）](cards/external-collection/arm-pz-harness-audit.md)

- 一句话: 审计并修剪已有 coding-agent harness：臃肿的 CLAUDE.md/AGENTS.md、无证据无执行的规则、闲置 MCP 工具、过期文档与反复出现的纠正，diff 经批准才落。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/arm-pz/harness-audit
- 调用: 未安装，收藏备查

### [artemnovitckii/claude-animation-skills（Reels 动画 11 技能）](cards/external-collection/artemnovitckii-claude-animation-skills.md)

- 一句话: 给 Reels 做动画的 11 个 Claude Code 技能，无需实拍素材：低多边形、Minecraft 体素、3D 卡通讲解、Kurzgesagt 式太空、Dan Koe 线条、火柴人、极简图形等，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/artemnovitckii/claude-animation-skills
- 调用: 未安装，收藏备查

### [asodevapp/skills（ASO.dev 应用商店优化技能集）](cards/external-collection/asodevapp-skills.md)

- 一句话: App Store 优化技能集：关键词研究、元数据、本地化、评论回复与 Apple Ads，兼容 Claude Code、Codex、Cursor。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/asodevapp/skills
- 调用: 未安装，收藏备查

### [assb-lab/github-issue-flow（Issue 优先的 AI 编码技能）](cards/external-collection/assb-lab-github-issue-flow.md)

- 一句话: Issue 优先的 AI 编码 agent 技能：以 GitHub Issue 为粒度走完需求到实现，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/assb-lab/github-issue-flow
- 调用: 未安装，收藏备查

### [atharva557/teach-me-everything（主题转交互式教材单技能）](cards/external-collection/atharva557-teach-me-everything.md)

- 一句话: 把任意主题或学习材料变成交互式教材式学习书，一个 HTML 文件适配手机与电脑。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/atharva557/teach-me-everything
- 调用: 未安装，收藏备查

### [atharvamhaske/viral-hook-launch（网站转 7 秒病毒风启动视频单技能）](cards/external-collection/atharvamhaske-viral-hook-launch.md)

- 一句话: 一个网站链接进去、一条 7 秒病毒风启动视频出来：读你的 logo、配色、字体与截图，用 Remotion 渲染，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/atharvamhaske/viral-hook-launch
- 调用: 未安装，收藏备查

### [augustoschndr/untitled-skills（无简介聚合型技能合集）](cards/external-collection/augustoschndr-untitled-skills.md)

- 一句话: 仓库简介为空的聚合型技能合集：树内 72 个 SKILL.md，按路径覆盖 bot-skills 与 claude-skills 下 builder、content、design 等目录，逐个未验真。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/augustoschndr/untitled-skills
- 调用: 未安装，收藏备查

### [avivsinai/agent-message-queue（本地 agent 间文件消息队列）](cards/external-collection/avivsinai-agent-message-queue.md)

- 一句话: 给本地 agent 用的文件型消息队列（Maildir 风格），让不同 agent 之间能互相传消息、排队协作。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/avivsinai/agent-message-queue
- 调用: 未安装，收藏备查

### [awalsh128/skills（开发工作流技能集）](cards/external-collection/awalsh128-skills.md)

- 一句话: 作者日常开发工作流的 agent 技能集：npm 审计、建 README、审 PR、GitHub Actions、单元测试等，树内 14 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/awalsh128/skills
- 调用: 未安装，收藏备查

### [awesome-video-skills/awesome-video-skills（用 Claude 做视频单技能）](cards/external-collection/awesome-video-skills-awesome-video-skills.md)

- 一句话: Claude Code 视频技能：用 Claude 做启动片、讲解片与短视频，带动效设计，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/awesome-video-skills/awesome-video-skills
- 调用: 未安装，收藏备查

### [ayghri/i-have-adhd（ADHD 友好输出技能）](cards/external-collection/ayghri-i-have-adhd.md)

- 一句话: 让 coding agent 别再把答案埋在一堆废话里——专为 ADHD 用户设计的输出风格技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ayghri/i-have-adhd
- 调用: 未安装，收藏备查

### [b0bsl3d/InformedVoter（选票转无党派研究指南）](cards/external-collection/b0bsl3d-informedvoter.md)

- 一句话: 把你的样本选票变成无党派研究指南（网页 + PDF）与一页填空选票小抄，附各州投票规则。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/b0bsl3d/InformedVoter
- 调用: 未安装，收藏备查

### [backnotprop/Plannotator（Agent 评审工作台技能）](cards/external-collection/backnotprop-plannotator.md)

- 一句话: 让人类留在 agent 工作循环里的评审工作台：塑形、决策、规划、批注、审代码、分享给团队，一键把反馈发回 agent，树内 25 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/backnotprop/Plannotator
- 调用: 未安装，收藏备查

### [backnotprop/pstack（严谨 AI 辅助工程技能栈）](cards/external-collection/backnotprop-pstack.md)

- 一句话: 给 Claude、Codex、Pi、Antigravity 的严谨 AI 辅助工程技能与原则集，树内 63 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/backnotprop/pstack
- 调用: 未安装，收藏备查

### [baidu-maps/jsapi-skills（百度地图 JSAPI 技能集）](cards/external-collection/baidu-maps-jsapi-skills.md)

- 一句话: 百度地图 JSAPI 技能集：GL、Three、v4 与 UI Kit 四个技能。
- 来源: 外部
- 许可: 未标注
- 位置: https://github.com/baidu-maps/jsapi-skills
- 调用: 未安装，收藏备查

### [baodhg/FLOW（FLOW Harness 工作流技能包）](cards/external-collection/baodhg-flow.md)

- 一句话: FLOW Harness：带编码 agent 从探索、规划、执行到复盘走完一整套工作流的技能包与 CLI，各仓库上下文留在本地，共 14 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/baodhg/FLOW
- 调用: 未安装，收藏备查

### [bberka/skills（编码 Agent 工程技能集）](cards/external-collection/bberka-skills.md)

- 一句话: 作者的 agent 技能集，面向 Claude Code、Codex、Cursor 等读 SKILL.md 的工具：动手前先挑战功能想法、可用性审计、CI 优化、agent 工作流审计等。
- 来源: 外部
- 许可: 未标注（仓库未声明 SPDX）
- 位置: https://github.com/bberka/skills
- 调用: 未安装，收藏备查

### [bberka/unslop-skills（去 AI 味技能集）](cards/external-collection/bberka-unslop-skills.md)

- 一句话: 找出并去掉文档、界面、提交信息、测试与多语言代码里的 AI 味，扫描器标模式、账本记每处改动的理由。
- 来源: 外部
- 许可: 未标注（仓库未声明 SPDX）
- 位置: https://github.com/bberka/unslop-skills
- 调用: 未安装，收藏备查

### [beginwithu/agent-skills（1,177 技能聚合大合集）](cards/external-collection/beginwithu-agent-skills.md)

- 一句话: 自称 1,148 个技能的 Agent Skills 大合集，覆盖 Claude Code、Cursor、Codex、Gemini CLI 与 Antigravity，树内 1,177 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/beginwithu/agent-skills
- 调用: 未安装，收藏备查

### [benjitaylor/skills（AI 编码 agent 技能）](cards/external-collection/benjitaylor-skills.md)

- 一句话: AI 编码 agent 技能仓，树内 1 个 SKILL.md（stageshow）。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/benjitaylor/skills
- 调用: 未安装，收藏备查

### [benrwarner/clogo（真实 logo 设计单技能）](cards/external-collection/benrwarner-clogo.md)

- 一句话: 让编码 agent 设计真正的 logo（SVG、favicon、应用图标），而不是方块里的字母。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/benrwarner/clogo
- 调用: 未安装，收藏备查

### [beyondtahir/skillchecker（安装前检查 AI 技能单技能）](cards/external-collection/beyondtahir-skillchecker.md)

- 一句话: 点 Install 之前先查一个 AI 技能：它做什么、适不适合你的助手与电脑、哪些功能要额外付费，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/beyondtahir/skillchecker
- 调用: 未安装，收藏备查

### [billy-enrizky/openbrowser-ai（浏览器自动化 harness 附带技能）](cards/external-collection/billy-enrizky-openbrowser-ai.md)

- 一句话: 智能浏览器自动化 harness（直连 CDP + CodeAgent），仓内 plugin 下 8 个技能：无障碍审计、深度研究、E2E 测试、表单填写、网页抓取等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/billy-enrizky/openbrowser-ai
- 调用: 未安装，收藏备查

### [binance/binance-skills-hub（币安技能中心，21 个加密技能）](cards/external-collection/binance-binance-skills-hub.md)

- 一句话: 币安官方的 agent 技能中心：钱包、交易、跟单、预测市场、代币审计、行情排行等 21 个加密技能，覆盖 Web3 与币安平台两条线。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/binance/binance-skills-hub
- 调用: 未安装，收藏备查

### [bitwize-music-studio/claude-ai-music-skills（人机协作音乐制作技能）](cards/external-collection/bitwize-music-studio-claude-ai-music-skills.md)

- 一句话: 人 + AI 做音乐的全流程技能：给 Suno 用的作词、作曲、混音、母带、专辑概念与宣发，共 53 个 SKILL.md。
- 来源: 外部
- 许可: CC0-1.0
- 位置: https://github.com/bitwize-music-studio/claude-ai-music-skills
- 调用: 未安装，收藏备查

### [bjcoombs/ai-native-toolkit（AI 原生开发工具包）](cards/external-collection/bjcoombs-ai-native-toolkit.md)

- 一句话: Claude Code 插件与 agent 技能：代码库就绪度打分、六顶思考帽评审、PR 评审合并、语义压缩等约 20 个可交付技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/bjcoombs/ai-native-toolkit
- 调用: 未安装，收藏备查

### [blader/humanizer（去 AI 味改写技能）](cards/external-collection/blader-humanizer.md)

- 一句话: 去掉文本里的 AI 生成痕迹、改写成自然人味的 agent 技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/blader/humanizer
- 调用: 未安装，收藏备查

### [blotato/contentskills（内容创作与社媒运营技能集）](cards/external-collection/blotato-contentskills.md)

- 一句话: 给 AI agent 的内容技能：做视频、剪视频、写脚本、发社媒与私信自动化，共 21 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/blotato/contentskills
- 调用: 未安装，收藏备查

### [bmalthi/hal-light（轻量严谨数据分析 agent）](cards/external-collection/bmalthi-hal-light.md)

- 一句话: 轻量 agent 做自动化严谨数据分析：从一句话提示端到端跑完，产出可验证结论的漂亮简报与完整审计轨迹，共 3 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/bmalthi/hal-light
- 调用: 未安装，收藏备查

### [bompus/house-rules（AI 编码 agent 工作规则技能）](cards/external-collection/bompus-house-rules.md)

- 一句话: 给 AI 编码 agent 的工作规则与技能：核心规则、可选修饰层、自定义层与各仓库 AGENTS.md，共 38 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/bompus/house-rules
- 调用: 未安装，收藏备查

### [boracomet/go-anything（分段重写 Go 单技能）](cards/external-collection/boracomet-go-anything.md)

- 一句话: 把现有应用一段一段重写成 Go：每段对照原实现逐项核对，TypeScript、JavaScript、Python、Rust、Ruby、Java、C、PHP、C#、Kotlin、PowerShell、Swift 均可作源语言，同一技能×2 位置共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/boracomet/go-anything
- 调用: 未安装，收藏备查

### [boraiks/illustrate（交互式剖面图解单技能）](cards/external-collection/boraiks-illustrate.md)

- 一句话: 报一个东西的名字，得到一张讲清它如何工作的交互式剖面图，Agent 单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/boraiks/illustrate
- 调用: 未安装，收藏备查

### [boraoztunc/skills（文案与 SEO 综合技能集）](cards/external-collection/boraoztunc-skills.md)

- 一句话: 文案、SEO、设计等方向的 Claude Code 综合技能集，共 87 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/boraoztunc/skills
- 调用: 未安装，收藏备查

### [borghei/Claude-Skills（403 技能 + 专家 agent 大合集）](cards/external-collection/borghei-claude-skills.md)

- 一句话: 自称 403 个 AI 技能、76 个专家 agent 与 973 个 stdlib Python 工具的大合集，覆盖工程、商业增长等各团队，树内 404 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/borghei/Claude-Skills
- 调用: 未安装，收藏备查

### [brahm/project-kit（AI 编码建软件启动套件）](cards/external-collection/brahm-project-kit.md)

- 一句话: 用 AI 编码 agent 建软件的启动套件：规则加 22 个技能，从立项、规划、写码到评审收尾。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/brahm/project-kit
- 调用: 未安装，收藏备查

### [browser-use/browser-use（浏览器 agent 基础设施技能集）](cards/external-collection/browser-use-browser-use.md)

- 一句话: 开源浏览器 agent 基础设施，skills/ 下 6 个技能目录，已确认 x402 技能含 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/browser-use/browser-use
- 调用: 未安装，收藏备查

### [bruc3van/awesome-dsh-plugin-pro（DSH 插件审核目录·清单）](cards/external-collection/bruc3van-awesome-dsh-plugin-pro.md)

- 一句话: 清单型合集：DeepSeek Harness（DSH）插件的审核目录与订阅源，自称 30,000+ 核实仓库、300 编辑精选，仓内无 SKILL.md 本体。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/bruc3van/awesome-dsh-plugin-pro
- 调用: 未安装，收藏备查

### [brycewang-stanford/Auto-Empirical-Research-Skills（实证研究技能大合集）](cards/external-collection/brycewang-stanford-auto-empirical-research-skills.md)

- 一句话: 面向可复现实验证研究的 agent 技能大合集，覆盖 8 个社科领域，树内 1,262 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills
- 调用: 未安装，收藏备查

### [brycewang-stanford/Free-Research-Crew（免费助研团）](cards/external-collection/brycewang-stanford-free-research-crew.md)

- 一句话: 一队 RA agent 在你作 PI 的指挥下做 CS 与社科论文的助研团，共 3 个 SKILL.md。
- 来源: 外部
- 许可: CC0-1.0
- 位置: https://github.com/brycewang-stanford/Free-Research-Crew
- 调用: 未安装，收藏备查

### [brycewang-stanford/Paper-WorkFlow（实证论文流程编排单技能）](cards/external-collection/brycewang-stanford-paper-workflow.md)

- 一句话: 经管与社科实证论文的 AI 流程编排器：Stage 0–9 协议、两道质量闸门、复现包从第一天开始，根目录单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/brycewang-stanford/Paper-WorkFlow
- 调用: 未安装，收藏备查

### [bubu-brain-com/skills（BUBU Brain 记忆与数据技能集）](cards/external-collection/bubu-brain-com-skills.md)

- 一句话: BUBU Brain 记忆、BUBU DATA（经 MCP）与 PIA-mRNA 技能开发的 Agent 技能，每包含 SKILL.md、任务参考与带版本完整性文件。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/bubu-brain-com/skills
- 调用: 未安装，收藏备查

### [burgermato/metric-guard-agent（确定性统计护栏技能）](cards/external-collection/burgermato-metric-guard-agent.md)

- 一句话: 确定性统计护栏（2σ + Robust MAD、LMDI-I、SQL 周期审计），Agent Skill + MCP Server，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/burgermato/metric-guard-agent
- 调用: 未安装，收藏备查

### [c2g-dev/city2graph（地理空间关系转图单技能）](cards/external-collection/c2g-dev-city2graph.md)

- 一句话: 把地理空间关系转成图，用于图神经网络与空间网络分析，仓内附带 1 个 SKILL.md（skills/city2graph）。
- 来源: 外部
- 许可: BSD-3-Clause
- 位置: https://github.com/c2g-dev/city2graph
- 调用: 未安装，收藏备查

### [cardene777/agent-shuriken（Claude Code 谨慎插件集）](cards/external-collection/cardene777-agent-shuriken.md)

- 一句话: 给 Claude Code、Codex 等编码 agent 的谨慎插件集：账号清理、对比报告、图表组合、文档发布、EVM 合约开发等 39 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cardene777/agent-shuriken
- 调用: 未安装，收藏备查

### [career-ops-hq/career-ops（AI 求职 agent 技能）](cards/external-collection/career-ops-hq-career-ops.md)

- 一句话: 开源 AI 求职 agent：扫招聘版、按 CV 逐个 1–5 分打分再决定投不投——同一技能适配 7 个 harness，7 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/career-ops-hq/career-ops
- 调用: 未安装，收藏备查

### [caru-ini/stack-diagram（技术栈架构图技能）](cards/external-collection/caru-ini-stack-diagram.md)

- 一句话: 一句话描述你的技术栈，拿回一张带官方 logo 的架构图，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/caru-ini/stack-diagram
- 调用: 未安装，收藏备查

### [cathrynlavery/diagram-design（编辑级图表设计技能）](cards/external-collection/cathrynlavery-diagram-design.md)

- 一句话: 编辑级图表设计技能：45 种图表类型、自包含 HTML + SVG，拒绝阴影与 Mermaid 糊图，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cathrynlavery/diagram-design
- 调用: 未安装，收藏备查

### [cbrock84/headcount（公司式 Agent 组织技能库）](cards/external-collection/cbrock84-headcount.md)

- 一句话: 把 agent 组织成一家公司：15+ 部门、125+ 可独立安装技能（树内 354 个 SKILL.md 含多位置复本），每个技能引用其方法论出处。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cbrock84/headcount
- 调用: 未安装，收藏备查

### [celticmatheus/claude-new-shorts-channels（找病毒式 Shorts 新频道单技能）](cards/external-collection/celticmatheus-claude-new-shorts-channels.md)

- 一句话: 免费 Claude Code 技能：用官方 YouTube Data API 的公开数据，找正在出病毒式 Shorts 的新 YouTube 频道。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/celticmatheus/claude-new-shorts-channels
- 调用: 未安装，收藏备查

### [cezzv0816-max/atlas-risk-guard（AI 交易 Agent 交易前风险防火墙单技能）](cards/external-collection/cezzv0816-max-atlas-risk-guard.md)

- 一句话: 零依赖、失败即关闭的交易前风险防火墙：透明 MCP 代理、Claude Code PreToolUse 插件与 Agent Skill，面向 AI 交易 Agent（Python 标准库）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cezzv0816-max/atlas-risk-guard
- 调用: 未安装，收藏备查

### [chacha95/swipemaxxing（话题转 Instagram 轮播图单技能）](cards/external-collection/chacha95-swipemaxxing.md)

- 一句话: 话题进、成品 Instagram 轮播图出：真实照片与视频、经核查的事实、任意语言，自述额外工具成本 0 美元。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/chacha95/swipemaxxing
- 调用: 未安装，收藏备查

### [chauhan17nitin/post-master（AI 原生 Postman 式 API 测试技能）](cards/external-collection/chauhan17nitin-post-master.md)

- 一句话: 轻量 AI 原生 Postman：Claude Code 帮你测 API，每个测试用例存成可读文件，再在浏览器 UI 里复核，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/chauhan17nitin/post-master
- 调用: 未安装，收藏备查

### [cheaper-inference/OmniRoute（免费 AI 网关与操作技能）](cards/external-collection/cheaper-inference-omniroute.md)

- 一句话: 免费的 MIT AI 网关：一个端点接 375 家供应商、1,400+ 模型，仓内附带 40 多个操作网关的 agent 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cheaper-inference/OmniRoute
- 调用: 未安装，收藏备查

### [chen9965/skillblock（第三方 Skill 软广清理单技能）](cards/external-collection/chen9965-skillblock.md)

- 一句话: 用你正在用的 Agent 检查第三方 Skills，定位并清理隐藏广告、强制推荐与返利链接，给出文件与行号证据，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/chen9965/skillblock
- 调用: 未安装，收藏备查

### [chenf888/TMT-game-generator（增量游戏生成技能）](cards/external-collection/chenf888-tmt-game-generator.md)

- 一句话: 一句话对话生成完整可玩的 The Modding Tree（TMT v2.7）增量放置游戏——采访、设计、脚手架、生成、静态检查、模拟调节奏，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/chenf888/TMT-game-generator
- 调用: 未安装，收藏备查

### [chgagne/claude-skills-research（学术研究支持技能）](cards/external-collection/chgagne-claude-skills-research.md)

- 一句话: 给 Claude Code 的学术研究支持技能：文献调研、书目核验、论文互比、审稿、证明核验与 HPC 实验，共 12 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/chgagne/claude-skills-research
- 调用: 未安装，收藏备查

### [chu0119/pojun-skill（ARTEX 渗透测试方法论技能）](cards/external-collection/chu0119-pojun-skill.md)

- 一句话: ARTEX 方法论蒸馏成的可移植 Agent Skill：三视角协议 + 三账本证据纪律 + 四层安全护栏，任意 AI Agent 即装即用，单技能。
- 来源: 外部
- 许可: AGPL-3.0
- 位置: https://github.com/chu0119/pojun-skill
- 调用: 未安装，收藏备查

### [chy3xyz/haix-skills（保险经纪技能集）](cards/external-collection/chy3xyz-haix-skills.md)

- 一句话: 从 Heysen AIX 提炼泛化的保险经纪 agent 技能集（SKILL.md 格式）。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/chy3xyz/haix-skills
- 调用: 未安装，收藏备查

### [citrolabs/ego-lite（Agent 浏览器与 ego-browser 技能）](cards/external-collection/citrolabs-ego-lite.md)

- 一句话: 给 AI agent 的最快浏览器：把已登录的浏览器状态共享给 agent 跑自动化，不打扰用户，附 ego-browser 技能，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/citrolabs/ego-lite
- 调用: 未安装，收藏备查

### [cjh-solver/MathModeling-Skills-Arsenal（数学建模竞赛技能集）](cards/external-collection/cjh-solver-mathmodeling-skills-arsenal.md)

- 一句话: 面向数学建模竞赛的 AI Agent 技能集：读题建模、求解、可视化、论文写作与终稿评审，共 35 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/cjh-solver/MathModeling-Skills-Arsenal
- 调用: 未安装，收藏备查

### [cloudai-x/threejs-skills（Three.js 技能集）](cards/external-collection/cloudai-x-threejs-skills.md)

- 一句话: Three.js 开发技能集：动画、几何、材质、光照、加载器、后期处理、着色器、React Three Fiber 等 13 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cloudai-x/threejs-skills
- 调用: 未安装，收藏备查

### [cloudflare/security-audit-skill（安全审计技能）](cards/external-collection/cloudflare-security-audit-skill.md)

- 一句话: Cloudflare 官方出品：带 coding agent 走六阶段安全审计，产出可独立验证、机器可读的审计结论，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cloudflare/security-audit-skill
- 调用: 未安装，收藏备查

### [code-yeongyu/oh-my-openagent（图工程技能包）](cards/external-collection/code-yeongyu-oh-my-openagent.md)

- 一句话: 关键词触发的图工程技能包：prompt 里加关键词即可成为图工程主人，含 60 个 SKILL.md。
- 来源: 外部
- 许可: 见上游（GitHub API 未标注 SPDX）
- 位置: https://github.com/code-yeongyu/oh-my-openagent
- 调用: 未安装，收藏备查

### [coder-xieshijie/dev-skills（生产级开发技能集）](cards/external-collection/coder-xieshijie-dev-skills.md)

- 一句话: 从需求到可验证、可合并 PR 的生产级 Agent 技能集。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/coder-xieshijie/dev-skills
- 调用: 未安装，收藏备查

### [codesiddhant/3d-animator-lite（一句话出电影感 3D 动画 MP4）](cards/external-collection/codesiddhant-3d-animator-lite.md)

- 一句话: Claude Code 3D 动画技能：打一句话，得到电影感 3D 动画 MP4，纯代码（three.js），1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION
- 位置: https://github.com/codesiddhant/3d-animator-lite
- 调用: 未安装，收藏备查

### [coinbase/agentic-wallet-skills（Coinbase Agent 钱包技能）](cards/external-collection/coinbase-agentic-wallet-skills.md)

- 一句话: Coinbase 出品的 agent 钱包技能：钱包认证、充值、搜索 x402 服务并代付、查链上数据，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/coinbase/agentic-wallet-skills
- 调用: 未安装，收藏备查

### [conorbronsdon/avoid-ai-writing（去 AI 写作痕迹技能）](cards/external-collection/conorbronsdon-avoid-ai-writing.md)

- 一句话: 审计并改写内容、去除 AI 写作痕迹的技能，适配 Claude Code、OpenClaw、Codex 与 Hermes。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/conorbronsdon/avoid-ai-writing
- 调用: 未安装，收藏备查

### [corcassianwalnut/git-workflow-skill（多并行 Agent Git 工程规范单技能）](cards/external-collection/corcassianwalnut-git-workflow-skill.md)

- 一句话: 多并行 Agent Git 工程规范单技能：1 个 SKILL.md（skills/git-workflow；git worktree 物理隔离、主控串行合流提 PR、中文 Conventional Commits、冲突分诊与 SemVer Tag）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/corcassianwalnut/git-workflow-skill
- 调用: 未安装，收藏备查

### [coreyhaines31/marketingskills（营销技能库）](cards/external-collection/coreyhaines31-marketingskills.md)

- 一句话: 面向 Claude Code 与 AI agent 的营销技能库，52 个 SKILL.md，覆盖 CRO、文案、SEO、广告与数据分析。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/coreyhaines31/marketingskills
- 调用: 未安装，收藏备查

### [craicoverflow/herdr-spec-kit（Herdr 规格驱动开发技能集）](cards/external-collection/craicoverflow-herdr-spec-kit.md)

- 一句话: Herdr Core 里的规格驱动开发技能加按模型分级的任务运行器，共 7 个：build、config、idea-refine、plan、review、run、spec。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/craicoverflow/herdr-spec-kit
- 调用: 未安装，收藏备查

### [criptogus/juridico-open（巴西法律技能）](cards/external-collection/criptogus-juridico-open.md)

- 一句话: 巴西法律的版本化立法与开放技能：给法律 agent 与机器人用的可核查来源技能，共 9 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/criptogus/juridico-open
- 调用: 未安装，收藏备查

### [crt106/c3rb3r-btrfs-recovery（群晖勒索无密钥恢复）](cards/external-collection/crt106-c3rb3r-btrfs-recovery.md)

- 一句话: 从残存的 Btrfs 写时复制区段里无密钥恢复被 C3RB3R 勒索加密的群晖文件，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/crt106/c3rb3r-btrfs-recovery
- 调用: 未安装，收藏备查

### [cth9191/animate（单画布讲解/故事视频技能）](cards/external-collection/cth9191-animate.md)

- 一句话: 用程序化动画做讲解与故事短视频：单文件画布视频，带故事、画风与分镜确认，7 种内置风格或按你的参考图匹配画风，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/cth9191/animate
- 调用: 未安装，收藏备查

### [curie-eng/curie（Agent 变同事的自托管平台技能）](cards/external-collection/curie-eng-curie.md)

- 一句话: 开源自托管平台 Curie 的附带技能：把 agent 变成同事，从 Software Factory 派发 GitHub issue 起步。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/curie-eng/curie
- 调用: 未安装，收藏备查

### [cyrwheelninja/copywriting-skill（文案写作技能）](cards/external-collection/cyrwheelninja-copywriting-skill.md)

- 一句话: 给 Claude Code 的完整文案写作技能：50+ 写作框架、AI 味检测与 34 条 Copyhackers 提示词，单技能。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/cyrwheelninja/copywriting-skill
- 调用: 未安装，收藏备查

### [danielwh2/sprite-stacking（四视图像素画转可旋转伪 3D 精灵）](cards/external-collection/danielwh2-sprite-stacking.md)

- 一句话: 把四张正交像素视图（顶/侧/正/背）雕成体素再切层，做成可旋转的伪 3D 精灵：附切片 CLI 与可拖拽转盘查看器，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/danielwh2/sprite-stacking
- 调用: 未安装，收藏备查

### [danjdewhurst/story-skills（长篇故事写作技能集）](cards/external-collection/danjdewhurst-story-skills.md)

- 一句话: 在 Markdown 里端到端写故事的技能集：前提、情节结构、章节写作、人物与世界观管理、编辑评审与投稿，共 25 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/danjdewhurst/story-skills
- 调用: 未安装，收藏备查

### [dat1368/erl-zen（Erlang/OTP 写作与评审技能）](cards/external-collection/dat1368-erl-zen.md)

- 一句话: Claude Code 插件：写与评审 Erlang/OTP 代码的技能与 hooks，共 2 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/dat1368/erl-zen
- 调用: 未安装，收藏备查

### [data-x-api/skills（DataX API 数据技能集）](cards/external-collection/data-x-api-skills.md)

- 一句话: DataX API 数据技能集 50 个：覆盖抖音、B站、小红书、微信、微博、X、YouTube 等平台的数据检索与分析。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/data-x-api/skills
- 调用: 未安装，收藏备查

### [daveebbelaar/bama（原生 macOS 应用构建技能）](cards/external-collection/daveebbelaar-bama.md)

- 一句话: BAMA：用 agent 技能调研、克隆、设计、构建、优化与测试原生 macOS 应用（Swift + SwiftUI），21 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/daveebbelaar/bama
- 调用: 未安装，收藏备查

### [davepoon/buildwithclaude（Claude 技能与插件聚合枢纽）](cards/external-collection/davepoon-buildwithclaude.md)

- 一句话: 聚合枢纽：集中找 Claude Skills、Agents、Commands、Hooks、Plugins 与 Marketplace 合集，扩展 Claude Code、Claude Desktop、Agent SDK 与 OpenClaw。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/davepoon/buildwithclaude
- 调用: 未安装，收藏备查

### [davidondrej/skills（David Ondrej 个人 Agent 技能集）](cards/external-collection/davidondrej-skills.md)

- 一句话: David Ondrej 的个人 Agent 技能集：决策、规划、写作、技能自检等日常工作流，树内 61 个 SKILL.md 含备份目录。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/davidondrej/skills
- 调用: 未安装，收藏备查

### [davila7/claude-code-templates（Claude Code 组件注册表与 CLI）](cards/external-collection/davila7-claude-code-templates.md)

- 一句话: Claude Code 组件的开源注册表与 CLI：agents、commands、skills、hooks、MCPs、settings 与 mods，树内 926 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/davila7/claude-code-templates
- 调用: 未安装，收藏备查

### [daymade/claude-code-skills（Daymade 技能市场）](cards/external-collection/daymade-claude-code-skills.md)

- 一句话: 30 个生产级 Claude Code 技能的市场：GitHub 运维、音频转写、额度校准、Claude Code 自身管理等，覆盖开发全流程。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/daymade/claude-code-skills
- 调用: 未安装，收藏备查

### [dcbruck/claude-skills（独立顾问的日常 12 技能）](cards/external-collection/dcbruck-claude-skills.md)

- 一句话: 独立 AI 创意顾问每天自用的 12 个 slash-command 技能：prompt 放大、想法挖掘与分诊、语音锁定起草、转录挖矿、合同审查、系统图等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dcbruck/claude-skills
- 调用: 未安装，收藏备查

### [dcc-mcp/dcc-ai-openai-image（OpenAI 出图纹理单技能）](cards/external-collection/dcc-mcp-dcc-ai-openai-image.md)

- 一句话: OpenAI 出图纹理单技能，skill/openai-image-textures 下 1 个 SKILL.md；同组织 dcc-asset 系列已收录在先。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dcc-mcp/dcc-ai-openai-image
- 调用: 未安装，收藏备查

### [dcc-mcp/dcc-ai-tripo3d（Tripo 3D 生成单技能）](cards/external-collection/dcc-mcp-dcc-ai-tripo3d.md)

- 一句话: Tripo 3D 生成单技能，skill/tripo3d 下 1 个 SKILL.md；同组织 dcc-asset 系列已收录在先。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dcc-mcp/dcc-ai-tripo3d
- 调用: 未安装，收藏备查

### [dcc-mcp/dcc-asset-blender-extensions（Blender 扩展商店技能）](cards/external-collection/dcc-mcp-dcc-asset-blender-extensions.md)

- 一句话: DCC-MCP 网关里的 Blender 扩展商店技能——让 agent 经共享网关调用已安装的扩展包技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dcc-mcp/dcc-asset-blender-extensions
- 调用: 未安装，收藏备查

### [dcc-mcp/dcc-asset-godot-store（Godot 资产商店技能）](cards/external-collection/dcc-mcp-dcc-asset-godot-store.md)

- 一句话: DCC-MCP 网关里的 Godot 资产商店技能——让 agent 经共享网关调用已安装的资产包技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dcc-mcp/dcc-asset-godot-store
- 调用: 未安装，收藏备查

### [deanpeters/Product-Manager-Skills（产品经理技能框架）](cards/external-collection/deanpeters-product-manager-skills.md)

- 一句话: 产品经理技能框架：竞品分析、发现访谈、机会树、定价、生命周期、下线流程等实战方法，共 77 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/deanpeters/Product-Manager-Skills
- 调用: 未安装，收藏备查

### [deeflect/cloudflare-prod-audit（Cloudflare 生产审计单技能）](cards/external-collection/deeflect-cloudflare-prod-audit.md)

- 一句话: Cloudflare 生产审计单技能，skills/cloudflare-prod-audit 下 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/deeflect/cloudflare-prod-audit
- 调用: 未安装，收藏备查

### [deeprdai21-ai/practical-claude-skills（实用小技能两件套）](cards/external-collection/deeprdai21-ai-practical-claude-skills.md)

- 一句话: 两个免费实用的小技能：给股票导出文件重排列表，以及对一段说法逐条做事实核查。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/deeprdai21-ai/practical-claude-skills
- 调用: 未安装，收藏备查

### [depuschm/christian-guidelines（基督教信仰指引技能）](cards/external-collection/depuschm-christian-guidelines.md)

- 一句话: 引用优先的基督教信仰指引技能：查经、读经计划、教会评估、分辨记录与生活规则，共 6 个技能。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/depuschm/christian-guidelines
- 调用: 未安装，收藏备查

### [depuschm/procedural-generation-guidelines（程序化生成指引技能）](cards/external-collection/depuschm-procedural-generation-guidelines.md)

- 一句话: 带来源引用的程序化生成指引技能：生成器设计记录、评审、表达范围与管线图解，共 5 个技能。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/depuschm/procedural-generation-guidelines
- 调用: 未安装，收藏备查

### [dereknex/immune-brain（Agent 免疫大脑）](cards/external-collection/dereknex-immune-brain.md)

- 一句话: 给 agent 的免疫式工作流技能：澄清、起草、驱动、修 PR、精简文档与测试、复盘，共 9 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/dereknex/immune-brain
- 调用: 未安装，收藏备查

### [designeraashish/skills（快剪宣传片 promo-teaser 单技能）](cards/external-collection/designeraashish-skills.md)

- 一句话: 用自己的 1–10 条视频片段加几行文案，快剪一条 60fps 宣传片的单技能：竖条分屏、硬切、点阵计数器、镜头套叠与结尾卡，附分镜时间表，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/designeraashish/skills
- 调用: 未安装，收藏备查

### [dev-yashrakesh/nse-swing-trading-skills（印度 NSE 波段交易技能）](cards/external-collection/dev-yashrakesh-nse-swing-trading-skills.md)

- 一句话: 印度 NSE 波段交易技能 2 个：图表读法与规则化波段交易计划。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dev-yashrakesh/nse-swing-trading-skills
- 调用: 未安装，收藏备查

### [dickwu/apple-design-skill（Apple HIG 设计评审单技能）](cards/external-collection/dickwu-apple-design-skill.md)

- 一句话: 按 Apple 人机界面指南（HIG）评审 UI/UX 的单技能：排版、配色、间距、布局层级、组件、深色模式与 Liquid Glass、跨平台一致性，2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dickwu/apple-design-skill
- 调用: 未安装，收藏备查

### [diffusionstudio/lottie（代码写生产级 Lottie 动画单技能）](cards/external-collection/diffusionstudio-lottie.md)

- 一句话: 用 Claude Code 或 Codex 以代码生成生产级 Lottie 动画的单技能：描述要什么动效，agent 写出可直接用的 Lottie JSON。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/diffusionstudio/lottie
- 调用: 未安装，收藏备查

### [dislop-ai/dislop（AI 味检查器技能集）](cards/external-collection/dislop-ai-dislop.md)

- 一句话: AI Slop 检查器：文档、网页 UI、幻灯片与核查 5 个技能，插拔式编辑与产物检查。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/dislop-ai/dislop
- 调用: 未安装，收藏备查

### [dmoreq/agent-grimoire（跨 harness 可移植 AGENTS.md 内核与技能包）](cards/external-collection/dmoreq-agent-grimoire.md)

- 一句话: 可移植的 AGENTS.md 内核与技能包：同一套技能跑在 Grok、Codex、Zed、OpenCode、Antigravity、ZCode 上，共 43 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/dmoreq/agent-grimoire
- 调用: 未安装，收藏备查

### [dofy/awesome-fun-skills（好玩技能清单）](cards/external-collection/dofy-awesome-fun-skills.md)

- 一句话: 一份精选的好玩、有态度、带玩心的 Agent Skills 清单。
- 来源: 外部
- 许可: CC0-1.0
- 位置: https://github.com/dofy/awesome-fun-skills
- 调用: 未安装，收藏备查

### [dogum/procedural-art（代码程序化艺术技能）](cards/external-collection/dogum-procedural-art.md)

- 一句话: 用代码做程序化艺术的技能：真实的山、玻璃与油画都由代码生成，共 3 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/dogum/procedural-art
- 调用: 未安装，收藏备查

### [doorlessai/explainer-video（爆款讲解频道风格复刻单技能）](cards/external-collection/doorlessai-explainer-video.md)

- 一句话: 用纯 Three.js 与 Canvas 代码复刻 100+ 爆款 YouTube 3D 与动画频道的视觉风格，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/doorlessai/explainer-video
- 调用: 未安装，收藏备查

### [doorlessai/stickman-video-director（火柴人视频导演单技能）](cards/external-collection/doorlessai-stickman-video-director.md)

- 一句话: 把任意脚本变成带配音字幕的火柴人动画视频，面向无脸 YouTube、Shorts 与 TikTok，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/doorlessai/stickman-video-director
- 调用: 未安装，收藏备查

### [dososo/blcaptain-book-pages（书页图文排版单技能）](cards/external-collection/dososo-blcaptain-book-pages.md)

- 一句话: 把一篇文章排成像书刊内页的多页图片，16 套版式，可发 X 和小红书。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/dososo/blcaptain-book-pages
- 调用: 未安装，收藏备查

### [dream-num/univer-sdk-skills（Univer 集成开发技能）](cards/external-collection/dream-num-univer-sdk-skills.md)

- 一句话: 面向 AI agent 的 Univer 开发者技能：集成、扩展与开发的准确指引，共 4 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/dream-num/univer-sdk-skills
- 调用: 未安装，收藏备查

### [dreammis/social-auto-upload（社媒自动上传技能）](cards/external-collection/dreammis-social-auto-upload.md)

- 一句话: 自动化上传视频到社交媒体的技能集：抖音、小红书、视频号、TikTok、YouTube、B站等，共 18 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/dreammis/social-auto-upload
- 调用: 未安装，收藏备查

### [driftproofhq/driftproof（Agent 技能持续验证）](cards/external-collection/driftproofhq-driftproof.md)

- 一句话: 持续的、绑定模型版本的 agent 技能验证：跑技能的 eval 套件（带与不带技能各一遍），产出哈希验证的带日期收据与置信区间。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/driftproofhq/driftproof
- 调用: 未安装，收藏备查

### [ducquocai/quoc-studio（Agent 自测自审技能集）](cards/external-collection/ducquocai-quoc-studio.md)

- 一句话: 不用盯着 AI 干活：它先自测、自审再交付，面向 Claude Code、Codex 与 OpenCode，共 45 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ducquocai/quoc-studio
- 调用: 未安装，收藏备查

### [e1dred/agent-skills（桌面应用驱动技能）](cards/external-collection/e1dred-agent-skills.md)

- 一句话: 让 agent 动手操作桌面应用的技能：CAD、演示文稿、办公套件、图片处理，共 7 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/e1dred/agent-skills
- 调用: 未安装，收藏备查

### [e2e-inc/e2e（新一代端到端测试框架技能）](cards/external-collection/e2e-inc-e2e.md)

- 一句话: 新一代 Web 与移动端端到端测试框架附带技能：e2e、migrate-to-e2e、create-verification-skill 等，共 14 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/e2e-inc/e2e
- 调用: 未安装，收藏备查

### [eduair94/cambio-uruguay（乌拉圭价格与汇率技能）](cards/external-collection/eduair94-cambio-uruguay.md)

- 一句话: 乌拉圭汇率、租房、二手车与价格查询：公开 API、远程 MCP 与 Agent Skill，树内 3 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/eduair94/cambio-uruguay
- 调用: 未安装，收藏备查

### [egguy886/h3-drama-kit（MiniMax H3 AI 短剧全流程技能）](cards/external-collection/egguy886-h3-drama-kit.md)

- 一句话: 端到端 AI 短剧流水线技能：剧本→素材→分镜提示词→质检→AutoDL 生成→审片→后期，从 60 集实战生产里提炼的方法，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/egguy886/h3-drama-kit
- 调用: 未安装，收藏备查

### [eigent-ai/eigent（开源 Cowork 桌面，附带示例技能）](cards/external-collection/eigent-ai-eigent.md)

- 一句话: 开源的 Cowork 桌面（Claude Cowork / Codex 的本地免费替代），附带 6 个示例技能：docx、pdf、pptx、xlsx 文档技能，另加 skill-creator 与 skill-security-auditor。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/eigent-ai/eigent
- 调用: 未安装，收藏备查

### [elayadesign/ai-design-skills（落地页设计技能）](cards/external-collection/elayadesign-ai-design-skills.md)

- 一句话: 产品设计师的落地页设计技能：先问 offer、买家与唯一行动，再按一套严格的视觉系统出营销页。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/elayadesign/ai-design-skills
- 调用: 未安装，收藏备查

### [elder-plinius/CL4R1T4S（各家 AI 泄露系统提示词合集）](cards/external-collection/elder-plinius-cl4r1t4s.md)

- 一句话: 自称泄露的各家 AI 系统提示词合集：ChatGPT、Claude、Gemini、Grok、Perplexity、Cursor、Lovable、Replit 等，按厂商分目录存放的提示词文本，仓库内无 SKILL.md，不是技能包。
- 来源: 外部
- 许可: AGPL-3.0
- 位置: https://github.com/elder-plinius/CL4R1T4S
- 调用: 未安装，收藏备查

### [elementalsouls/Claude-BugHunter（漏洞赏金与红队 82 技能包）](cards/external-collection/elementalsouls-claude-bughunter.md)

- 一句话: Claude Code 漏洞猎手技能包：82 个技能、15 条斜杠命令、681 个已披露报告模式，覆盖 24 类核心漏洞。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/elementalsouls/Claude-BugHunter
- 调用: 未安装，收藏备查

### [elrazez/deepen（任务改写成专业提示词）](cards/external-collection/elrazez-deepen.md)

- 一句话: 动手前先把任务改写成顶级专业人士会写的那种提示词：/deepen 一个指令，覆盖 Claude、Codex、Cursor、Gemini CLI 等约 80 个 agent，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/elrazez/deepen
- 调用: 未安装，收藏备查

### [elvarofficial/teardown（任意机器转 3D 可拆解模拟器技能）](cards/external-collection/elvarofficial-teardown.md)

- 一句话: 一个 Claude Code 技能，把任意机器变成可以拆开的 3D 模拟器，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/elvarofficial/teardown
- 调用: 未安装，收藏备查

### [emilkowalski/skills（设计师与工程师的动画技能）](cards/external-collection/emilkowalski-skills.md)

- 一句话: Emil Kowalski 的设计与动画技能：动效词汇、编排、手势、动画性能与评审，共 19 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/emilkowalski/skills
- 调用: 未安装，收藏备查

### [eprouveze/claude-skills（通用日常技能集）](cards/external-collection/eprouveze-claude-skills.md)

- 一句话: 通用日常技能集 19 个：写作、评审、会议准备、Gmail 附件、关键词研究、计划复盘等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/eprouveze/claude-skills
- 调用: 未安装，收藏备查

### [ergrelet/windiff（Windows 二进制版本差异分析技能）](cards/external-collection/ergrelet-windiff.md)

- 一句话: 比较不同版本 Windows 二进制的符号、类型与系统调用信息，附 1 个版本差异分析技能。
- 来源: 外部
- 许可: GPL-3.0
- 位置: https://github.com/ergrelet/windiff
- 调用: 未安装，收藏备查

### [ericosiu/ai-marketing-skills（AI 营销技能集）](cards/external-collection/ericosiu-ai-marketing-skills.md)

- 一句话: 开源 AI 营销技能 47 个：增长实验、销售管道、内容运营、出海、SEO 与财务自动化。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ericosiu/ai-marketing-skills
- 调用: 未安装，收藏备查

### [erkamyaman/rust-anything（分段重写 Rust 技能）](cards/external-collection/erkamyaman-rust-anything.md)

- 一句话: 把应用一段段重写成 Rust，每步对照原版验证行为一致的单技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/erkamyaman/rust-anything
- 调用: 未安装，收藏备查

### [erkamyaman/unslop-anything（去 AI 味界面技能）](cards/external-collection/erkamyaman-unslop-anything.md)

- 一句话: 找出并修掉移动应用、Web 应用与网站里一眼 AI 味的界面与体验。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/erkamyaman/unslop-anything
- 调用: 未安装，收藏备查

### [escoffier-labs/brigade（Brigade 编码 agent 工作栈）](cards/external-collection/escoffier-labs-brigade.md)

- 一句话: 让编码 agent 在任何地方跑、并留下一份统一工作记录：共享任务、舰队协调与工作交接。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/escoffier-labs/brigade
- 调用: 未安装，收藏备查

### [eternityspring/shuohao-skills（AI 短剧制作技能集）](cards/external-collection/eternityspring-shuohao-skills.md)

- 一句话: AI 短剧制作的 7 个技能：小说改编大纲、角色设定、角色参考图、场景道具设定、剧本、分镜场位、分镜，一路做到可投产的分镜包。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/eternityspring/shuohao-skills
- 调用: 未安装，收藏备查

### [eugenelim/agent-ready-repo（AI 软件团队操作系统）](cards/external-collection/eugenelim-agent-ready-repo.md)

- 一句话: 从想法到上线的完整 AI 软件团队操作系统：发现→构建→发布三条同行监督循环，配精选技能、子 agent 与配置包，树内 215 个 SKILL.md（含多 harness 复本）。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/eugenelim/agent-ready-repo
- 调用: 未安装，收藏备查

### [eust-w/open-robotics-plugin（机器人 Agent 技能集）](cards/external-collection/eust-w-open-robotics-plugin.md)

- 一句话: 机器人 agent 技能（MuJoCo、感知、规划、sim2real、bring-up），简介称改编自 google-deepmind 的机器人插件，27 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/eust-w/open-robotics-plugin
- 调用: 未安装，收藏备查

### [ever-just/agentskills（深度研究与工程技能大合集）](cards/external-collection/ever-just-agentskills.md)

- 一句话: 面向文件型编码 Agent 的大合集，覆盖深度研究、OSINT、生产 Agent 审计、设计、动画、部署与技术写作。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ever-just/agentskills
- 调用: 未安装，收藏备查

### [evertrustai/claude-hunter（漏洞赏金与安全研究技能库）](cards/external-collection/evertrustai-claude-hunter.md)

- 一句话: Claude Code 漏洞赏金与安全研究技能库：208 个技能、16 条斜杠命令，覆盖 AI/LLM、API、Web、云、移动与 Web3 等 13 个安全域。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/evertrustai/claude-hunter
- 调用: 未安装，收藏备查

### [everyinfra/seo-skills（全球 SEO/GEO 技能）](cards/external-collection/everyinfra-seo-skills.md)

- 一句话: 免费的全球 SEO/GEO 技能：18 个市场门户、56 个标准库脚本、672 个黄金测试，覆盖多语言 GEO、程序化 SEO、核心网页指标与惩罚恢复。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/everyinfra/seo-skills
- 调用: 未安装，收藏备查

### [f-o-x11/deed-page-skill（deed.page 发布技能）](cards/external-collection/f-o-x11-deed-page-skill.md)

- 一句话: 一个 curl 把文件或文件夹发布成永久网址的 agent 技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/f-o-x11/deed-page-skill
- 调用: 未安装，收藏备查

### [f-tiger/verified-ai-free-tiers（AI 免费档核查单技能）](cards/external-collection/f-tiger-verified-ai-free-tiers.md)

- 一句话: AI 免费档核查单技能：1 个 SKILL.md（skills/ai-free-tiers；人工核验 700+ 工具免费档限额，附官方来源与核查日期，另有免 key MCP）。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/f-tiger/verified-ai-free-tiers
- 调用: 未安装，收藏备查

### [fahniazz/claude-shorts-skills（Claude 短视频动画技能集）](cards/external-collection/fahniazz-claude-shorts-skills.md)

- 一句话: 把电脑变成动画工作室的 4 个技能：3D 卡通故事 Shorts、逐词绿幕字幕、Minecraft 短片脚本与多 agent Minecraft 故事视频，不用 AI 视频生成器。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/fahniazz/claude-shorts-skills
- 调用: 未安装，收藏备查

### [fahniazz/shorts-studio-skills（竖屏短片工作室技能）](cards/external-collection/fahniazz-shorts-studio-skills.md)

- 一句话: 做竖屏短片的技能集：3D 动画、Minecraft 故事、逐词同步字幕，走 Remotion 与 three.js，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/fahniazz/shorts-studio-skills
- 调用: 未安装，收藏备查

### [farrashaykar/not-just-x（跨媒介去 AI 味单技能）](cards/external-collection/farrashaykar-not-just-x.md)

- 一句话: 面向各种媒介的去 AI 味与人性化技能，支持英文、印尼文与中文（beta）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/farrashaykar/not-just-x
- 调用: 未安装，收藏备查

### [fcakyon/claude-codex-settings（Claude Code / Codex 配置与插件集）](cards/external-collection/fcakyon-claude-codex-settings.md)

- 一句话: 久经实战的 Claude Code、OpenAI Codex、Cursor 配置、插件、hooks 与 agents，支持 Kimi、MiniMax、GLM API，树内 153 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/fcakyon/claude-codex-settings
- 调用: 未安装，收藏备查

### [feimacode/open-design-agent-kit（专业级 UI 设计技能包）](cards/external-collection/feimacode-open-design-agent-kit.md)

- 一句话: 把专业级 UI 设计装进你已在用的编码 agent：自称 270+ 设计技能、150+ 品牌设计系统、160+ 可混搭示例，适配 Copilot Chat、Claude Code、Codex、Cursor。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/feimacode/open-design-agent-kit
- 调用: 未安装，收藏备查

### [felipe-venturini/alembra（Obsidian AI 第二大脑技能集）](cards/external-collection/felipe-venturini-alembra.md)

- 一句话: 免费开源的 Obsidian AI 第二大脑（原 Mind++）：会议记录、任务、每日简报、周回顾，作 Claude Code / Codex 插件或 AGENTS.md agent 使用。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/felipe-venturini/alembra
- 调用: 未安装，收藏备查

### [felipebasurto/unslop-ui（去 AI 味界面技能）](cards/external-collection/felipebasurto-unslop-ui.md)

- 一句话: 去 AI 味界面单技能：砍掉界面文案与图表里的 AI 痕迹——眉题、编号、机器人式解释、装饰图标、徽章与状态圆点，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/felipebasurto/unslop-ui
- 调用: 未安装，收藏备查

### [ffroliva/gflow-cli（Google Flow 视频与出图技能）](cards/external-collection/ffroliva-gflow-cli.md)

- 一句话: Google Flow 的 MCP 服务器与 CLI 附带技能：用 Veo 3.1、Omni 生成视频，用 Nano Banana、Imagen 出图，共 22 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ffroliva/gflow-cli
- 调用: 未安装，收藏备查

### [figma/mcp-server-guide（Figma 官方 MCP 技能指南）](cards/external-collection/figma-mcp-server-guide.md)

- 一句话: Figma 官方的 MCP 服务器使用指南与技能集：设计转代码、代码生成设计、设计系统库、Code Connect、FigJam、Slides、动效、着色器、SwiftUI 等，19 个技能×2 位置共 38 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（仓库未声明 SPDX；Figma Developer Terms 适用）
- 位置: https://github.com/figma/mcp-server-guide
- 调用: 未安装，收藏备查

### [finolabs/finolabs-vibecode（AI 编码 agent 工程实践技能）](cards/external-collection/finolabs-finolabs-vibecode.md)

- 一句话: 一套 AI 编码 agent 的工程实践：路由、委派、评审门禁与核验，覆盖 Claude Code、Codex 与 Antigravity，共 20 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/finolabs/finolabs-vibecode
- 调用: 未安装，收藏备查

### [firecrawl/cli（Firecrawl 网页工具技能集）](cards/external-collection/firecrawl-cli.md)

- 一句话: Firecrawl 官方 CLI 与 agent 技能：搜索、抓取、解析、爬取、建站图、交互、监测与研究索引，13 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/firecrawl/cli
- 调用: 未安装，收藏备查

### [firecrawl/firecrawl-workflows（Firecrawl 工作流技能集）](cards/external-collection/firecrawl-firecrawl-workflows.md)

- 一句话: Firecrawl 官方工作流技能集：SEO 审计、竞品情报、线索挖掘、深度研究、知识库等，共 19 个 SKILL.md。
- 来源: 外部
- 许可: ISC
- 位置: https://github.com/firecrawl/firecrawl-workflows
- 调用: 未安装，收藏备查

### [flatmoonsociety/team-lead（多 Agent 编码领队技能集）](cards/external-collection/flatmoonsociety-team-lead.md)

- 一句话: 面向 T3 Code 的多 Agent 编码技能：领队按任务选模型、协调并行工作、用独立评审者验证改动。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/flatmoonsociety/team-lead
- 调用: 未安装，收藏备查

### [flaviomartil/herdr-jev（Herdr 的 Jev 多模型分诊插件）](cards/external-collection/flaviomartil-herdr-jev.md)

- 一句话: Jev 驱动的多模型分诊与 Triad 编排插件（面向 Herdr 与 AI-Harness），2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/flaviomartil/herdr-jev
- 调用: 未安装，收藏备查

### [fliqrlabs/instagram-creator-skills（Instagram 创作者技能包）](cards/external-collection/fliqrlabs-instagram-creator-skills.md)

- 一句话: 30 个 Instagram 创作者技能：爆款钩子、Reel 脚本、文案、轮播图与评论转私信玩法，33 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/fliqrlabs/instagram-creator-skills
- 调用: 未安装，收藏备查

### [floohubAI/worklog（工作日志单技能）](cards/external-collection/floohubai-worklog.md)

- 一句话: 工作日志单技能，skills/worklog 下 1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/floohubAI/worklog
- 调用: 未安装，收藏备查

### [flyboy-byte/toolbox（PCB/F-Droid/PR 等技能工具箱）](cards/external-collection/flyboy-byte-toolbox.md)

- 一句话: Claude Code 技能工具箱：PCB 设计、F-Droid、上游 PR、项目规划、README、磁盘清理，另带 Linux 修补与小工具。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/flyboy-byte/toolbox
- 调用: 未安装，收藏备查

### [formationlane/llc-fees-skill（美国 LLC 费用技能）](cards/external-collection/formationlane-llc-fees-skill.md)

- 一句话: 查美国各州 LLC 费用与年报截止日期的 agent 技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/formationlane/llc-fees-skill
- 调用: 未安装，收藏备查

### [fortuneflick/agentisend-claude-plugin（AgentiSend 技能插件）](cards/external-collection/fortuneflick-agentisend-claude-plugin.md)

- 一句话: AgentiSend 的 agent 技能与插件：Claude Code / Cursor / Grok Build 的插件清单与托管 MCP 服务器，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/fortuneflick/agentisend-claude-plugin
- 调用: 未安装，收藏备查

### [fortunto2/solo-factory（独立开发者创业流水线）](cards/external-collection/fortunto2-solo-factory.md)

- 一句话: 一人公司的整条流水线——调研、验证、脚手架、搭建、规划、构建、部署、上线、复盘，51 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/fortunto2/solo-factory
- 调用: 未安装，收藏备查

### [fournarin/claymation（黏土定格动画单技能）](cards/external-collection/fournarin-claymation.md)

- 一句话: 用 three.js 做定格黏土场景、循环动画、网页与游戏的 agent 单技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/fournarin/claymation
- 调用: 未安装，收藏备查

### [francosae/maneki-vfx（Godot 游戏特效技能）](cards/external-collection/francosae-maneki-vfx.md)

- 一句话: Godot 4 游戏特效技能：用 JSON 写特效、编译成 GLSL，Godot 插件 + agent 技能一体，共 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/francosae/maneki-vfx
- 调用: 未安装，收藏备查

### [frankchu91/elemental-agent-skills（三元素 Agent 技能）](cards/external-collection/frankchu91-elemental-agent-skills.md)

- 一句话: 设计原则、项目目标、实证研究三个技能组成自主 Agent 的闭环。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/frankchu91/elemental-agent-skills
- 调用: 未安装，收藏备查

### [frontmost-ai/aeo-skills（AEO 技能集）](cards/external-collection/frontmost-ai-aeo-skills.md)

- 一句话: Frontmost AI 的 AEO（AI 引擎优化）技能集：查品牌在 ChatGPT 等 AI 应用里的提及与排名、找竞品缺口、起草问答页与外联内容，树内 20 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/frontmost-ai/aeo-skills
- 调用: 未安装，收藏备查

### [fulfillbot/product-sourcing-fulfillment（中国采购技能）](cards/external-collection/fulfillbot-product-sourcing-fulfillment.md)

- 一句话: 中国采购 sourcing 技能：对接 Fulfillbot.com 的 MCP 服务器与 AI 技能，帮 agent 走通找货、比价与下单。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/fulfillbot/product-sourcing-fulfillment
- 调用: 未安装，收藏备查

### [gaia-harness/gaia（严肃型 Claude Code Harness）](cards/external-collection/gaia-harness-gaia.md)

- 一句话: 严肃型 Claude Code harness：先写规格、每次提交过门禁、每次合并过代码审计团队，共 23 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/gaia-harness/gaia
- 调用: 未安装，收藏备查

### [galleonlabs/hypergrok-trading-desk（Hyperliquid 交易台技能集）](cards/external-collection/galleonlabs-hypergrok-trading-desk.md)

- 一句话: 给 AI agent 的 Hyperliquid 交易台：七个 desk 角色、17 个 SKILL.md，研究无需 key，执行需钱包。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/galleonlabs/hypergrok-trading-desk
- 调用: 未安装，收藏备查

### [gamedev-skills/awesome-gamedev-agent-skills（游戏开发技能包）](cards/external-collection/gamedev-skills-awesome-gamedev-agent-skills.md)

- 一句话: 给 AI 编码 agent 的游戏开发技能包：79 个游戏开发技能加一个路由器，覆盖 Godot、Unity、Unreal、Roblox、three.js、Phaser 等 12 个引擎。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- 调用: 未安装，收藏备查

### [garrytan/gstack（Garry Tan 的 Claude Code 配置）](cards/external-collection/garrytan-gstack.md)

- 一句话: YC 总裁 Garry Tan 的整套 Claude Code 配置：23 个工具分别扮演 CEO、设计师、工程经理、发布经理、文档工程师与 QA。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/garrytan/gstack
- 调用: 未安装，收藏备查

### [gencraft-labs/skills（AI 媒体生成技能集）](cards/external-collection/gencraft-labs-skills.md)

- 一句话: AI 媒体生成技能集：AI 出图、视频生成、图生视频、音乐、虚拟形象、唇形同步、人脸替换等 33 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/gencraft-labs/skills
- 调用: 未安装，收藏备查

### [genfeedai/skills（内容创作与广告技能集）](cards/external-collection/genfeedai-skills.md)

- 一句话: 面向内容创作、SEO、广告、图片提示词与策略的 AI 技能集，含广告、品牌等主题 bundles。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/genfeedai/skills
- 调用: 未安装，收藏备查

### [gengwg/skills（npx 可装技能集）](cards/external-collection/gengwg-skills.md)

- 一句话: 一组偏运维排障的 agent 技能，可用 npx skills add 安装，35 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/gengwg/skills
- 调用: 未安装，收藏备查

### [getaero-io/gtm-eng-skills（GTM 工程技能集）](cards/external-collection/getaero-io-gtm-eng-skills.md)

- 一句话: 10 个 GTM agent 技能：瀑布式邮箱补全、TAM 构建、信号发现、换岗检测与出站自动化，走 Deepline CLI。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/getaero-io/gtm-eng-skills
- 调用: 未安装，收藏备查

### [getcargohq/cargo-skills（GTM 工程技能集）](cards/external-collection/getcargohq-cargo-skills.md)

- 一句话: 给 AI 编码 agent 的 GTM（市场进入）工程技能：建潜客名单、跑外联、搭增长流程，共 20 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/getcargohq/cargo-skills
- 调用: 未安装，收藏备查

### [getmykhan/translator-in-chief（翻译总管技能）](cards/external-collection/getmykhan-translator-in-chief.md)

- 一句话: 用母语写、一次出多语的翻译技能 5 个：搭建、翻译、优化、查看与迁移。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/getmykhan/translator-in-chief
- 调用: 未安装，收藏备查

### [giostriquer/on-n-off（Claude Code 开关管理桌面应用附带技能）](cards/external-collection/giostriquer-on-n-off.md)

- 一句话: 管理 Claude Code 开关的 Windows/macOS 桌面应用，仓内附带 1 个发布版本技能（release-version）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/giostriquer/on-n-off
- 调用: 未安装，收藏备查

### [github/awesome-copilot（Copilot 社区合集）](cards/external-collection/github-awesome-copilot.md)

- 一句话: GitHub 官方社区合集：帮你用好 GitHub Copilot 的指令、agent、技能与配置，树内含 465 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/github/awesome-copilot
- 调用: 未安装，收藏备查

### [github/spec-kit（GitHub 规格驱动开发工具包）](cards/external-collection/github-spec-kit.md)

- 一句话: GitHub 官方的规格驱动开发工具包：specify CLI + 规格、规划、任务、实现流程，附 2 个 agent 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/github/spec-kit
- 调用: 未安装，收藏备查

### [glebis/claude-skills（个人 Agent 技能大合集）](cards/external-collection/glebis-claude-skills.md)

- 一句话: 增强 AI 工作流的 Agent 技能合集：会议流水线、研究、图像生成、TDD、发布、个人分析与 Claude Code 运维等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/glebis/claude-skills
- 调用: 未安装，收藏备查

### [gnawbit/tabretake（可重复 Web 演示与 GIF 录制单技能）](cards/external-collection/gnawbit-tabretake.md)

- 一句话: 用可编辑 JSON 步骤或已有录屏，做出可重复的 Web 应用演示、README GIF 与 9:16 视频：本地 CLI + Claude Code agent 技能，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/gnawbit/tabretake
- 调用: 未安装，收藏备查

### [google-labs-code/stitch-skills（Google Labs Stitch 设计与构建技能）](cards/external-collection/google-labs-code-stitch-skills.md)

- 一句话: Google Labs 的 Stitch 技能库：设计生成、代码转设计、React 组件、Remotion 与 shadcn UI，共 16 个技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/google-labs-code/stitch-skills
- 调用: 未安装，收藏备查

### [google/elephant-goldfish-model（Google 规格驱动开发方法 + 技能集）](cards/external-collection/google-elephant-goldfish-model.md)

- 一句话: Google 的规格驱动开发方法：先写规格、评审对齐，再让 agent 按规格实现，附 14 个配套技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/google/elephant-goldfish-model
- 调用: 未安装，收藏备查

### [google/skills（Google 官方 Agent Skills 库）](cards/external-collection/google-skills.md)

- 一句话: Google 官方的 Agent Skills 库：覆盖 Google 产品与技术——广告、Analytics、云、Agent Platform 等，共 209 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/google/skills
- 调用: 未安装，收藏备查

### [gosom/google-maps-scraper（Google Maps 抓取技能）](cards/external-collection/gosom-google-maps-scraper.md)

- 一句话: 从 Google Maps 抓取地点数据的 Go 工具，附带一个 agent 技能：按名称、地址、电话、网址、评分、评论数、经纬度、邮箱等字段结构化提取。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/gosom/google-maps-scraper
- 调用: 未安装，收藏备查

### [gosuda/The-Dalcom-Skills（编码 Agent 软件工厂技能集）](cards/external-collection/gosuda-the-dalcom-skills.md)

- 一句话: 有主见的编码 agent 软件工厂：先定不变量、设约束，再提一个改动并检查结果，树内 321 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/gosuda/The-Dalcom-Skills
- 调用: 未安装，收藏备查

### [gouzikit/claude-defender（Claude 多账号隔离单技能）](cards/external-collection/gouzikit-claude-defender.md)

- 一句话: Claude / Claude Code 多账号防封与隔离的 Agent 技能加零依赖 CLI。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/gouzikit/claude-defender
- 调用: 未安装，收藏备查

### [greensock/gsap-skills（GSAP 官方动画技能）](cards/external-collection/greensock-gsap-skills.md)

- 一句话: GSAP 官方出品的 AI 动画技能：教编码 agent 正确用 GSAP 写动画，含核心、时间轴、插件、ScrollTrigger、React、框架与性能，共 8 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/greensock/gsap-skills
- 调用: 未安装，收藏备查

### [grimesprg/Paper-Review-And-Digest（论文评审与摘要双技能）](cards/external-collection/grimesprg-paper-review-and-digest.md)

- 一句话: 读一篇论文的两个技能：确定性 GRADE 评审加 CrossRef 核查、内容摘要，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/grimesprg/Paper-Review-And-Digest
- 调用: 未安装，收藏备查

### [guaikei/douyin-reply（抖音评论回复数据技能）](cards/external-collection/guaikei-douyin-reply.md)

- 一句话: 抖音评论回复数据技能：回复列表与回复数按需取回，评论结果返回 reply_comment / reply_comment_total，公开数据只读，输出结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/douyin-reply
- 调用: 未安装，收藏备查

### [guaikei/dy-diagnosis（抖音账号诊断技能）](cards/external-collection/guaikei-dy-diagnosis.md)

- 一句话: 抖音账号诊断技能：博主作品、作品表现、评论反馈与对标账号，只读公开数据，另支持用户与达人搜索、公域获客与竞品分析，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/dy-diagnosis
- 调用: 未安装，收藏备查

### [guaikei/ks-diagnosis（快手账号诊断技能）](cards/external-collection/guaikei-ks-diagnosis.md)

- 一句话: 快手账号诊断技能：博主作品、作品表现、评论反馈与对标账号，只读公开数据，为账号诊断提供结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/ks-diagnosis
- 调用: 未安装，收藏备查

### [guaikei/ks-video（快手视频数据单技能）](cards/external-collection/guaikei-ks-video.md)

- 一句话: 快手视频作品数据单技能：关键词搜索、作品详情、博主作品、互动数据，公开数据只读，输出结构化 JSON。
- 来源: 外部
- 许可: 未标注
- 位置: https://github.com/guaikei/ks-video
- 调用: 未安装，收藏备查

### [guaikei/kuaishou-reply（快手评论回复数据技能）](cards/external-collection/guaikei-kuaishou-reply.md)

- 一句话: 快手评论回复数据技能：回复数按需取回，评论结果返回 sub_comment_count，公开数据只读，输出结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/kuaishou-reply
- 调用: 未安装，收藏备查

### [guaikei/tiktok-reply（TikTok 评论回复数据技能）](cards/external-collection/guaikei-tiktok-reply.md)

- 一句话: TikTok 评论回复数据技能：回复数按需取回，评论结果返回 reply_comment_total，公开数据只读，输出多语言结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/tiktok-reply
- 调用: 未安装，收藏备查

### [guaikei/tt-diagnosis（TikTok 账号诊断技能）](cards/external-collection/guaikei-tt-diagnosis.md)

- 一句话: TikTok 账号诊断技能：博主作品、作品表现、评论反馈与对标账号，只读公开数据，输出多语言结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/tt-diagnosis
- 调用: 未安装，收藏备查

### [guaikei/tt-video（TikTok 视频数据单技能）](cards/external-collection/guaikei-tt-video.md)

- 一句话: TikTok 视频作品数据单技能：关键词搜索、作品详情、博主作品、互动数据，公开数据只读，输出结构化 JSON。
- 来源: 外部
- 许可: 未标注
- 位置: https://github.com/guaikei/tt-video
- 调用: 未安装，收藏备查

### [guaikei/weibo-reply（微博评论回复数据技能）](cards/external-collection/guaikei-weibo-reply.md)

- 一句话: 微博评论回复数据技能：热搜榜、关键词搜索、单条微博评论，公开数据只读，输出结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/weibo-reply
- 调用: 未安装，收藏备查

### [guaikei/xhs-diagnosis（小红书账号诊断技能）](cards/external-collection/guaikei-xhs-diagnosis.md)

- 一句话: 小红书账号诊断技能：博主作品、作品表现、评论反馈与对标账号，只读公开数据，为账号诊断提供结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/xhs-diagnosis
- 调用: 未安装，收藏备查

### [guaikei/xhs-engine（小红书引擎单技能）](cards/external-collection/guaikei-xhs-engine.md)

- 一句话: 小红书引擎单技能，根目录 1 个 SKILL.md；同作者诊断与回复数据系列已收录在先。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/xhs-engine
- 调用: 未安装，收藏备查

### [guaikei/xiao-hong-shu-reply（小红书评论回复数据技能）](cards/external-collection/guaikei-xiao-hong-shu-reply.md)

- 一句话: 小红书评论回复数据技能：回复列表按需取回，评论结果返回 sub_comments，公开数据只读，输出结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/xiao-hong-shu-reply
- 调用: 未安装，收藏备查

### [guaikei/xiaohongshu-reply（小红书评论回复数据技能）](cards/external-collection/guaikei-xiaohongshu-reply.md)

- 一句话: 小红书评论回复数据技能：回复列表按需取回，评论结果返回 sub_comments，公开数据只读，输出结构化 JSON，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/guaikei/xiaohongshu-reply
- 调用: 未安装，收藏备查

### [guanmo-ai/guanmo-studio（观默工作室 · 产品宣传片）](cards/external-collection/guanmo-ai-guanmo-studio.md)

- 一句话: 本地产品宣传片制作项目：给它一份产品配置（或产品地址），按内置模板「卡片转盘 Card Carousel」产出 15 秒 1920×1080 60fps 横版短片，另可导出六段分轨剪辑素材。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/guanmo-ai/guanmo-studio
- 调用: 未安装，收藏备查

### [gusfeliciano/kitbag（Claude Code 项目记忆库与工作流技能集）](cards/external-collection/gusfeliciano-kitbag.md)

- 一句话: 给 Claude Code 的项目记忆库，配读写更新记忆的工作流技能，可作插件或复制进项目。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/gusfeliciano/kitbag
- 调用: 未安装，收藏备查

### [h4ckf0r0day/obscura（AI agent 专用无头浏览器技能）](cards/external-collection/h4ckf0r0day-obscura.md)

- 一句话: 给 AI agent 与网页抓取用的无头浏览器，附 1 个同名 agent 技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/h4ckf0r0day/obscura
- 调用: 未安装，收藏备查

### [haalp/paint2blood（多语言移植到 Blood 单技能）](cards/external-collection/haalp-paint2blood.md)

- 一句话: 把 Python、Go、TypeScript、Rust 代码移植到 Blood 并逐函数检查、做基准、与原版对照验证。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/haalp/paint2blood
- 调用: 未安装，收藏备查

### [hany202507/finance-ai-skills（韩国会计·税务技能）](cards/external-collection/hany202507-finance-ai-skills.md)

- 一句话: 韩国会计师·税务师用的 Claude Code 技能：法人税、附加税、转让所得税、源泉税申报核查，现金流量表、租赁、决算与外部审计，共 17 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hany202507/finance-ai-skills
- 调用: 未安装，收藏备查

### [haoming-luo/agentfem（AI 原生有限元平台）](cards/external-collection/haoming-luo-agentfem.md)

- 一句话: AI 原生开源有限元平台，连接工程、计算、数据与 AI，附带 2 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/haoming-luo/agentfem
- 调用: 未安装，收藏备查

### [hariharanvisves/indian-market-skills（印度市场技能集）](cards/external-collection/hariharanvisves-indian-market-skills.md)

- 一句话: 面向印度市场的 agent 技能与评审 agent：资本利得税、个税申报、F&O、NSE 数据、回测与券商 API，共 22 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hariharanvisves/indian-market-skills
- 调用: 未安装，收藏备查

### [haroldjeshua/agent-skills（个人 Agent 技能集）](cards/external-collection/haroldjeshua-agent-skills.md)

- 一句话: 作者个人的 agent 技能集，目前偏设计方向：反平均化设计、版式构图与 AI 味审计。
- 来源: 外部
- 许可: 未标注（仓库未声明 SPDX）
- 位置: https://github.com/haroldjeshua/agent-skills
- 调用: 未安装，收藏备查

### [heartleo/zlib（Z-Library 命令行工具）](cards/external-collection/heartleo-zlib.md)

- 一句话: Z-Library 的命令行工具：在终端里搜书、下载，推送到 Kindle 与微信读书，并通过 MCP 与插件让 AI agent 直接代办找书下书。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/heartleo/zlib
- 调用: 未安装，收藏备查

### [heliocosta-dev/revenue-centric-design（收益导向设计技能）](cards/external-collection/heliocosta-dev-revenue-centric-design.md)

- 一句话: 101 条收益导向设计原则：产品设计、转化与行为科学，写成单个可调用的 Claude Code 技能。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/heliocosta-dev/revenue-centric-design
- 调用: 未安装，收藏备查

### [herdrdev/herdr（编码 Agent 终端复用器技能）](cards/external-collection/herdrdev-herdr.md)

- 一句话: 让编码 agent 住进终端复用器 Herdr 的技能：多窗格并行跑 Claude、Codex 等 agent，通宵干活也不丢进度，可交付技能 1 个。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/herdrdev/herdr
- 调用: 未安装，收藏备查

### [hermes-labs-ai/lintlang（Agent 指令 linter 技能）](cards/external-collection/hermes-labs-ai-lintlang.md)

- 一句话: 给 agent 指令、系统提示与 MCP 工具定义的 linter：扫 AGENTS.md / CLAUDE.md / SKILL.md，标记无界重试、含糊工具描述与 schema 缺口；树内 16 个 SKILL.md 含示例与测试夹具。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/hermes-labs-ai/lintlang
- 调用: 未安装，收藏备查

### [hesreallyhim/awesome-claude-code（Claude Code 资源清单）](cards/external-collection/hesreallyhim-awesome-claude-code.md)

- 一句话: 清单型合集：人工精选的 Claude Code 资源总汇——技能、配置、工具与教程的索引。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/hesreallyhim/awesome-claude-code
- 调用: 未安装，收藏备查

### [heydamir/unslop（去 AI 味界面技能）](cards/external-collection/heydamir-unslop.md)

- 一句话: 把 vibecoding 出来的、一眼 AI 味的界面改成真正设计过的界面，单技能。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/heydamir/unslop
- 调用: 未安装，收藏备查

### [heygen-com/hyperframes（HTML 写视频技能集）](cards/external-collection/heygen-com-hyperframes.md)

- 一句话: 写 HTML 就能渲染成视频的 agent 向引擎，附带一套视频技能：字幕叠加、更新日志视频、动效信条、超大光标、接缝工艺、Figma 导入、Remotion 迁移、任意视频逆向、幻灯片与风格采样等。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/heygen-com/hyperframes
- 调用: 未安装，收藏备查

### [hezhongtang/annotation-everything（本机逐页审阅批注技能）](cards/external-collection/hezhongtang-annotation-everything.md)

- 一句话: 本机逐页审阅与批注工具：报告和讲稿对照、批注提交与 Agent 改稿，中英双语，支持 Agent Skills 开放标准的 Agent。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/hezhongtang/annotation-everything
- 调用: 未安装，收藏备查

### [hfadhlullah/kaizen（先审计划再动手的 agent 流程）](cards/external-collection/hfadhlullah-kaizen.md)

- 一句话: AI agent 先给你看计划再动手、第二个 agent 再检查做完的结果，另含 UI/UX、书、deck 与视频等媒体技能，7 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hfadhlullah/kaizen
- 调用: 未安装，收藏备查

### [hi-harness/hi-harness（个人 Agent Harness）](cards/external-collection/hi-harness-hi-harness.md)

- 一句话: 把 harness 变成记得你的目标、主动跟进的个人 agent，树内 5 个 SKILL.md（含目标与主题构建等内置技能）。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/hi-harness/hi-harness
- 调用: 未安装，收藏备查

### [hieuday88/claude-image（Antigravity CLI 出图技能）](cards/external-collection/hieuday88-claude-image.md)

- 一句话: Claude Code 出图技能：经 Antigravity CLI（agy）调用 Google 的 Gemini 图像模型出图，不用付费 API key。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/hieuday88/claude-image
- 调用: 未安装，收藏备查

### [hminhphi/kicad-pcb-workflow（KiCad PCB 设计工作流技能）](cards/external-collection/hminhphi-kicad-pcb-workflow.md)

- 一句话: KiCad PCB 设计的 Agent 技能（Claude Code、Codex、OpenCode、Antigravity）：配合 KiCad MCP 服务器做工作流、脚本、自布线、验证、电流检查与 fab 导出，共 8 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hminhphi/kicad-pcb-workflow
- 调用: 未安装，收藏备查

### [hoangsonww/Claude-Code-Agent-Monitor（Claude Code 实时监控台技能集）](cards/external-collection/hoangsonww-claude-code-agent-monitor.md)

- 一句话: Claude Code 与 Codex 的实时监控台，附带调试、发布、i18n 等 agent 技能，树内 86 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hoangsonww/Claude-Code-Agent-Monitor
- 调用: 未安装，收藏备查

### [holland-built/no-yolo（Claude Code 规则与技能集）](cards/external-collection/holland-built-no-yolo.md)

- 一句话: Claude Code 规则与技能集：先问再猜、回答简短、贵活先征求第二意见。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/holland-built/no-yolo
- 调用: 未安装，收藏备查

### [hoobnn/hoobnn-skills（中文通用 Agent 技能与插件市场）](cards/external-collection/hoobnn-hoobnn-skills.md)

- 一句话: Claude Code / Codex / opencode 通用的中文 Agent Skills 与插件市场：Git 提交等日常开发技能，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hoobnn/hoobnn-skills
- 调用: 未安装，收藏备查

### [hooosberg/SOP.md（纯文本工作流契约与 MCP）](cards/external-collection/hooosberg-sop.md.md)

- 一句话: RFC 2119 纯文本工作流契约、随时间衰减的路由与 7 工具 MCP 服务器。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hooosberg/SOP.md
- 调用: 未安装，收藏备查

### [hugohe3/ppt-master（文档转原生 PPT 技能）](cards/external-collection/hugohe3-ppt-master.md)

- 一句话: 把文档或主题变成真正的原生 PowerPoint：原生形状、转场与动画、数据图表与表格，还能配音。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hugohe3/ppt-master
- 调用: 未安装，收藏备查

### [hungphamwp/bo-anh-dien-anh-ai（一张照片做五套电影感肖像单技能）](cards/external-collection/hungphamwp-bo-anh-dien-anh-ai.md)

- 一句话: 一张照片做 5 套保持面孔的电影感肖像（40 个场景，经 Muse 运行或只取提示词），根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/hungphamwp/bo-anh-dien-anh-ai
- 调用: 未安装，收藏备查

### [huzlex/readthisplz（全文阅读单技能）](cards/external-collection/huzlex-readthisplz.md)

- 一句话: 治 LLM 不肯读完文档的毛病：强制把论文或文档全文读完。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/huzlex/readthisplz
- 调用: 未安装，收藏备查

### [iflytek/iFly-Skills（科大讯飞官方多模态技能集）](cards/external-collection/iflytek-ifly-skills.md)

- 一句话: 科大讯飞官方技能集：语音转写、OCR、翻译、校对、语音克隆 TTS 与视频翻译等多模态能力，共 11 个技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/iflytek/iFly-Skills
- 调用: 未安装，收藏备查

### [ikaijua/Awesome-AITools（AI 工具清单）](cards/external-collection/ikaijua-awesome-aitools.md)

- 一句话: 清单型合集：收集各类 AI 工具的 awesome 清单，欢迎推荐补充。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/ikaijua/Awesome-AITools
- 调用: 未安装，收藏备查

### [imagine-art/skills（ImagineArt 生成技能集）](cards/external-collection/imagine-art-skills.md)

- 一句话: 经 ImagineArt MCP 做 AI 图片、视频、配音与音效生成的插件技能集。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/imagine-art/skills
- 调用: 未安装，收藏备查

### [indie-dev-kevin/build-software（可维护软件构建技能）](cards/external-collection/indie-dev-kevin-build-software.md)

- 一句话: 《用 AI 构建可维护软件》指南的配套仓：需求、设计、执行、验收四阶段 Claude Code 技能，树内 5 个 SKILL.md 含 1 个旧版复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/indie-dev-kevin/build-software
- 调用: 未安装，收藏备查

### [inkatze/planwright（规格驱动开发自动驾驶）](cards/external-collection/inkatze-planwright.md)

- 一句话: 规格驱动开发的自动驾驶：你签字通过规格，带护栏的 agent 舰队负责构建、评审并交付 PR 草稿，你保留签字与合并权。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/inkatze/planwright
- 调用: 未安装，收藏备查

### [irinabuht12-oss/marketing-skills（49 个营销技能）](cards/external-collection/irinabuht12-oss-marketing-skills.md)

- 一句话: 49 个免费营销技能：Google Ads、Meta Ads 审计、SEO、AI 可见度、归因与预算，附 Ryze 广告 MCP 接入说明。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/irinabuht12-oss/marketing-skills
- 调用: 未安装，收藏备查

### [isatimur/catalog-md（Markdown 目录单技能）](cards/external-collection/isatimur-catalog-md.md)

- 一句话: Markdown 目录单技能，skills/catalog-md 下 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/isatimur/catalog-md
- 调用: 未安装，收藏备查

### [izlabs/tvckit（Blender 产品广告片单技能）](cards/external-collection/izlabs-tvckit.md)

- 一句话: 用照片在 Blender 里做 3D 产品广告片与产品视频的 Agent 技能。
- 来源: 外部
- 许可: GPL-3.0
- 位置: https://github.com/izlabs/tvckit
- 调用: 未安装，收藏备查

### [j3lte/dutch-data（荷兰公共数据 MCP 与技能集）](cards/external-collection/j3lte-dutch-data.md)

- 一句话: 荷兰公共数据（CBS、Politie、Tweede Kamer、Rechtspraak、wetten、Rijkswaterstaat、data.overheid.nl）给 LLM agent 用：MCP 服务器、CLI 与 Claude 技能，树内 28 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/j3lte/dutch-data
- 调用: 未安装，收藏备查

### [jacobdelljr/writing-context（个人文风写作技能）](cards/external-collection/jacobdelljr-writing-context.md)

- 一句话: 用你自己的写作样本做参照、写出风格一致内容的 AI 技能，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jacobdelljr/writing-context
- 调用: 未安装，收藏备查

### [jaemyeong-hwnag/claude-marketplaces（Claude Code 插件市场与工程规范）](cards/external-collection/jaemyeong-hwnag-claude-marketplaces.md)

- 一句话: Claude Code 插件市场：用 hooks、技能与 MCP 强制执行命名规范、GitHub 工作流、AI 测试覆盖、密钥扫描、压力测试与证据式 AI 评审，共 46 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jaemyeong-hwnag/claude-marketplaces
- 调用: 未安装，收藏备查

### [jakubkrehel/skills（界面设计 14 技能）](cards/external-collection/jakubkrehel-skills.md)

- 一句话: 帮 agent 做出好界面的技能集：排版、配色、布局、无障碍、产品文案与界面评审，共 14 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jakubkrehel/skills
- 调用: 未安装，收藏备查

### [jamcgrath/music-theory-skill（爵士电子作曲技能）](cards/external-collection/jamcgrath-music-theory-skill.md)

- 一句话: 给 Claude Code 的作曲技能 music-composer：按乐理写爵士风电子音乐，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jamcgrath/music-theory-skill
- 调用: 未安装，收藏备查

### [jamditis/claude-skills-journalism（新闻与学术技能）](cards/external-collection/jamditis-claude-skills-journalism.md)

- 一句话: 面向新闻、媒体与学术的 Claude Code 技能：事实核查、FOIA 信息公开申请、数据处理，另带一套开发工具技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jamditis/claude-skills-journalism
- 调用: 未安装，收藏备查

### [janestreet/agent_skills（Jane Street 苏格拉底家教技能）](cards/external-collection/janestreet-agent-skills.md)

- 一句话: Jane Street 官方的苏格拉底家教技能：先诊断你的水平、画一张 0–5 级技能图谱，再一问一答地教，配间隔复习与结课测评，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/janestreet/agent_skills
- 调用: 未安装，收藏备查

### [jangtrinh/design-os-3d-blender（Blender 5.2 agent 操作系统）](cards/external-collection/jangtrinh-design-os-3d-blender.md)

- 一句话: 给 Blender 5.2 的 agent 操作系统：bpy 知识库、AGENT_OK 执行契约、3D 打印生产门禁，让 agent 能动手建模并走到可打印。
- 来源: 外部
- 许可: 见上游（API 标注 NOASSERTION）
- 位置: https://github.com/jangtrinh/design-os-3d-blender
- 调用: 未安装，收藏备查

### [jarrodwatts/claude-hud（Claude Code 状态 HUD 插件）](cards/external-collection/jarrodwatts-claude-hud.md)

- 一句话: Claude Code 插件：实时显示上下文用量、活跃工具、运行中 agent 与待办进度，附 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jarrodwatts/claude-hud
- 调用: 未安装，收藏备查

### [jdadahan/soonos-dj-skills（SOONOS 免费 DJ 技能集）](cards/external-collection/jdadahan-soonos-dj-skills.md)

- 一句话: 给 Claude Code、Codex 与 AI 聊天的免费 DJ 技能：排 set、映射过渡、整理 Rekordbox 曲库、把混音笔记变成练习，共 14 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/jdadahan/soonos-dj-skills
- 调用: 未安装，收藏备查

### [jek-bao-choo/productivity-plugins（效率插件集）](cards/external-collection/jek-bao-choo-productivity-plugins.md)

- 一句话: 四个效率插件的技能集：邮件/Slack 沟通、POC 流程、产品演示、视频剪辑，共 19 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/jek-bao-choo/productivity-plugins
- 调用: 未安装，收藏备查

### [jezweb/claude-skills（全栈开发技能集）](cards/external-collection/jezweb-claude-skills.md)

- 一句话: 全栈开发技能集：Cloudflare、React、Tailwind v4、AI 出图等，树内 63 个 SKILL.md（含 archive 旧版）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jezweb/claude-skills
- 调用: 未安装，收藏备查

### [jinchenma94/jinchenma-ai-video-editing（金尘马 AI 视频剪辑）](cards/external-collection/jinchenma94-jinchenma-ai-video-editing.md)

- 一句话: 金尘马 AI 视频剪辑：从中文口播原片到纯字幕或暗黑科技风成片的一条龙 Agent Skill，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jinchenma94/jinchenma-ai-video-editing
- 调用: 未安装，收藏备查

### [jnMetaCode/superpowers-zh（superpowers 中文增强版）](cards/external-collection/jnmetacode-superpowers-zh.md)

- 一句话: obra/superpowers 的完整汉化 + 4 个中国原创技能：中文代码评审、中文提交规范、中文文档、中文 Git 工作流，共 21 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jnMetaCode/superpowers-zh
- 调用: 未安装，收藏备查

### [john-walks-slow/rabbit-skills（轻量 Coding Agent 配置套件）](cards/external-collection/john-walks-slow-rabbit-skills.md)

- 一句话: 轻量、松弛、有效的 Coding Agent 配置套件，面向中等规模 AI 原生项目开发，19 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/john-walks-slow/rabbit-skills
- 调用: 未安装，收藏备查

### [jonathanjuliani/skilldeck（JS/TS 工程技能集）](cards/external-collection/jonathanjuliani-skilldeck.md)

- 一句话: 36 个面向 JS/TS、React 与 React Native agent 的工程技能：先探测再决策，设计与工程两条线，共 37 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jonathanjuliani/skilldeck
- 调用: 未安装，收藏备查

### [jposluns/cleanlanguage（跨平台 AI 写作编辑标准）](cards/external-collection/jposluns-cleanlanguage.md)

- 一句话: 免费跨平台 AI 写作编辑标准：给 AI 写作立一套可复用的编辑规范，1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/jposluns/cleanlanguage
- 调用: 未安装，收藏备查

### [jrgilbertson/the-rookery（跨工具 AI 构建实地指南）](cards/external-collection/jrgilbertson-the-rookery.md)

- 一句话: 作者跨工具用 AI 构建的实地指南与实践技能：同一套做法跑在多个 agent 工具上，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jrgilbertson/the-rookery
- 调用: 未安装，收藏备查

### [jsconu/pmo-skills（PMO 项目管理办公室技能集）](cards/external-collection/jsconu-pmo-skills.md)

- 一句话: PMO 项目管理办公室技能集 26 个：立项、决策追踪、组合报告、周报与复盘。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/jsconu/pmo-skills
- 调用: 未安装，收藏备查

### [juninmd/skills（证据优先工程技能集）](cards/external-collection/juninmd-skills.md)

- 一句话: 证据优先工程技能集：树内 124 个 SKILL.md（含多位置复本；简介自述 39 个工程技能，从意图发现到可复现交付）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/juninmd/skills
- 调用: 未安装，收藏备查

### [justianbuilds/OpenPersonGS（单图转 3D 人像单技能）](cards/external-collection/justianbuilds-openpersongs.md)

- 一句话: 单张照片转 3D 高斯泼溅人像管线：单卡 GPU、60fps 3D 人像，附 Agent 技能、QA 扫描与离线 WebGL 查看器。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/justianbuilds/OpenPersonGS
- 调用: 未安装，收藏备查

### [kaankiziltug/logo-design-skill（Logo 设计技能）](cards/external-collection/kaankiziltug-logo-design-skill.md)

- 一句话: 给 AI agent 的 Logo 设计技能：设计原则、流程、SVG 手艺与自检，适配 Claude、Gemini CLI、Codex 等多家 agent。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kaankiziltug/logo-design-skill
- 调用: 未安装，收藏备查

### [kajisho5/ffmpeg-skill（FFmpeg 视频编辑技能）](cards/external-collection/kajisho5-ffmpeg-skill.md)

- 一句话: 给编码 agent 的本地视频编辑技能：42 个 FFmpeg 工具 + 机器可读契约 + MCP 服务器，剪辑、转码、抽帧都按契约走。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kajisho5/ffmpeg-skill
- 调用: 未安装，收藏备查

### [kambleakash0/agent-skills（精选 Agent 技能 + 省 token MCP）](cards/external-collection/kambleakash0-agent-skills.md)

- 一句话: 精选的自定义 Agent 技能合集，附省 token 的 MCP 服务器配置，13 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kambleakash0/agent-skills
- 调用: 未安装，收藏备查

### [kanfu-panda/pdlc-skills（让编码 Agent 自证其工作）](cards/external-collection/kanfu-panda-pdlc-skills.md)

- 一句话: 让 AI 编码 agent 证明自己的工作：简介自述 39 条命令从 PRD → TDD → review → release，以退出码而非 AI 自述为准，树内 39 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kanfu-panda/pdlc-skills
- 调用: 未安装，收藏备查

### [kanghelyu/dsh-deepseek-flow（DeepSeek Harness 工作流编辑器）](cards/external-collection/kanghelyu-dsh-deepseek-flow.md)

- 一句话: DeepSeek Harness 的可视化 Markdown 工作流编辑器：Markdown 驱动实时执行、内置 RSI 改写与版本管理，1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明 SPDX）
- 位置: https://github.com/kanghelyu/dsh-deepseek-flow
- 调用: 未安装，收藏备查

### [kaomei/explainer-video（复刻爆款讲解视频风格单技能）](cards/external-collection/kaomei-explainer-video.md)

- 一句话: 用纯 Three.js 与 Canvas 代码复刻 100+ 爆款 YouTube 3D/动画频道的视觉风格（Vox、Kurzgesagt 等），单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kaomei/explainer-video
- 调用: 未安装，收藏备查

### [karefined-eng/information-is-beautiful-skill（可信图表技能）](cards/external-collection/karefined-eng-information-is-beautiful-skill.md)

- 一句话: 教 agent 做出「好看且可信」的图表——五条可核查法则、一张决策表、25 点审计，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/karefined-eng/information-is-beautiful-skill
- 调用: 未安装，收藏备查

### [kaweraw/Raw-Organize（拍摄片段整理单技能）](cards/external-collection/kaweraw-raw-organize.md)

- 一句话: 整理拍摄片段（takes）的单技能，skills/organizar-takes 下 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kaweraw/Raw-Organize
- 调用: 未安装，收藏备查

### [kbrianps/claude-aws-health（只读 AWS 健康审计单技能）](cards/external-collection/kbrianps-claude-aws-health.md)

- 一句话: 只读 AWS 健康审计单技能：换算成钱的截止期限、被遗忘的资源、无声故障与安全缺口，agent 不持有凭证。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kbrianps/claude-aws-health
- 调用: 未安装，收藏备查

### [kelano86/reverse-video（视频逐项逆向单技能）](cards/external-collection/kelano86-reverse-video.md)

- 一句话: 把任意视频拆开看它到底怎么做出来的：脚本、节奏、剪辑、字幕、动画、配色、音乐与音效，免费 Claude Code 单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kelano86/reverse-video
- 调用: 未安装，收藏备查

### [kele-dev/Claude-Orchestrator-Skill（省 token 多 agent 编排插件）](cards/external-collection/kele-dev-claude-orchestrator-skill.md)

- 一句话: Claude Code 省 token 多 agent 编排插件：Opus 规划与核验、Haiku 执行，autopilot、team、status、learn 等 9 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kele-dev/Claude-Orchestrator-Skill
- 调用: 未安装，收藏备查

### [kelvinkn17/skills（fun-isometric 动效贴纸技能）](cards/external-collection/kelvinkn17-skills.md)

- 一句话: 做会动的等距视角（isometric）贴纸视觉，灵感取自 SlushWallet 风格。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kelvinkn17/skills
- 调用: 未安装，收藏备查

### [kepano/obsidian-skills（Obsidian 技能包）](cards/external-collection/kepano-obsidian-skills.md)

- 一句话: 教 Agent 操作 Obsidian 仓库的技能包：用 Obsidian CLI 读写/搜索笔记、Obsidian 风味 Markdown、Bases 数据库视图、JSON Canvas、网页转 Markdown（Defuddle）、模板渲染（Knap）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kepano/obsidian-skills
- 调用: 未安装，收藏备查

### [kerfnotes/skills（简报、逐字稿、职场关系技能）](cards/external-collection/kerfnotes-skills.md)

- 一句话: 给 Codex 与 Claude Code 的技能：Clayprint 做 PowerPoint 简报与 HTML/PDF 报告，Wordprint 整理本地逐字稿，Power Map 分析职场关系与职涯抉择。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kerfnotes/skills
- 调用: 未安装，收藏备查

### [kerlos/cve-monitor（CVE 监控单技能）](cards/external-collection/kerlos-cve-monitor.md)

- 一句话: 盯你的依赖、服务器与容器有没有严重/已被利用的 CVE，支持 Windows、macOS、Linux，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kerlos/cve-monitor
- 调用: 未安装，收藏备查

### [kevin-2023-code/job-agent（求职 Agent 技能集）](cards/external-collection/kevin-2023-code-job-agent.md)

- 一句话: 开源求职技能集：岗位打分、简历定制、申请填写（到提交前）、跟踪与面试准备，树内 59 个 SKILL.md 含多 harness 复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kevin-2023-code/job-agent
- 调用: 未安装，收藏备查

### [kinti/a11y-toolkit（AI 编码 agent 无障碍层）](cards/external-collection/kinti-a11y-toolkit.md)

- 一句话: 给 AI 编码 agent 的无障碍层：按 WCAG 2.2 做静态与渲染后审计，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kinti/a11y-toolkit
- 调用: 未安装，收藏备查

### [kjranyone/artcraft-agent-skills（ArtCraft 创意套件技能）](cards/external-collection/kjranyone-artcraft-agent-skills.md)

- 一句话: 驱动 ArtCraft 创意套件的 agent 技能：经 CLI、MCP 与实时 GUI 桥操作 FilmCraft 非编与 EffectCraft 动效/VFX，5 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kjranyone/artcraft-agent-skills
- 调用: 未安装，收藏备查

### [kkmookhey/outpace（离线 DFIR 技能集）](cards/external-collection/kkmookhey-outpace.md)

- 一句话: 离线数字取证工具与 Agent 技能：指标情报源、日志扫描，以及调查与报告技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/kkmookhey/outpace
- 调用: 未安装，收藏备查

### [knowledgeislands/ki-agentic-harness（知识岛 agent 装备库）](cards/external-collection/knowledgeislands-ki-agentic-harness.md)

- 一句话: Knowledge Islands 生态的 agent 装备总库——技能、子 agent、评测与钩子四件套，64 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/knowledgeislands/ki-agentic-harness
- 调用: 未安装，收藏备查

### [komako-workshop/awesome-tested-design-skills（实测过的设计技能清单）](cards/external-collection/komako-workshop-awesome-tested-design-skills.md)

- 一句话: 清单型合集：807+ 开源 UI、前端、动效、3D 与视频 AI 设计技能，同题有无技能对照实测，每日更新；仓内附 1 个查找技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/komako-workshop/awesome-tested-design-skills
- 调用: 未安装，收藏备查

### [komako-workshop/stringers（独立移动应用全栈技能）](cards/external-collection/komako-workshop-stringers.md)

- 一句话: 面向独立移动应用的开源 agent 技能栈：300+ iOS 界面样式、100 个 60fps SwiftUI/Expo 动效、166 种付费墙、1,000 个 ASO 店面、814 条视频广告，附预检 CLI 与 52 万应用 MCP，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/komako-workshop/stringers
- 调用: 未安装，收藏备查

### [kongtou20070406/research-direction-selector（一人 AI 研究舰队技能集）](cards/external-collection/kongtou20070406-research-direction-selector.md)

- 一句话: 开放式科学的一人 AI 研究舰队：假设优先工作流、双视角聚焦、代码/理论/LaTeX 确定性门禁与多 agent 验证，共 5 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/kongtou20070406/research-direction-selector
- 调用: 未安装，收藏备查

### [konlu/story-studio（中文历史人物配音视频技能）](cards/external-collection/konlu-story-studio.md)

- 一句话: 从选题到剪映草稿的一站式 AI 短视频内容创作技能：中文历史人物配音视频，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/konlu/story-studio
- 调用: 未安装，收藏备查

### [kotaooka/app-dev-workflow（日语 App 开发流程技能）](cards/external-collection/kotaooka-app-dev-workflow.md)

- 一句话: 让 Claude 做 App 时的推进方法技能：从需求到交付的开发流程，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kotaooka/app-dev-workflow
- 调用: 未安装，收藏备查

### [kozhinhikkodan-dev/laravel-php-to-rust（Laravel PHP 转 Rust 单技能）](cards/external-collection/kozhinhikkodan-dev-laravel-php-to-rust.md)

- 一句话: 把 Laravel PHP 应用转成 Laravel Rust：路由、控制器、Eloquent 模型、迁移、表单请求、策略、队列、邮件与测试，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kozhinhikkodan-dev/laravel-php-to-rust
- 调用: 未安装，收藏备查

### [krillinai/OpenCreator（AI 创作工作台技能）](cards/external-collection/krillinai-opencreator.md)

- 一句话: 开源 AI 创作工作台自带的技能：视频下载、翻译配音、成片、封面、字幕、TTS，15 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/krillinai/OpenCreator
- 调用: 未安装，收藏备查

### [kubai087/kubai-icons（统一风格的动画图标技能）](cards/external-collection/kubai087-kubai-icons.md)

- 一句话: 按统一风格画动画图标的 agent 技能，附 2,600+ 开源图标，面向 Claude Code、Codex 等编码 agent。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/kubai087/kubai-icons
- 调用: 未安装，收藏备查

### [kubersharmax/amda-skill（AI 输出要不要人工复核的分流技能）](cards/external-collection/kubersharmax-amda-skill.md)

- 一句话: 告诉你哪些 AI 输出需要人工复核、哪些不用：把营销与 GTM 决策按治理强度分进三档，共 2 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/kubersharmax/amda-skill
- 调用: 未安装，收藏备查

### [kumodeck/game-studio（Web 游戏关卡编辑器技能）](cards/external-collection/kumodeck-game-studio.md)

- 一句话: 给 AI 做的网页游戏配一个免费关卡编辑器：three.js、Phaser、PixiJS 与 Godot 网页游戏，拖东西、让 AI 改、点保存，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/kumodeck/game-studio
- 调用: 未安装，收藏备查

### [lageyun/web-deploy（代码 agent 部署单技能）](cards/external-collection/lageyun-web-deploy.md)

- 一句话: 代码 agent 部署单技能：skills/code-agent-deploy 下 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lageyun/web-deploy
- 调用: 未安装，收藏备查

### [latent-spaces/brag（项目启动视频技能）](cards/external-collection/latent-spaces-brag.md)

- 一句话: 刚做完的项目一句话变成可分享的短启动视频，2 个 SKILL.md（完整版 + 精简版）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/latent-spaces/brag
- 调用: 未安装，收藏备查

### [laweit-lxy/optics-agent-skills（光学设计多引擎交叉核验技能）](cards/external-collection/laweit-lxy-optics-agent-skills.md)

- 一句话: 光学设计 agent 技能：用 Optiland、RayOptics、OpticStudio 参考做独立多引擎交叉核验，共 7 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/laweit-lxy/optics-agent-skills
- 调用: 未安装，收藏备查

### [lawson2019/agent-task-takeover（Agent 任务接管技能）](cards/external-collection/lawson2019-agent-task-takeover.md)

- 一句话: 让 agent 接管任务的技能：根目录 1 个 SKILL.md，仓库未写简介，以 SKILL.md 本体为准。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lawson2019/agent-task-takeover
- 调用: 未安装，收藏备查

### [legalize-kr/agent-skills（韩国法令判例查询技能）](cards/external-collection/legalize-kr-agent-skills.md)

- 一句话: 为 AI Agent 查询与运用韩国法令、判例、行政规则与自治法规的技能与插件，1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/legalize-kr/agent-skills
- 调用: 未安装，收藏备查

### [lemomo-ai/lemo-opuscar（代码化电影风格工具箱）](cards/external-collection/lemomo-ai-lemo-opuscar.md)

- 一句话: 给 Claude Code 的代码化电影风格工具箱：66 套开箱即用的影片风格，也可自定风格，2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lemomo-ai/lemo-opuscar
- 调用: 未安装，收藏备查

### [leopard627/fire-your-seo-agency（SEO·GEO 自助审计单技能）](cards/external-collection/leopard627-fire-your-seo-agency.md)

- 一句话: 自己审计优化 SEO、AEO、GEO、LLMO 与 NEO（Naver）的 Claude Code 单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/leopard627/fire-your-seo-agency
- 调用: 未安装，收藏备查

### [leozanee/kinetic2d-skill（单图转 2.5D 绑骨模型单技能）](cards/external-collection/leozanee-kinetic2d-skill.md)

- 一句话: 把单张角色图自动拆层绑骨成 2.5D Live2D 风格模型与 Cubism 就绪 PSD，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/leozanee/kinetic2d-skill
- 调用: 未安装，收藏备查

### [linxie654-netizen/Robot-Skills（ABB 机器人编程技能）](cards/external-collection/linxie654-netizen-robot-skills.md)

- 一句话: ABB 机器人编程 agent 技能：RAPID + RobotStudio，30 堂新手友好课程，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/linxie654-netizen/Robot-Skills
- 调用: 未安装，收藏备查

### [liyupi/vibefather（Vibe coding 网站模板技能）](cards/external-collection/liyupi-vibefather.md)

- 一句话: 给 AI coding agent 的网站模板：Agent Skill、远程 MCP 服务器与 CLI，670+ 原创模板带在线演示。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/liyupi/vibefather
- 调用: 未安装，收藏备查

### [llodev/skills（Agent 技能合集）](cards/external-collection/llodev-skills.md)

- 一句话: Agent 技能合集 21 个：TS 的 DDD（DTO、实体、用例、查询）、项目管理任务（Jira、Asana、Linear、Notion）与学习摘要等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/llodev/skills
- 调用: 未安装，收藏备查

### [lmxcode/infocard-video（信息卡短视频流水线）](cards/external-collection/lmxcode-infocard-video.md)

- 一句话: 信息卡短视频全自动流水线：口播 TTS + HTML/CSS 信息卡渲染 + BGM + 字幕，一条 60s 成片现金成本约 0.2 元。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lmxcode/infocard-video
- 调用: 未安装，收藏备查

### [lodebar2026/BibleSkill（圣经研读技能集）](cards/external-collection/lodebar2026-bibleskill.md)

- 一句话: 圣经研读技能集 5 个：分析、一致性核查、学习、审读与翻译。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lodebar2026/BibleSkill
- 调用: 未安装，收藏备查

### [lottshin/scholar-kit（学术研究全流程技能）](cards/external-collection/lottshin-scholar-kit.md)

- 一句话: 面向学术研究全流程的 AI 技能：知网/OpenAlex/PubMed/Zotero 检索与核心预警筛查、硕博切片精读、对比矩阵与极性核验、实证三线表、GB/T 7714 引用。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lottshin/scholar-kit
- 调用: 未安装，收藏备查

### [luckberonne/rewrite-it-in-rust（任意代码库增量迁 Rust 技能集）](cards/external-collection/luckberonne-rewrite-it-in-rust.md)

- 一句话: 「考虑过用 Rust 重写吗」：把任意代码库（C、C++、Python、JS/TS、Go、Java 等）增量迁到 Rust，带对等测试与诚实的 go/no-go 判断，树内 14 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/luckberonne/rewrite-it-in-rust
- 调用: 未安装，收藏备查

### [luizguilherme5/claude-delegation-skills（委派给本地 Claude 的技能）](cards/external-collection/luizguilherme5-claude-delegation-skills.md)

- 一句话: 让 Codex/Cursor/OpenCode 等终端 agent 把工程活委派给本地 Claude Code CLI，带受限权限与会话续跑，2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/luizguilherme5/claude-delegation-skills
- 调用: 未安装，收藏备查

### [lumpen-mya/claude-handoff（省 token 插件技能）](cards/external-collection/lumpen-mya-claude-handoff.md)

- 一句话: save-my-tokens：未用工具不预载、工具结果保持精简以压低 token 成本的插件技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lumpen-mya/claude-handoff
- 调用: 未安装，收藏备查

### [lutfur-rahman-build/ai-talking-head-reel-editor（口播视频竖屏剪辑单技能）](cards/external-collection/lutfur-rahman-build-ai-talking-head-reel-editor.md)

- 一句话: 把原始口播视频剪成高级感竖屏 Reel 的 Claude Code / Agent 技能。
- 来源: 外部
- 许可: NOASSERTION
- 位置: https://github.com/lutfur-rahman-build/ai-talking-head-reel-editor
- 调用: 未安装，收藏备查

### [luxmanbhattarai/SkillForge（277 技能通用技能库）](cards/external-collection/luxmanbhattarai-skillforge.md)

- 一句话: 通用 AI agent 技能库：277 个技能、24 个 agent、16 条工作流，覆盖 AI 工程、架构、认证、Claude Code、Codex 等方向。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/luxmanbhattarai/SkillForge
- 调用: 未安装，收藏备查

### [lzhs1995/multi-agent-collaboration（cmux 多 agent 协同）](cards/external-collection/lzhs1995-multi-agent-collaboration.md)

- 一句话: 在 macOS cmux 里协调多个带上下文的 CLI agent——作用域任务包、认证确认、证据回调、评审关卡，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/lzhs1995/multi-agent-collaboration
- 调用: 未安装，收藏备查

### [maddyzohadi/venturine（证据导向创业验证技能集）](cards/external-collection/maddyzohadi-venturine.md)

- 一句话: 证据导向的创业验证技能与 agent：假设台账、客户发现、证据审计、单位经济、定价与上市策略等 12 技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/maddyzohadi/venturine
- 调用: 未安装，收藏备查

### [magnus919/agent-skills（精选 Agent 技能合集）](cards/external-collection/magnus919-agent-skills.md)

- 一句话: 面向 Hermes 等 agent 框架的精选技能合集：精算风险建模、ADR 写作、agent 评审与可观测性、API 设计演进等，共 191 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/magnus919/agent-skills
- 调用: 未安装，收藏备查

### [majiayu000/claude-skill-registry（Claude 技能注册表）](cards/external-collection/majiayu000-claude-skill-registry.md)

- 一句话: 可搜索的 Claude Code 技能目录，带来源链接指南与生成的注册表产物；树查截断（truncated），截断部分内已有 33,551 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/majiayu000/claude-skill-registry
- 调用: 未安装，收藏备查

### [makeev/alphai-holiday-skills（金融新闻与 SEC 文件技能）](cards/external-collection/makeev-alphai-holiday-skills.md)

- 一句话: 经 AlphAI MCP 研究金融新闻与 SEC 文件：组合体检、内部人信念、假期归来简报与指引评分。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/makeev/alphai-holiday-skills
- 调用: 未安装，收藏备查

### [manalens/game-marketing-skills（独立游戏营销技能集）](cards/external-collection/manalens-game-marketing-skills.md)

- 一句话: 独立游戏营销技能：Steam 页面评审、Shorts/TikTok 脚本、Reddit 帖、开发日志、媒体包、发售时间线与愿望单归因。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/manalens/game-marketing-skills
- 调用: 未安装，收藏备查

### [mankidev/antialgorithm（去平均化创意单技能）](cards/external-collection/mankidev-antialgorithm.md)

- 一句话: 去平均化创意单技能：先点出模型最平庸的首选，再有理由地避开它。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mankidev/antialgorithm
- 调用: 未安装，收藏备查

### [maojueshi008-cyber/maojueshi-relationship-mcp（关系分析与识人侧写 MCP 单技能）](cards/external-collection/maojueshi008-cyber-maojueshi-relationship-mcp.md)

- 一句话: 怎么回消息、看透关系、人际关系分析与识人侧写的 MCP Server 与 Claude Code Skill（AI 恋爱军师与情感咨询），1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/maojueshi008-cyber/maojueshi-relationship-mcp
- 调用: 未安装，收藏备查

### [markfulton/luck-accelerator（本周该见谁的技能）](cards/external-collection/markfulton-luck-accelerator.md)

- 一句话: 每周找出值得见的人、活动与社群，写好第一条消息，放进你自己的 luck dashboard，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/markfulton/luck-accelerator
- 调用: 未安装，收藏备查

### [markksantos/caption-checker（字幕合规检查技能）](cards/external-collection/markksantos-caption-checker.md)

- 一句话: 按 Netflix、BBC 与 DCMP 字幕规范检查 SRT/WebVTT 字幕：语速、行长、行数、时长、间隔与重叠，3 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/markksantos/caption-checker
- 调用: 未安装，收藏备查

### [masonmosen/muse-video-prompt-skill（Muse 视频提示词工作流）](cards/external-collection/masonmosen-muse-video-prompt-skill.md)

- 一句话: 专为 Meta Muse 内置视频生成（Muse Video）写的提示词工作流：六段式提示词模板 → 生成 → 多段拼接 → 抽帧验证。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/masonmosen/muse-video-prompt-skill
- 调用: 未安装，收藏备查

### [matheusmongarde/cara-propria（去 AI 味界面技能）](cards/external-collection/matheusmongarde-cara-propria.md)

- 一句话: 去 AI 味界面技能：方法、设计 token、DESIGN.md 与浏览器实机验证，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/matheusmongarde/cara-propria
- 调用: 未安装，收藏备查

### [mattpocock/skills（给真实工程师的技能集）](cards/external-collection/mattpocock-skills.md)

- 一句话: Matt Pocock 每天自用的工程技能——对齐先问透（grill-me）、TDD、查 bug、领域建模、代码评审，38 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mattpocock/skills
- 调用: 未安装，收藏备查

### [maxg-agency/skills（小型产品构建技能集）](cards/external-collection/maxg-agency-skills.md)

- 一句话: 小而自包含的产品构建技能集——Claude Code 技能加给 ChatGPT 的纯提示词。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/maxg-agency/skills
- 调用: 未安装，收藏备查

### [mcncarl/yichen-content-archive（多平台收藏归档单技能）](cards/external-collection/mcncarl-yichen-content-archive.md)

- 一句话: 把抖音、小红书、X 等 16 个平台的收藏与链接存成本地可检索资料库。
- 来源: 外部
- 许可: NOASSERTION
- 位置: https://github.com/mcncarl/yichen-content-archive
- 调用: 未安装，收藏备查

### [mcncarl/yichen-skills（微信/QQ 数据与内容归档技能集）](cards/external-collection/mcncarl-yichen-skills.md)

- 一句话: 公众号文章、抖音小红书收藏导出、音视频转文字：9 个技能加 1 个 Codex 插件，处理微信、企业微信与 QQ 数据，树内 10 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/mcncarl/yichen-skills
- 调用: 未安装，收藏备查

### [meghamahna/mkclaude（一键安装安全 Claude Code 配置）](cards/external-collection/meghamahna-mkclaude.md)

- 一句话: 一条命令装好安全的 Claude Code 配置：agents、技能、密钥与供应链防护、知识图谱、上下文交接，共 16 个模板技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/meghamahna/mkclaude
- 调用: 未安装，收藏备查

### [meshy-dev/meshy-3d-agent（Meshy AI 3D 生成技能）](cards/external-collection/meshy-dev-meshy-3d-agent.md)

- 一句话: Meshy AI 3D 生成平台的 agent 技能：3D 生成、3D 打印与 OpenClaw 集成，共 3 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/meshy-dev/meshy-3d-agent
- 调用: 未安装，收藏备查

### [meshy-dev/meshy-dsh（Meshy 3D 生成与打印技能，DeepSeek Harness 版）](cards/external-collection/meshy-dev-meshy-dsh.md)

- 一句话: Meshy 3D 生成与 3D 打印技能的 DeepSeek Harness（dsh）版：生成与打印各一，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/meshy-dev/meshy-dsh
- 调用: 未安装，收藏备查

### [michael-denyer/pstack-claude（Poteto 技能栈的 Claude 移植）](cards/external-collection/michael-denyer-pstack-claude.md)

- 一句话: Poteto pstack 技能栈的 Claude Code / Codex / Copilot / Gemini 等多 harness 移植：严格的 agent 工作流与 Cursor 原语对照，共 68 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/michael-denyer/pstack-claude
- 调用: 未安装，收藏备查

### [michaelheina/threejs-cinematic-skill-for-agents（图片转实时电影感 three.js 场景）](cards/external-collection/michaelheina-threejs-cinematic-skill-for-agents.md)

- 一句话: 给 AI agent 一张图，还回一个实时电影感 three.js 场景的开放技能，附一段 64 秒预告片示例，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/michaelheina/threejs-cinematic-skill-for-agents
- 调用: 未安装，收藏备查

### [michaelrubloff/splat-walkthrough（高斯泼溅转手机实拍感视频）](cards/external-collection/michaelrubloff-splat-walkthrough.md)

- 一句话: 把高斯泼溅（Gaussian splat）转成看起来像手机实拍的视频的免费技能，用 Remotion、HyperFrames 或 PlayCanvas 渲染，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/michaelrubloff/splat-walkthrough
- 调用: 未安装，收藏备查

### [microsoft/SkillOpt（文本空间技能优化器）](cards/external-collection/microsoft-skillopt.md)

- 一句话: 微软出品的技能优化器：用轨迹驱动的编辑、验证门控更新，把可复用的自然语言技能训练出来，产出可部署的 best_skill.md，附 skillopt-sleep 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/microsoft/SkillOpt
- 调用: 未安装，收藏备查

### [microsoft/azure-skills（Azure 官方 agent 技能集）](cards/external-collection/microsoft-azure-skills.md)

- 一句话: 微软官方的 Azure agent 插件：AKS、成本、顾问、观测、可观测性、本地部署等方向共 93 个技能，附 MCP 服务器配置。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/microsoft/azure-skills
- 调用: 未安装，收藏备查

### [mikaozhao-dot/hardfence（确定性护栏与 MCP 省 token 技能集）](cards/external-collection/mikaozhao-dot-hardfence.md)

- 一句话: 确定性、零 token 的编码 agent 护栏加 stdio MCP 代理，5 个纯 Python 标准库技能：token-autopsy、mcp-diet、egress-shield、atomic-edit-guard、slop-gate。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mikaozhao-dot/hardfence
- 调用: 未安装，收藏备查

### [mikezupper/modern-css-skill（现代原生 CSS 单技能）](cards/external-collection/mikezupper-modern-css-skill.md)

- 一句话: 用现代平台原生 CSS 构建高性能 Web 界面的单技能，不靠 JS 技巧，根目录 SKILL.md。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/mikezupper/modern-css-skill
- 调用: 未安装，收藏备查

### [mileson/chaojifeng-video-design（超级峰的视频设计方法论）](cards/external-collection/mileson-chaojifeng-video-design.md)

- 一句话: 面向 AI Agent 的视频设计方法论技能：从导演意图到分镜、声画节奏、制作与交付验收，覆盖知识讲解、产品演示、音乐视觉等 8 类视频任务。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mileson/chaojifeng-video-design
- 调用: 「用 chaojifeng-video-design 做一期关于 XX 的概念知识科普视频」

### [millibook/polymarket-checks（Polymarket 回测纠错单技能）](cards/external-collection/millibook-polymarket-checks.md)

- 一句话: 抓 Polymarket 回测里的历史费用错误、Chainlink TWAP 翻转、V1/V2 代币反转与 1 秒前视泄漏：零依赖 CLI、Python 库、不到 500 token 的 Agent Skill 与 50 个 JSON 测试向量。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/millibook/polymarket-checks
- 调用: 未安装，收藏备查

### [minorun365/unslop-ai-text（日语去 AI 味单技能）](cards/external-collection/minorun365-unslop-ai-text.md)

- 一句话: 与另一个 AI 一起改掉 AI 味日语文本。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/minorun365/unslop-ai-text
- 调用: 未安装，收藏备查

### [miqdadbadjuber/anti-slop（去 AI 味规则技能集）](cards/external-collection/miqdadbadjuber-anti-slop.md)

- 一句话: 给编码 agent 的去 AI 味规则：过滤千篇一律的 AI 生成 UI、文案与代码，共 7 个 SKILL.md（antislop 主技能 + code/copywriting/human/layoutmobile/pixel/ui）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/miqdadbadjuber/anti-slop
- 调用: 未安装，收藏备查

### [mitsuhiko/gh-issue-sync（GitHub Issue 本地同步工具技能）](cards/external-collection/mitsuhiko-gh-issue-sync.md)

- 一句话: 在本地处理 GitHub issue 的同步工具，附 1 个同名 agent 技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/mitsuhiko/gh-issue-sync
- 调用: 未安装，收藏备查

### [mjmirza/app-store-compliance（应用商店合规预审技能）](cards/external-collection/mjmirza-app-store-compliance.md)

- 一句话: 在提交前先拦下 App Store 与 Google Play 的常见拒因：125 条拒因模式与修复的开放手册、预提交扫描脚本，加一个 AI coding agent 技能。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/mjmirza/app-store-compliance
- 调用: 未安装，收藏备查

### [mnaimfaizy/agent-kit（仓库内 Claude Code 技能与 Actions 套件）](cards/external-collection/mnaimfaizy-agent-kit.md)

- 一句话: 仓库内 Claude Code 技能与 Actions 套件：树内 23 个 SKILL.md（含 examples/ 示例 8 个；私有安全审计、代码评审、PR 流程等，另有可复用 GitHub Actions 工作流）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mnaimfaizy/agent-kit
- 调用: 未安装，收藏备查

### [modelplan/modelplan（选模型选档位选套餐的技能）](cards/external-collection/modelplan-modelplan.md)

- 一句话: 帮 agent 回答「哪个 AI 编码模型、用多大力度、买哪个套餐」的推荐技能，Claude Code 与 Codex 双份，共 6 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/modelplan/modelplan
- 调用: 未安装，收藏备查

### [mohitagw15856/pm-claude-skills（职业任务技能大库）](cards/external-collection/mohitagw15856-pm-claude-skills.md)

- 一句话: 职业任务 Agent Skills 大库：PRD、复盘、租约、医疗账单、晨间简报等；树内 4,183 个 SKILL.md 含多语言 i18n 复本，仓库自述数量与树内口径不一，按树内登记。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mohitagw15856/pm-claude-skills
- 调用: 未安装，收藏备查

### [morganlinton/BeautifulRust（地道 Rust 技能）](cards/external-collection/morganlinton-beautifulrust.md)

- 一句话: 教 coding agent 写、评审、移植地道的 Rust，附经测试的 clippy 配置。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/morganlinton/BeautifulRust
- 调用: 未安装，收藏备查

### [morluto/rea（用 agent 逆向任何东西）](cards/external-collection/morluto-rea.md)

- 一句话: 用 agent 逆向任何东西的技能——从应用行为一路深入到原生二进制，5 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/morluto/rea
- 调用: 未安装，收藏备查

### [movekit-dev/agent-skills（3D 健身动作技能）](cards/external-collection/movekit-dev-agent-skills.md)

- 一句话: MoveKit Agent 插件、技能与 MCP 服务器，提供 849 个 3D 健身动作动画，适配 Claude Code、Cursor、Codex 与 Copilot。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/movekit-dev/agent-skills
- 调用: 未安装，收藏备查

### [mrbusysky/ecu（Unreal Engine 5.9 C++ 插件技能集）](cards/external-collection/mrbusysky-ecu.md)

- 一句话: ECU（Engine Control Unit）帮 AI 编码 agent 构建、测试、调试与评审 Unreal Engine 5.9 的 C++ 插件与玩法代码，支持 22 个 agent/客户端，树内 63 个 SKILL.md 含多 harness 复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mrbusysky/ecu
- 调用: 未安装，收藏备查

### [msr2604/readytoship（应用商店上架规则检查单技能）](cards/external-collection/msr2604-readytoship.md)

- 一句话: 列出 Android 或 iOS 应用在应用商店现行规则下会踩什么坑，1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/msr2604/readytoship
- 调用: 未安装，收藏备查

### [mujakayadan/tickit（最小权限 Agent 运维工具包）](cards/external-collection/mujakayadan-tickit.md)

- 一句话: 最小权限 agent 运维工具包：分层 MCP 服务器、护栏 hooks、技能与 evals，覆盖 AWS、GitHub、Bitwarden、Google 等运维面。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mujakayadan/tickit
- 调用: 未安装，收藏备查

### [mukul975/Anthropic-Cybersecurity-Skills（817 个网络安全技能）](cards/external-collection/mukul975-anthropic-cybersecurity-skills.md)

- 一句话: 817 个结构化网络安全技能，对齐 MITRE ATT&CK、NIST CSF 2.0、MITRE ATLAS、D3FEND、NIST AI RMF 与 MITRE F3 六大框架。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- 调用: 未安装，收藏备查

### [muse-skills（300 个 Muse 用法合集）](cards/external-collection/muse-skills-jasonbitsmith.md)

- 一句话: 社区整理的 Muse 使用技巧合集，约 300 条，当作灵感库翻。
- 来源: 外部
- 许可: 见上游仓库
- 位置: https://github.com/jasonbitsmith/muse-skills （本地克隆在个人档案馆「外部收藏」分区）
- 调用: 「在外部收藏里找 XX 用法」

### [mutonby/openshorts（长视频转竖屏短片）](cards/external-collection/mutonby-openshorts.md)

- 一句话: 开源 AI 切片工具：把长视频切成 9:16 竖屏短片，AI 找高光时刻、人脸跟踪、字幕，附 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mutonby/openshorts
- 调用: 未安装，收藏备查

### [muzbox1973/arcade-rom-3d-remaster（自有街机 ROM 转 Three.js 3D 重制）](cards/external-collection/muzbox1973-arcade-rom-3d-remaster.md)

- 一句话: 把你自己的 MAME 街机 ROM 做成 Three.js 3D 重制版：原代码不改动运行，音效重制，英/韩双语，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/muzbox1973/arcade-rom-3d-remaster
- 调用: 未安装，收藏备查

### [mvanhorn/last30days-skill（最近 30 天舆情研究技能）](cards/external-collection/mvanhorn-last30days-skill.md)

- 一句话: 一句话调研任何话题最近 30 天的真实讨论：同时搜 Reddit、X、YouTube、Hacker News、GitHub 与 Polymarket，按真实互动排序写成一份简报，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mvanhorn/last30days-skill
- 调用: 未安装，收藏备查

### [mvschwarz/openrig（多 agent 团队网络技能集）](cards/external-collection/mvschwarz-openrig.md)

- 一句话: 用 Claude Code、Codex 与 Pi 组建自己的 agent 网络：持久团队、角色分工、共享上下文与有主的工作，树内 100 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/mvschwarz/openrig
- 调用: 未安装，收藏备查

### [mys1erious/ux-playbook（产品界面 UX 手册单技能）](cards/external-collection/mys1erious-ux-playbook.md)

- 一句话: 让编码 Agent 做安静、清晰、快速的产品界面的技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/mys1erious/ux-playbook
- 调用: 未安装，收藏备查

### [myzhao0114-del/automatic-word（Word 修订模式排版单技能）](cards/external-collection/myzhao0114-del-automatic-word.md)

- 一句话: AI 识别 Word 文档结构，在修订模式下按规范分步排版（SCI / APA / 公文 / 毕业论文）。
- 来源: 外部
- 许可: 许可未标注
- 位置: https://github.com/myzhao0114-del/automatic-word
- 调用: 未安装，收藏备查

### [nagisanzenin/nonhuman（Agent 优先编码模式单技能）](cards/external-collection/nagisanzenin-nonhuman.md)

- 一句话: Agent 优先的编码模式单技能：简介自述省约 18% 计费 token，可交付 1 个 SKILL.md（树内另 1 个为 bench 对照臂）。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/nagisanzenin/nonhuman
- 调用: 未安装，收藏备查

### [nainishshafi/developer-productivity-skills（开发者生产力技能）](cards/external-collection/nainishshafi-developer-productivity-skills.md)

- 一句话: 可复用的开发者生产力技能：读 README、同步 fork、写技能、Python lint、安全扫描等，共 12 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nainishshafi/developer-productivity-skills
- 调用: 未安装，收藏备查

### [naman-sharma12345/skillforge-agent-kit（42 个生产级 Agent 技能包）](cards/external-collection/naman-sharma12345-skillforge-agent-kit.md)

- 一句话: 一套号称生产就绪的 AI agent 技能包，带零依赖 CLI、校验器与可搜索目录。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/naman-sharma12345/skillforge-agent-kit
- 调用: 未安装，收藏备查

### [nanaism/yomiyasu（AI 日语润色技能）](cards/external-collection/nanaism-yomiyasu.md)

- 一句话: 把 AI 生成的日语推敲成自然日语的单技能：改掉机器味，保留原意。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nanaism/yomiyasu
- 调用: 未安装，收藏备查

### [nanocoai/nanoclaw（轻量 OpenClaw 替代）](cards/external-collection/nanocoai-nanoclaw.md)

- 一句话: "A lightweight alternative to OpenClaw that runs in containers" —— agent 框架 + 自带 64 个集成技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nanocoai/nanoclaw
- 调用: 未安装，收藏备查

### [naorsabag/openhop（交互数据流图技能）](cards/external-collection/naorsabag-openhop.md)

- 一句话: 一个 SKILL.md 让 agent 写出可交互的数据流图 —— local-first 无遥测，支持 Claude Code/Cursor/Codex 等 11+ 客户端。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/naorsabag/openhop
- 调用: 未安装，收藏备查

### [nateherkai/scroll-craft（滚动驱动网站技能）](cards/external-collection/nateherkai-scroll-craft.md)

- 一句话: 给 agent 的高级沉浸式滚动驱动网站技能：先规划纵深层次与滚动过渡，再逐项检查 AI 味页面常犯的毛病——正文对比度、手机端标题换行与千篇一律的六段式结构。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nateherkai/scroll-craft
- 调用: 未安装，收藏备查

### [nathankim0/ssul（韩语拟人社交帖技能）](cards/external-collection/nathankim0-ssul.md)

- 一句话: 写出像真人而不是 AI 的韩语社交帖子，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nathankim0/ssul
- 调用: 未安装，收藏备查

### [nazrielnr/material-glass（Material 3 液态玻璃组件单技能）](cards/external-collection/nazrielnr-material-glass.md)

- 一句话: Jetpack Compose 的 Material 3 组件、Apple 式 Liquid Glass 风格，附展示 App，并打包为 Agent Skill。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/nazrielnr/material-glass
- 调用: 未安装，收藏备查

### [ndragun92/gamedev-craft（游戏开发实战技能集）](cards/external-collection/ndragun92-gamedev-craft.md)

- 一句话: 从真实游戏开发与上线经验提炼的 20 个技能：音频、审计、角色动画、概念、操控、合作、导演、遭遇、反馈、帧节奏、关卡、加载、战利品、移动、新手引导、试玩、恢复、发布、垂直切片与视觉可读性。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ndragun92/gamedev-craft
- 调用: 未安装，收藏备查

### [netresearch/agent-rules-skill（AGENTS.md 生成技能）](cards/external-collection/netresearch-agent-rules-skill.md)

- 一句话: 按 agents.md 约定为项目生成 AGENTS.md 文件的单技能，Claude Code 兼容，1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/netresearch/agent-rules-skill
- 调用: 未安装，收藏备查

### [newsbubbles/ismail（高带宽 Agent 界面）](cards/external-collection/newsbubbles-ismail.md)

- 一句话: 高带宽 agent 界面 Ismail，含 Agentic DAW 与 Agentic VR 舞台，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/newsbubbles/ismail
- 调用: 未安装，收藏备查

### [nextlevelbuilder/ui-ux-pro-max-skill（UI/UX 设计智能技能）](cards/external-collection/nextlevelbuilder-ui-ux-pro-max-skill.md)

- 一句话: 给 agent 的 UI/UX 设计智能：从一句话需求出专业级界面设计，覆盖设计系统、品牌、幻灯片与横幅，共 7 个可交付技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 调用: 未安装，收藏备查

### [nexu-io/html-anything（Agentic HTML 编辑器模板技能）](cards/external-collection/nexu-io-html-anything.md)

- 一句话: Agentic HTML 编辑器自带的模板技能库：文章、杂志、信息图、卡片、看板、数据报告、课程 deck 等方向，共 81 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/nexu-io/html-anything
- 调用: 未安装，收藏备查

### [nexu-io/open-design（协作式 AI 设计工作台技能）](cards/external-collection/nexu-io-open-design.md)

- 一句话: 「The 1st Collaborative AI Design Agent Workspace」——local-first 开源设计 agent 工作台，仓内 552 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/nexu-io/open-design
- 调用: 未安装，收藏备查

### [nexu-io/opengame（Super Game Agent 游戏技能库）](cards/external-collection/nexu-io-opengame.md)

- 一句话: Super Game Agent：用 AI 做游戏的技能库，Unity 与 Unreal 面向 20+ 编码 agent，树内 433 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/nexu-io/opengame
- 调用: 未安装，收藏备查

### [nexu-io/openmotion（Claude Motion 开源替代·参考视频转可编辑动效）](cards/external-collection/nexu-io-openmotion.md)

- 一句话: 开源的 Claude Motion 与 CapCut 替代：把参考视频转成可编辑的动态图形，树内 432 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/nexu-io/openmotion
- 调用: 未安装，收藏备查

### [nexu-io/opentv（短剧与漫剧模板技能集）](cards/external-collection/nexu-io-opentv.md)

- 一句话: 开源的 Higgsfield 与 LibTV 替代：200+ 爆款短剧与动态漫模板，一键 remix 工作流，面向 20+ 编码 agent。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/nexu-io/opentv
- 调用: 未安装，收藏备查

### [nickeynikolovv/qa-automation-pro-skill（测试自动化专家技能）](cards/external-collection/nickeynikolovv-qa-automation-pro-skill.md)

- 一句话: 一句话搭起资深级测试自动化：从零或在现有仓库里建 Playwright + TypeScript 或 API 测试框架，覆盖登录、2FA 与 CI。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nickeynikolovv/qa-automation-pro-skill
- 调用: 未安装，收藏备查

### [nidhinjs/prompt-master（提示词写作技能）](cards/external-collection/nidhinjs-prompt-master.md)

- 一句话: 给任意 AI 工具写准确提示词的 Claude 技能：根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nidhinjs/prompt-master
- 调用: 未安装，收藏备查

### [nielsmadan/skills（代码评审与日常开发技能集）](cards/external-collection/nielsmadan-skills.md)

- 一句话: 代码评审、规划、测试与日常开发的 Agent 技能集，共 64 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nielsmadan/skills
- 调用: 未安装，收藏备查

### [nightly-labs/openbot（本地优先的多智能体桌面工作台）](cards/external-collection/nightly-labs-openbot.md)

- 一句话: 本地优先的桌面工作台，给每个 AI 队友一个独立工作区和会话，可跑 Codex、Claude、Grok 等多个 agent 并让它们互相协作。
- 来源: 外部
- 许可: PolyForm Noncommercial 1.0.0（非商业许可；商业使用需另向版权方申请，0.1.11 及之前版本为 Apache-2.0）
- 位置: https://github.com/nightly-labs/openbot
- 调用: 未安装，收藏备查

### [nilbuild/stick-scene（火柴人场景动画技能）](cards/external-collection/nilbuild-stick-scene.md)

- 一句话: 给落地页画会动的小火柴人场景：拉杠杆、贴便签、盖章，用小人操作道具讲清产品是干什么的。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nilbuild/stick-scene
- 调用: 未安装，收藏备查

### [nk-mjk/design-sense（AI 设计审美补强技能）](cards/external-collection/nk-mjk-design-sense.md)

- 一句话: 给 AI 设计补上欠缺的平衡与审美：韩文字体、风格网格与平衡检查，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/nk-mjk/design-sense
- 调用: 未安装，收藏备查

### [noahmorriz/and-then-but（给 AI 故事装上真剧情）](cards/external-collection/noahmorriz-and-then-but.md)

- 一句话: 给 AI 写的故事、视频和营销装上真剧情的 agent 技能：用 but 和 therefore 推进，永不用 and then，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/noahmorriz/and-then-but
- 调用: 未安装，收藏备查

### [notque/vexjoy-agent（Jev 路由的专家 agent 技能集）](cards/external-collection/notque-vexjoy-agent.md)

- 一句话: VexJoy AI Agent：/do 把白话请求路由到对口的专家 agent，并以评审、测试与学习循环把关，共 42 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/notque/vexjoy-agent
- 调用: 未安装，收藏备查

### [novincode/creator-skills（人味内容创作技能集）](cards/external-collection/novincode-creator-skills.md)

- 一句话: 让内容听起来像人写的 agent 技能集：故事、钩子、剧本、人味改写、配音、配乐等，共 24 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/novincode/creator-skills
- 调用: 未安装，收藏备查

### [oaustegard/claude-skills（个人 Claude 技能合集，含 declauding）](cards/external-collection/oaustegard-claude-skills.md)

- 一句话: 作者个人的 Claude 技能合集，226 个 SKILL.md，含去 AI 味改写技能 declauding、agent 路由、提问、图表、视频、Bluesky 等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oaustegard/claude-skills
- 调用: 未安装，收藏备查

### [obra/superpowers（完整开发方法论技能框架）](cards/external-collection/obra-superpowers.md)

- 一句话: 一套完整软件开发方法论的技能框架——先头脑风暴对齐、再写计划、子 agent 分工执行、TDD 与评审兜底，15 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/obra/superpowers
- 调用: 未安装，收藏备查

### [obsidianmd/obsidian-skills（Obsidian 官方技能包）](cards/external-collection/obsidianmd-obsidian-skills.md)

- 一句话: Obsidian 官方的 Agent 技能包：教 Agent 用 Obsidian CLI 读写/搜索笔记、Obsidian 风味 Markdown、Bases 数据库视图、JSON Canvas、网页转 Markdown（Defuddle）、模板渲染（Knap），另加无头模式（obsidian-headless）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/obsidianmd/obsidian-skills
- 调用: 未安装，收藏备查

### [obywans/human-touch（HumanTouch 写作质量单技能）](cards/external-collection/obywans-human-touch.md)

- 一句话: 写作质量单技能 /human：自然改写、代码安全编辑、纯文本模式、来源评审、Unicode 清理与水印审计。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/obywans/human-touch
- 调用: 未安装，收藏备查

### [oil-oil/oil-slide（先出设计稿再变可编辑 PPT 技能）](cards/external-collection/oil-oil-oil-slide.md)

- 一句话: AI 演示生成：先把整套幻灯片设计成图片，再重建成可编辑 HTML 与原生 PPTX，也做 3:4 小红书轮播；2 个 SKILL.md 含 1 处插件复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oil-oil/oil-slide
- 调用: 未安装，收藏备查

### [oil-oil/oil-ui（UI 设计单技能）](cards/external-collection/oil-oil-oil-ui.md)

- 一句话: 给 AI agent 用的 UI 设计技能：探索不同方向、并排对比、对照真实截图精修。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oil-oil/oil-ui
- 调用: 未安装，收藏备查

### [oliver-kriska/claude-elixir-phoenix（Elixir/Phoenix 开发插件技能集）](cards/external-collection/oliver-kriska-claude-elixir-phoenix.md)

- 一句话: Claude Code 的 Elixir/Phoenix/LiveView 插件：26 个专家 agent 与铁律执行，树内 329 个 SKILL.md（含插件与实验目录复本）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oliver-kriska/claude-elixir-phoenix
- 调用: 未安装，收藏备查

### [omnigami-ai/skill-finder（问哪个 omnigami 技能适合当前任务）](cards/external-collection/omnigami-ai-skill-finder.md)

- 一句话: 技能查找器：问它当前任务适合用哪个 omnigami 技能，单技能。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/omnigami-ai/skill-finder
- 调用: 未安装，收藏备查

### [omnimux-ai/omnimux-client（本地 AI 视频工作室技能集）](cards/external-collection/omnimux-ai-omnimux-client.md)

- 一句话: 本地 AI 视频工作室与编辑器（电商产品视频、UGC 广告、AI agent 工作流），附带插件技能集，树内 62 个 SKILL.md。
- 来源: 外部
- 许可: AGPL-3.0
- 位置: https://github.com/omnimux-ai/omnimux-client
- 调用: 未安装，收藏备查

### [oo-pibe/audio-bed-check（音频垫乐循环与音量检查技能）](cards/external-collection/oo-pibe-audio-bed-check.md)

- 一句话: 检查渲染好的音频垫乐有没有循环破绽与音量跳变、检查旁白混音分离度，带 CI 退出码，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oo-pibe/audio-bed-check
- 调用: 未安装，收藏备查

### [open-gsd/gsd-core（Get Shit Done 社区续命版）](cards/external-collection/open-gsd-gsd-core.md)

- 一句话: 规格驱动开发框架 GSD 的社区分叉续命版：原仓 2026 年 5 月归档后贡献者分叉至此，树内 144 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/open-gsd/gsd-core
- 调用: 未安装，收藏备查

### [openai/skills（OpenAI 官方 Codex 技能目录）](cards/external-collection/openai-skills.md)

- 一句话: OpenAI 官方的 Codex 技能目录：精选 43 个技能，覆盖 Figma、GitHub、Linear、Jupyter、Cloudflare/Netlify 部署、ChatGPT Apps 等，树内 44 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/openai/skills
- 调用: 未安装，收藏备查

### [openartifactsai/open-artifacts（本地纯文件 artifacts 技能）](cards/external-collection/openartifactsai-open-artifacts.md)

- 一句话: 与 agent、模型无关的开放 artifacts：幻灯片、UI 设计、设计系统、白板、表格等全部存为本地纯文件，可编辑、可评论、可导出。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/openartifactsai/open-artifacts
- 调用: 未安装，收藏备查

### [openfilm/openfilm（AI 视频 Agent 技能）](cards/external-collection/openfilm-openfilm.md)

- 一句话: 把任何编码 agent 变成视频 agent 的开源技能：用网页做视频，带可手动编辑的编辑器，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/openfilm/openfilm
- 调用: 未安装，收藏备查

### [opengamehq/brush-stroke-shader-style（手绘风游戏着色技能）](cards/external-collection/opengamehq-brush-stroke-shader-style.md)

- 一句话: 让任何引擎的游戏看起来像手绘的单技能：按关卡配色、笔触贴合表面、墨水线与半调，着色器在 HUD 之前先画一层手绘风。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/opengamehq/brush-stroke-shader-style
- 调用: 未安装，收藏备查

### [orca-zhang/filens（浏览器本地文件预览与转换技能）](cards/external-collection/orca-zhang-filens.md)

- 一句话: Office / PDF / iWork / CAD / 3D / RAW / 360° 文件的浏览器本地预览与转换，附带带 OCR 与结构化文本抽取的 Agent CLI，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/orca-zhang/filens
- 调用: 未安装，收藏备查

### [osnoser1/agent-orchestration（额度感知多 agent 编排单技能）](cards/external-collection/osnoser1-agent-orchestration.md)

- 一句话: 额度感知多 agent 编排单技能：按复杂度、风险与剩余配额把活分给子 agent 与模型，带质量关卡。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/osnoser1/agent-orchestration
- 调用: 未安装，收藏备查

### [oso95/scroll-world（品牌可滚动 3D 世界落地页技能）](cards/external-collection/oso95-scroll-world.md)

- 一句话: 把任意品牌做成可滚动 3D 世界落地页的单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oso95/scroll-world
- 调用: 未安装，收藏备查

### [ouxxyy/ouba-classmate（中文求职 Agent 技能集）](cards/external-collection/ouxxyy-ouba-classmate.md)

- 一句话: 中文求职 Agent 技能集：9 个 SKILL.md（求职搜索、简历-JD 确定性匹配、免费语音模拟面试、职业雷达、公司侦察等，另有 MCP）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ouxxyy/ouba-classmate
- 调用: 未安装，收藏备查

### [oxylabs/agent-skills（Oxylabs 官方 Agent 技能集）](cards/external-collection/oxylabs-agent-skills.md)

- 一句话: Oxylabs 官方 Agent 技能集：生产级网页抓取 API、远程托管浏览器、代理、视频数据与反封锁，共 5 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oxylabs/agent-skills
- 调用: 未安装，收藏备查

### [oxylabs/web-api-skills（Oxylabs Web API 技能）](cards/external-collection/oxylabs-web-api-skills.md)

- 一句话: Oxylabs Web API 官方技能：联网搜索与抓取的接口用法、带引用的网络研究方法、从 Tavily/Exa/Firecrawl 等迁移过来，共 3 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/oxylabs/web-api-skills
- 调用: 未安装，收藏备查

### [paipiange2/easygame（AI 小游戏多平台一键发布）](cards/external-collection/paipiange2-easygame.md)

- 一句话: AI 小游戏多平台一键发布与小白可视化工作台（原 ai-minigame-publisher）：400+ 模板、可选 AI 二创、17 平台一键上架。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/paipiange2/easygame
- 调用: 未安装，收藏备查

### [paperclipai/paperclip（Agent 管理应用的技能包）](cards/external-collection/paperclipai-paperclip.md)

- 一句话: 开源的 agent 管理应用（"everyone uses to manage agents at work"），仓内自带 82 个 SKILL.md——产品技能加 skill 分发结构。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/paperclipai/paperclip
- 调用: 未安装，收藏备查

### [patch-gg/pixelfx（244 个代码像素风特效 + 出图技能）](cards/external-collection/patch-gg-pixelfx.md)

- 一句话: 244 个代码绘制的像素风特效（每种都是一小段代码），附一个 Claude Code 技能帮你生成自己的特效、导出精灵表，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/patch-gg/pixelfx
- 调用: 未安装，收藏备查

### [paulklayvc/skills（VC 的 agent 技能集）](cards/external-collection/paulklayvc-skills.md)

- 一句话: 一位风投的实战 agent 技能集：拿机构投资人暖介绍、审 VC 条款文件、触达决策人、零现金冷启动增长、高杠杆求职、研究 playbook，共 6 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/paulklayvc/skills
- 调用: 未安装，收藏备查

### [pbakaus/impeccable（设计词汇技能）](cards/external-collection/pbakaus-impeccable.md)

- 一句话: 给 coding agent 的设计词汇技能：用一套可复用的设计语言把关 polish 与大胆度，1 个技能适配 26 个 harness。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/pbakaus/impeccable
- 调用: 未安装，收藏备查

### [peryixing-lab/HarmonyOS-Development-Skill（鸿蒙开发技能包）](cards/external-collection/peryixing-lab-harmonyos-development-skill.md)

- 一句话: 一站式 HarmonyOS NEXT 鸿蒙开发技能包：离线文档查询、ArkTS/ArkUI 编码，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/peryixing-lab/HarmonyOS-Development-Skill
- 调用: 未安装，收藏备查

### [peryixing-lab/Immersive-Light-Effect-Development-Skill（鸿蒙沉浸光感技能）](cards/external-collection/peryixing-lab-immersive-light-effect-development-skill.md)

- 一句话: HarmonyOS 沉浸光感技能：ArkUI / HDS 材质、悬浮导航与窗口适配，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/peryixing-lab/Immersive-Light-Effect-Development-Skill
- 调用: 未安装，收藏备查

### [petekp/coordinator（多 agent 会话协调技能）](cards/external-collection/petekp-coordinator.md)

- 一句话: 把一个 Claude Code 会话变成协调者，在 Herdr 里运行、监看、清理一队 agent 会话。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/petekp/coordinator
- 调用: 未安装，收藏备查

### [pfangueiro/claude-code-agents（SDLC 专家 Agent 与工作流技能集）](cards/external-collection/pfangueiro-claude-code-agents.md)

- 一句话: Claude Code 与 Codex 共用的 SDLC 框架：用户级专家 agent 与工作流技能，共 30 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/pfangueiro/claude-code-agents
- 调用: 未安装，收藏备查

### [phuryn/pm-skills（产品经理技能市场）](cards/external-collection/phuryn-pm-skills.md)

- 一句话: 产品经理的 agentic 技能市场：PRD、OKR、AB 测试、发布、复盘、路线图等 69 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/phuryn/pm-skills
- 调用: 未安装，收藏备查

### [phuryn/product-engineering（产品工程 38 技能）](cards/external-collection/phuryn-product-engineering.md)

- 一句话: 从四个上线产品里提炼的 38 个 agent 技能：决定做什么、用 Claude Code 或 Codex 构建、第二模型评审、发布上线。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/phuryn/product-engineering
- 调用: 未安装，收藏备查

### [pierpont-morgan/gcp-free-vps-skill（GCP 永久免费 VPS 部署）](cards/external-collection/pierpont-morgan-gcp-free-vps-skill.md)

- 一句话: 一份实测口径的 GCP Always Free VPS 全流程部署技能：先领 300 美元试用金，再建 e2-micro 免费机，配预算告警、CDN 出站屏蔽、流量只限流、Debian 换源与 dae 出站。
- 来源: 外部
- 许可: 未标注（仓库无 LICENSE 文件，GitHub API license 为空）
- 位置: https://github.com/pierpont-morgan/gcp-free-vps-skill
- 调用: 未安装，收藏备查

### [pingdotgg/t3code（手机远程控制 Claude Code 等）](cards/external-collection/pingdotgg-t3code.md)

- 一句话: 从任何电脑或手机远程控制 Claude Code、Codex 等编码 agent 的工具，仓内附带 1 个可交付技能 t3-workflows。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/pingdotgg/t3code
- 调用: 未安装，收藏备查

### [pkid9212/pixelbanana-skills（像素画与精灵图技能集）](cards/external-collection/pkid9212-pixelbanana-skills.md)

- 一句话: 用 Nano Banana（Gemini）做精确尺寸像素画与精灵图的技能集，树内 4 个 SKILL.md（含 Codex 适配复本）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/pkid9212/pixelbanana-skills
- 调用: 未安装，收藏备查

### [pku2319/project-template（新项目脚手架技能）](cards/external-collection/pku2319-project-template.md)

- 一句话: 用 agent 技能创建新项目的脚手架：可交付技能 1 个，另带 1 个模板内安装技能复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/pku2319/project-template
- 调用: 未安装，收藏备查

### [postware-ai/postware（开源业务数据模型与技能）](cards/external-collection/postware-ai-postware.md)

- 一句话: 开源业务数据模型、MCP 与 agent 技能：给 agent 用的业务数据层，1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/postware-ai/postware
- 调用: 未安装，收藏备查

### [prj-vaillancourt/career-evidence（求职证据技能集）](cards/external-collection/prj-vaillancourt-career-evidence.md)

- 一句话: 求职证据技能集 6 个：简历、求职信、面试复盘，从证据出发写申请材料。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/prj-vaillancourt/career-evidence
- 调用: 未安装，收藏备查

### [product-on-purpose/critique-skills（按量规出机器可读评审）](cards/external-collection/product-on-purpose-critique-skills.md)

- 一句话: 按评分量规做评审的技能包，输出机器可解析的结论而非自由发挥的意见，8 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/product-on-purpose/critique-skills
- 调用: 未安装，收藏备查

### [programmablehq/PROGRAMMABLE（Uniswap v4 启动模型技能）](cards/external-collection/programmablehq-programmable.md)

- 一句话: 以太坊上 Uniswap v4 启动模型基础设施附带的 hook 构建技能，单技能。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/programmablehq/PROGRAMMABLE
- 调用: 未安装，收藏备查

### [pv-ca/skills（作者日常自用专家技能）](cards/external-collection/pv-ca-skills.md)

- 一句话: 作者每天自用的专家技能，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/pv-ca/skills
- 调用: 未安装，收藏备查

### [qjzzsky/lyric-onset-montage（歌词起音剪辑技能）](cards/external-collection/qjzzsky-lyric-onset-montage.md)

- 一句话: 按唱词的实测起音点切画面——不是卡节拍、不是卡字幕，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/qjzzsky/lyric-onset-montage
- 调用: 未安装，收藏备查

### [qzxcle/field-notes-formatter（AI 资讯转 Field Notes 技能）](cards/external-collection/qzxcle-field-notes-formatter.md)

- 一句话: 把 AI 资讯格式化成 OS AI Field Notes 条目的 Claude 技能，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/qzxcle/field-notes-formatter
- 调用: 未安装，收藏备查

### [rahadexe/agent-video-editor（本地视频剪辑技能集）](cards/external-collection/rahadexe-agent-video-editor.md)

- 一句话: 本地开源视频剪辑流水线 + agent 技能：粗剪、动效、产品广告与 Reels，共 5 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/rahadexe/agent-video-editor
- 调用: 未安装，收藏备查

### [rajrules21/sre-agent-skills（SRE 与平台工程技能集）](cards/external-collection/rajrules21-sre-agent-skills.md)

- 一句话: 16 个可上生产的 SRE、DevOps 与平台工程 Agent Skills（SKILL.md），16 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/rajrules21/sre-agent-skills
- 调用: 未安装，收藏备查

### [ramboz/jig（跨平台工程技能集）](cards/external-collection/ramboz-jig.md)

- 一句话: 跨 Claude 与 Codex 的工程技能集：同一批技能按 harness 各放一份，树内 80 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ramboz/jig
- 调用: 未安装，收藏备查

### [ranggaoscar/kanvas-studio（本地优先视觉设计引擎单技能）](cards/external-collection/ranggaoscar-kanvas-studio.md)

- 一句话: 免费开源、本地优先的 agent 视觉设计引擎（经 MCP）：在活画布上做演示、商业报告、海报与可编辑 PDF/Excel。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ranggaoscar/kanvas-studio
- 调用: 未安装，收藏备查

### [reactive-resume/reactive-resume（简历与求职技能插件集）](cards/external-collection/reactive-resume-reactive-resume.md)

- 一句话: 开源简历生成器的 Claude 插件技能集：按职业写简历、改子弹句、量身定制、模拟面试与 offer 谈判，共 32 个可交付技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/reactive-resume/reactive-resume
- 调用: 未安装，收藏备查

### [realMatthewhsu/folkbench-mcp（AI API 中转站测评 MCP 与技能）](cards/external-collection/realmatthewhsu-folkbench-mcp.md)

- 一句话: Folkbench MCP 服务器：在 Claude Code、Codex、Cursor、VS Code 里查 AI API 中转站推荐与测评（排名、可用率、首字延迟、降智检测、价格对比），附 3 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/realMatthewhsu/folkbench-mcp
- 调用: 未安装，收藏备查

### [rebelytics/one-skill-to-rule-them-all（改进技能的元技能）](cards/external-collection/rebelytics-one-skill-to-rule-them-all.md)

- 一句话: 元技能 task-observer：把会话里的纠正、判断与重复流程变成带证据与理由的小步技能更新和新技能候选，批准前不动任何技能。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/rebelytics/one-skill-to-rule-them-all
- 调用: 未安装，收藏备查

### [rediumvex/meta-facebook-ads-optimizer-claude（广告诊断技能）](cards/external-collection/rediumvex-meta-facebook-ads-optimizer-claude.md)

- 一句话: 单技能：诊断"广告烧钱不转化"——投放审计、交付停滞、样本量规则、像素核查五步诊断流程，附完整 teardown 实战案例。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/rediumvex/meta-facebook-ads-optimizer-claude
- 调用: 未安装，收藏备查

### [remote-controlled-man/skillfit（衡量技能是否真提升任务）](cards/external-collection/remote-controlled-man-skillfit.md)

- 一句话: 给技能本身做跑分：衡量 AI 编码 agent 的 Skills、规则与 MCP 配置是否真的提升了你的任务效果，而不是凭感觉装一堆。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/remote-controlled-man/skillfit
- 调用: 未安装，收藏备查

### [remotion-dev/remotion（Remotion 官方视频技能套件）](cards/external-collection/remotion-dev-remotion.md)

- 一句话: Remotion 官方的视频技能套件：最佳实践、字幕、创建、文档、元素、交互、许可证、地图、标记、多媒体、渲染、SaaS、Studio 与升级，共 14 个可交付 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/remotion-dev/remotion
- 调用: 未安装，收藏备查

### [renky1025/agent-skills（契约式生产级技能库）](cards/external-collection/renky1025-agent-skills.md)

- 一句话: 生产级 Agent 技能库：30+ 标准化、契约式技能，覆盖内容创作、多媒体、代码评审与知识库，树内 34 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/renky1025/agent-skills
- 调用: 未安装，收藏备查

### [resonatingloop/repository-continuity-skills（仓库连续性技能）](cards/external-collection/resonatingloop-repository-continuity-skills.md)

- 一句话: 仓库连续性 agent 技能与文档工具包：状态机式工作流，执行前强制先捕获意图并冻结，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/resonatingloop/repository-continuity-skills
- 调用: 未安装，收藏备查

### [reticlehq/reticle（让 Agent 理解自己写的代码）](cards/external-collection/reticlehq-reticle.md)

- 一句话: 针对「agent 能写代码却不理解自己构建了什么」的技能包，22 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/reticlehq/reticle
- 调用: 未安装，收藏备查

### [richfrem/oracle-forms-workbench（Oracle Forms 工作台技能）](cards/external-collection/richfrem-oracle-forms-workbench.md)

- 一句话: Oracle Forms 工作台附带的 5 个技能：浏览预览 .fmb/.mmb/.olb/.pld 模块、读 PL/SQL 与 SQL、转换制品、搭测试床、测表单一致性。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/richfrem/oracle-forms-workbench
- 调用: 未安装，收藏备查

### [robfold/agent-team-protocol（多 Agent 团队协作协议技能）](cards/external-collection/robfold-agent-team-protocol.md)

- 一句话: 多 agent 团队协作协议技能：一位负责人、多个 agent 团队，分工、消息路由、每队单一入口、具名审批、有上限的队列与固定报告格式，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/robfold/agent-team-protocol
- 调用: 未安装，收藏备查

### [robfold/ste-ko（韩语受控语言规范技能）](cards/external-collection/robfold-ste-ko.md)

- 一句话: 韩语受控语言规范技能：技术文档、AI 回答、提交信息与 UI 文案共用的 78 条规则与 4 个表层，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/robfold/ste-ko
- 调用: 未安装，收藏备查

### [robfromboulder/mini-brain-toolkit（AI 编码 agent 长期项目记忆）](cards/external-collection/robfromboulder-mini-brain-toolkit.md)

- 一句话: 给 AI 编码 agent 的长期项目记忆工具包：Claude Code、Codex 等通用，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/robfromboulder/mini-brain-toolkit
- 调用: 未安装，收藏备查

### [robinalexandre/claude-code-kit（Claude Code 工具包技能集）](cards/external-collection/robinalexandre-claude-code-kit.md)

- 一句话: Claude Code 的技能、mod、hook 与状态栏工具包，附跨机配置同步引擎，共 15 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/robinalexandre/claude-code-kit
- 调用: 未安装，收藏备查

### [robpalmer99/claude-code-copywriting-skills（直复式文案 8 技能）](cards/external-collection/robpalmer99-claude-code-copywriting-skills.md)

- 一句话: 写直复式文案的 8 个 Claude Code 技能：找角度、写广告、过合规、总编把关，走完从定位到成稿。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/robpalmer99/claude-code-copywriting-skills
- 调用: 未安装，收藏备查

### [rogerchappel/agent-runbook-lint-skill（runbook lint 单技能）](cards/external-collection/rogerchappel-agent-runbook-lint-skill.md)

- 一句话: agent 自动化 runbook 的本地优先 lint 检查单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/rogerchappel/agent-runbook-lint-skill
- 调用: 未安装，收藏备查

### [rogerchappel/launchclip（启动视频与开源宣发包技能）](cards/external-collection/rogerchappel-launchclip.md)

- 一句话: 做可审阅的启动视频与开源宣发包：角色设计、视频生成、发布文案，树内 7 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/rogerchappel/launchclip
- 调用: 未安装，收藏备查

### [rollingedition/agent-skills（Rolling Edition 图书转 Agent 技能）](cards/external-collection/rollingedition-agent-skills.md)

- 一句话: 把 Rolling Edition 的图书做成 agent 技能：商业智能、数据治理、MCP 实战、开放表格式、搜索相关性、时序预测，共 6 个可交付技能。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/rollingedition/agent-skills
- 调用: 未安装，收藏备查

### [rosslevinsky/portable-agent-skills（可移植跨运行时技能集）](cards/external-collection/rosslevinsky-portable-agent-skills.md)

- 一句话: 运行时无关的技能文件集，Claude Code 与 Codex CLI 双跑：规划、澄清、评审、TDD、交接等 18 个技能。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/rosslevinsky/portable-agent-skills
- 调用: 未安装，收藏备查

### [runkids/skillshare（技能跨工具同步管理器）](cards/external-collection/runkids-skillshare.md)

- 一句话: 给技能、agent、MCP、插件与 hook 一个统一的家：一处编辑，同步到 Claude Code、Codex、Pi、OpenCode 等多个 AI 工具，附技能安全审计与团队共享。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/runkids/skillshare
- 调用: 未安装，收藏备查

### [runxhq/runx（带治理的技能运行时）](cards/external-collection/runxhq-runx.md)

- 一句话: 把技能当可治理运行时跑——技能可互相调用、权限显式收窄、每次执行留可验证凭证，92 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/runxhq/runx
- 调用: 未安装，收藏备查

### [rxsklife/claude-security-skills（安全审查技能集）](cards/external-collection/rxsklife-claude-security-skills.md)

- 一句话: 8 个只读、证据优先的安全技能：代码安全审查、全仓审计、密钥扫描、Supabase RLS、OWASP LLM 等，8 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/rxsklife/claude-security-skills
- 调用: 未安装，收藏备查

### [ryanduguid/australian-accounting-skills（澳洲会计技能集）](cards/external-collection/ryanduguid-australian-accounting-skills.md)

- 一句话: 给澳洲会计的 130 个 agent 技能：BAS、月结、工资、FBT、Division 7A 与信托等工作底稿，树内 130 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/ryanduguid/australian-accounting-skills
- 调用: 未安装，收藏备查

### [sageadvicellc/bowerloom（Harness 与 Agent 环境管理）](cards/external-collection/sageadvicellc-bowerloom.md)

- 一句话: 用 CLI + App 管 harness 与 agent 环境：工厂式交付四件套（接单、交付、交接、评审）加 wiki-keeper 笔记技能与 labs-to-blog 配方，共 12 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sageadvicellc/bowerloom
- 调用: 未安装，收藏备查

### [sahenjp/mekiki（开源发现与反抢注核查技能）](cards/external-collection/sahenjp-mekiki.md)

- 一句话: 只读的开源发现、比对、检查与反抢注（anti-slopsquatting）核查 MCP 服务器、CLI 与 Agent 技能，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sahenjp/mekiki
- 调用: 未安装，收藏备查

### [saki-orbit/link-to-content（社媒链接转内容技能）](cards/external-collection/saki-orbit-link-to-content.md)

- 一句话: 把小红书、抖音、快手、B站、微博链接转成内容：跨平台媒体转写、播客转飞书、X/B站转写与创作者归档，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/saki-orbit/link-to-content
- 调用: 未安装，收藏备查

### [samber/cc-skills-golang（Golang 开发技能集）](cards/external-collection/samber-cc-skills-golang.md)

- 一句话: Golang 开发的 agent 技能集：基准测试、CLI、并发、数据库、设计模式、文档等，共 46 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/samber/cc-skills-golang
- 调用: 未安装，收藏备查

### [sarojkjha/aaj-marketing-skills（营销数学层技能集）](cards/external-collection/sarojkjha-aaj-marketing-skills.md)

- 一句话: 营销数学层技能集：树内 172 个 SKILL.md（简介自述 86 个技能、71 个带确定性引擎，含复本）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sarojkjha/aaj-marketing-skills
- 调用: 未安装，收藏备查

### [satyakwok/ngindo（印尼语写作与翻译单技能）](cards/external-collection/satyakwok-ngindo.md)

- 一句话: 按语境写印尼语，并在印尼语与英语之间互译。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/satyakwok/ngindo
- 调用: 未安装，收藏备查

### [say8425/SimpleKorean（易懂韩语写作技能）](cards/external-collection/say8425-simplekorean.md)

- 一句话: 让 LLM 把技术文档和聊天回答写成简单易懂的韩语，源自 SimpleEnglish（ASD-STE100）的韩语派生项目。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/say8425/SimpleKorean
- 调用: 未安装，收藏备查

### [scavio-ai/skills（Scavio 网页数据 API 技能集）](cards/external-collection/scavio-ai-skills.md)

- 一句话: 51 个面向 Scavio 网页数据 API 的 Agent Skills：一个总技能加各数据源 API 技能，Airbnb、AliExpress、Grocery 等一站式取数。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/scavio-ai/skills
- 调用: 未安装，收藏备查

### [scenario-labs/skills（Scenario 生成媒体与 DCC 专家技能）](cards/external-collection/scenario-labs-skills.md)

- 一句话: 让 agent 经 Scenario MCP 生成可交付的图片、视频、音频与 3D：先选模型、先报价再花钱，并保持角色与品牌一致。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/scenario-labs/skills
- 调用: 未安装，收藏备查

### [scrolltide/ai-studio-skill（滚动驱动网站技能）](cards/external-collection/scrolltide-ai-studio-skill.md)

- 一句话: 让网站随滚动动起来的免费 Claude 技能：滚动影片、分层视差、自绘路径，取材自 Scrolltide 真实作品源码，1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/scrolltide/ai-studio-skill
- 调用: 未安装，收藏备查

### [sergebulaev/linkedin-skills（LinkedIn 内容技能集）](cards/external-collection/sergebulaev-linkedin-skills.md)

- 一句话: 12 个 LinkedIn 技能：写帖子、拟评论、分析信息流、建发布节奏，全在终端里完成。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sergebulaev/linkedin-skills
- 调用: 未安装，收藏备查

### [shadcn/improve（最强模型审计代码库、给便宜模型写计划）](cards/external-collection/shadcn-improve.md)

- 一句话: 用最强的模型审计代码库、写出可执行的改进计划，再交给便宜的模型去执行：严格只读审计，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/shadcn/improve
- 调用: 未安装，收藏备查

### [shaharsha/claude-skills（文档演示与品牌技能集）](cards/external-collection/shaharsha-claude-skills.md)

- 一句话: 作者发布的 Claude Code 技能索引与合集：Google 文档/幻灯片/表格同步、演示生成、品牌系统、图片生成、提示词工程、域名管理等。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/shaharsha/claude-skills
- 调用: 未安装，收藏备查

### [shanraisshan/claude-code-best-practice（从 vibe coding 到 agentic engineering）](cards/external-collection/shanraisshan-claude-code-best-practice.md)

- 一句话: 从 vibe coding 到 agentic engineering 的实践指南仓，附 9 个 agent 技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/shanraisshan/claude-code-best-practice
- 调用: 未安装，收藏备查

### [sheduxdev/beril（网络安全情报技能）](cards/external-collection/sheduxdev-beril.md)

- 一句话: 网络安全情报单技能：论坛、专家、工具、方法与证据链档案。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sheduxdev/beril
- 调用: 未安装，收藏备查

### [shenchuangwl/AI-to-Notion（AI 问答归档 Notion 技能）](cards/external-collection/shenchuangwl-ai-to-notion.md)

- 一句话: 把 Claude Code、Codex 等 AI 编程工具的问答、需求/问题/决策记录与文档归档为 Notion 页面的技能，1 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/shenchuangwl/AI-to-Notion
- 调用: 未安装，收藏备查

### [sherifabdlnaby/skills（手作日常 AI 技能集）](cards/external-collection/sherifabdlnaby-skills.md)

- 一句话: 作者日常经验手作的 AI 技能集：Git、Mise、CI/CD、K8s 排障、评审、快反馈模式等，自有约 20 个技能。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/sherifabdlnaby/skills
- 调用: 未安装，收藏备查

### [shervinemp/Skillmake（Agent Skills 格式的确定性超集）](cards/external-collection/shervinemp-skillmake.md)

- 一句话: Agent Skills 格式的确定性、可组合超集：Rust 参考编译器、lockfile、签名与 MCP 服务器。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/shervinemp/Skillmake
- 调用: 未安装，收藏备查

### [shifulegend/claude-ready（仓库就绪审计单技能）](cards/external-collection/shifulegend-claude-ready.md)

- 一句话: 一条命令让仓库就绪：审计仓库并搭出精简的 CLAUDE.md、作用域规则、权限与 hook，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/shifulegend/claude-ready
- 调用: 未安装，收藏备查

### [shihaanhussain/odysseus（动画与图像风格库技能）](cards/external-collection/shihaanhussain-odysseus.md)

- 一句话: 5,001 种动画、动态与图像风格，附 AI 提示词、负面提示词与视频方案，免费图库加 Claude 技能。
- 来源: 外部
- 许可: NOASSERTION
- 位置: https://github.com/shihaanhussain/odysseus
- 调用: 未安装，收藏备查

### [shimo4228/llm-as-judge（LLM 裁判评估器设计单技能）](cards/external-collection/shimo4228-llm-as-judge.md)

- 一句话: 设计 LLM-as-judge 评估器的单技能：二元 Yes/No 证据核查，给出唯一具名裁决并映射到下一步动作，答案不加总成分数，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/shimo4228/llm-as-judge
- 调用: 未安装，收藏备查

### [showheyohtaki/motion-prompt（动作词典技能）](cards/external-collection/showheyohtaki-motion-prompt.md)

- 一句话: 192 个动效、镜头、UI、网页与照片效果的动作词典：每个名字配一段动起来的示例，知道效果叫什么、不知道怎么做时查它，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/showheyohtaki/motion-prompt
- 调用: 未安装，收藏备查

### [shrek-abaper/sap-engineering-skill（SAP 工程技能）](cards/external-collection/shrek-abaper-sap-engineering-skill.md)

- 一句话: 面向 SAP 的原子化工程技能：ABAP 代码与业务逻辑分析、源码读写、单元测试与 Dump 诊断、实验调试、代码评审与传输就绪检查，4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/shrek-abaper/sap-engineering-skill
- 调用: 未安装，收藏备查

### [sickn33/agentic-awesome-skills（2750+ 技能巨型合集）](cards/external-collection/sickn33-agentic-awesome-skills.md)

- 一句话: 自称 2750+ agentic 技能的本地控制平面：目录发现、agent 自选、栈校验与规划，仓内实测 8,589 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sickn33/agentic-awesome-skills
- 调用: 未安装，收藏备查

### [sidharthrajaram/walle（给 coding agent 善后的清理单技能）](cards/external-collection/sidharthrajaram-walle.md)

- 一句话: 给 Claude Code、Codex 等 coding agent 善后的本地清理技能：扫残留文件、清上下文垃圾，附菜单栏工具，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sidharthrajaram/walle
- 调用: 未安装，收藏备查

### [silverstein/minutes（本地优先会议记录技能）](cards/external-collection/silverstein-minutes.md)

- 一句话: Granola/Otter 的本地优先替代：会议、通话、语音备忘在设备端转写成自有 Markdown，可被 agent 与 MCP 客户端查询。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/silverstein/minutes
- 调用: 未安装，收藏备查

### [sinkytiger/day-trader-skill-kr（韩国股票日内交易检查）](cards/external-collection/sinkytiger-day-trader-skill-kr.md)

- 一句话: 买入前检查一笔韩国股票（KOSPI/KOSDAQ）日内交易：先定止损与目标、万次回放、按最大风险定仓位，17 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sinkytiger/day-trader-skill-kr
- 调用: 未安装，收藏备查

### [skeptrunedev/call4me（编码 agent 打电话）](cards/external-collection/skeptrunedev-call4me.md)

- 一句话: 让编码 agent 替你打电话：基于 Telnyx + OpenAI GPT-Live 的 MCP 工具，agent 能直接拨号沟通。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/skeptrunedev/call4me
- 调用: 未安装，收藏备查

### [skill-smith/wordsmith（写作工匠单技能）](cards/external-collection/skill-smith-wordsmith.md)

- 一句话: 起草、改写、收紧、校对文本：44 个命令分 build / evaluate / refine / adapt / prepare 五科，保留原意、事实与作者声音，站不住的说法标出待核。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/skill-smith/wordsmith
- 调用: 未安装，收藏备查

### [skillland-io/skills（SKILL.md 校验修复技能）](cards/external-collection/skillland-io-skills.md)

- 一句话: 用 Skillland 校验器验证、修复、构建 SKILL.md 文件的技能，3 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/skillland-io/skills
- 调用: 未安装，收藏备查

### [skrodahl/delegate-to-local（本地模型写代码）](cards/external-collection/skrodahl-delegate-to-local.md)

- 一句话: Claude 负责规划和评审，本地模型负责写代码的分工技能，1 个 SKILL.md。
- 来源: 外部
- 许可: BSD-3-Clause
- 位置: https://github.com/skrodahl/delegate-to-local
- 调用: 未安装，收藏备查

### [smixs/fabrika（编码 Agent 信任系统技能集）](cards/external-collection/smixs-fabrika.md)

- 一句话: Fabrika 是给编码 Agent 的信任系统：运行手册、技能与钩子，让 Agent 写代码并证明其工作。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/smixs/fabrika
- 调用: 未安装，收藏备查

### [smixs/mentor（会话复盘洞察技能）](cards/external-collection/smixs-mentor.md)

- 一句话: 读你本地的 Claude Code / Codex 会话记录，写一份 /insights 风格的 HTML 复盘报告：做了什么、在哪丢时间、每个重复摩擦对应的具体修复办法，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/smixs/mentor
- 调用: 未安装，收藏备查

### [smixs/visual-story（视觉叙事单技能）](cards/external-collection/smixs-visual-story.md)

- 一句话: 给 agent 的视觉叙事：带机位的场景短片、交互式系统图、带转场的路演稿与 PDF，逐帧检查后交付链接。
- 来源: 外部
- 许可: CC-BY-4.0
- 位置: https://github.com/smixs/visual-story
- 调用: 未安装，收藏备查

### [smukh/founder-decisions（创始人决策 19 技能）](cards/external-collection/smukh-founder-decisions.md)

- 一句话: 24 篇文章、14 位思想者炼成的 19 个创始人决策技能，含离线提示词构建器与计算器。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/smukh/founder-decisions
- 调用: 未安装，收藏备查

### [solanabr/ai-kit（Solana 专家构建者配置技能）](cards/external-collection/solanabr-ai-kit.md)

- 一句话: 给 Solana 专家构建者的 Claude Code / Codex 配置：CLAUDE.md、agents、commands、hooks、rules、skills 与 settings，覆盖 Web、Anchor、Pinocchio 等，共 4 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/solanabr/ai-kit
- 调用: 未安装，收藏备查

### [sonlovinbot-team/Muse-animated-short-film（Muse 动画短片全流程）](cards/external-collection/sonlovinbot-team-muse-animated-short-film.md)

- 一句话: 在 Muse AI 上做动画短片的完整流程技能：人物设定、故事脚本、关键帧、视频、旁白到最终 MP4，适合 IP 故事、动画栏目和连续剧情。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sonlovinbot-team/Muse-animated-short-film
- 调用: 未安装，收藏备查

### [soul0710/story-narration-skills（长叙事口播视频脚本）](cards/external-collection/soul0710-story-narration-skills.md)

- 一句话: 写 30–120+ 分钟长叙事口播视频脚本的 7 个技能：立意、大纲、圣经设定、写作、分镜、审校、成片工作室。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/soul0710/story-narration-skills
- 调用: 未安装，收藏备查

### [ssinder/bioinformatics-agent-skills（计算生物学技能包）](cards/external-collection/ssinder-bioinformatics-agent-skills.md)

- 一句话: 计算生物学 agent 技能：RNA-seq、单细胞、蛋白质结构、分子动力学、肽设计，17 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ssinder/bioinformatics-agent-skills
- 调用: 未安装，收藏备查

### [st666xiao/claude-relay（多模型接力流程）](cards/external-collection/st666xiao-claude-relay.md)

- 一句话: Opus 指挥、干活模型执行、Haiku 验收、Sonnet 审查——靠流程约束分工，不靠模型自觉的多模型接力技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/st666xiao/claude-relay
- 调用: 未安装，收藏备查

### [stancsz/northstar（委派式 AI 团队技能）](cards/external-collection/stancsz-northstar.md)

- 一句话: 给 AI 团队下使命、让它自己担决策、你只验结果——六个协同技能管授权、验收与复盘，6 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/stancsz/northstar
- 调用: 未安装，收藏备查

### [starl3xx/ethical-genealogy-agent-kit（伦理家谱研究工具包）](cards/external-collection/starl3xx-ethical-genealogy-agent-kit.md)

- 一句话: 面向伦理化 AI 家谱研究的开源工具包与多平台插件。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/starl3xx/ethical-genealogy-agent-kit
- 调用: 未安装，收藏备查

### [starslingdev/skills（Agent 原生 CI 技能）](cards/external-collection/starslingdev-skills.md)

- 一句话: StarSling 的 agent 原生 CI 技能：给 CI 打分、加固安全、提速流水线，共 5 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/starslingdev/skills
- 调用: 未安装，收藏备查

### [staryone/motlab（代码化视频引擎技能）](cards/external-collection/staryone-motlab.md)

- 一句话: 视频即代码：每个场景是一个 canvas 页面，agent 按参考素材写场景，在查看器里逐帧改、再由无头 Chrome 渲染成 MP4，全程不调用 AI 图片/视频模型。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/staryone/motlab
- 调用: 未安装，收藏备查

### [sunmodza/picgrep（本地图片 grep 工具与技能）](cards/external-collection/sunmodza-picgrep.md)

- 一句话: 用 Rust 按对象、布局、OCR 与 CLIP 检索本地图片，面向终端与 AI Agent；本仓主体是检索工具。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sunmodza/picgrep
- 调用: 未安装，收藏备查

### [supabase/agent-skills（Supabase 官方 agent 技能）](cards/external-collection/supabase-agent-skills.md)

- 一句话: Supabase 官方的 agent 技能：数据库、Auth、Edge Functions、Realtime、Storage、向量、迁移与排障，附 Postgres 最佳实践技能，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/supabase/agent-skills
- 调用: 未安装，收藏备查

### [sybil-solutions/inference-optimisation-skill（本地 LLM 推理调优技能）](cards/external-collection/sybil-solutions-inference-optimisation-skill.md)

- 一句话: 本地 LLM 服务端调速技能：先算理论上限、一次只改一个变量、对照组交错测量，覆盖解码、推测解码、预填充、KV 缓存、启动与首 token 时间，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sybil-solutions/inference-optimisation-skill
- 调用: 未安装，收藏备查

### [sybil-solutions/skill-distill（会话蒸馏技能）](cards/external-collection/sybil-solutions-skill-distill.md)

- 一句话: 会话蒸馏技能：把一次好的 Claude Code/Codex 会话蒸馏成开源权重模型可复现的技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/sybil-solutions/skill-distill
- 调用: 未安装，收藏备查

### [systemoperators/claude-plugins（个人数据插件技能集）](cards/external-collection/systemoperators-claude-plugins.md)

- 一句话: System Operator 的 Claude Code 插件集（alto.index、tinydot 等），树内 280 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/systemoperators/claude-plugins
- 调用: 未安装，收藏备查

### [systoai-design/astra-animation（电影感 3D 产品片单技能）](cards/external-collection/systoai-design-astra-animation.md)

- 一句话: 教任意模型做电影感 3D 产品片：连续运镜、角色表现、卡点运动、原创声音与检查过的渲染，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/systoai-design/astra-animation
- 调用: 未安装，收藏备查

### [tadshino/free-model-rotation-skill-for-ai-agents（免费模型轮换运维单技能）](cards/external-collection/tadshino-free-model-rotation-skill-for-ai-agents.md)

- 一句话: 免费 LLM 运维单技能：每月从一手来源调研新免费模型与档位变化，定使用顺序与实测换模规则，根目录单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tadshino/free-model-rotation-skill-for-ai-agents
- 调用: 未安装，收藏备查

### [tamnguyendinh/Anvien（代码智能 MCP 技能）](cards/external-collection/tamnguyendinh-anvien.md)

- 一句话: 本地 MCP 代码智能工具的技能包：定位问题、找文件符号、验证调用链，仓内 78 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tamnguyendinh/Anvien
- 调用: 未安装，收藏备查

### [taomatoi/dig-and-apply（经验库与简历定制单技能）](cards/external-collection/taomatoi-dig-and-apply.md)

- 一句话: 建经验库、探索岗位、按已核实职位定制简历的求职单技能，根目录 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/taomatoi/dig-and-apply
- 调用: 未安装，收藏备查

### [techhorizonlabs/gearlist（来源核查过的 MCP 与技能清单）](cards/external-collection/techhorizonlabs-gearlist.md)

- 一句话: 来源核查过的 MCP 服务器、agent 技能与工具清单，附访问说明，6 个 SKILL.md。
- 来源: 外部
- 许可: NOASSERTION（仓库未声明标准 SPDX 许可）
- 位置: https://github.com/techhorizonlabs/gearlist
- 调用: 未安装，收藏备查

### [teng-lin/notebooklm-py（NotebookLM 客户端技能）](cards/external-collection/teng-lin-notebooklm-py.md)

- 一句话: NotebookLM 的 Python 客户端自带 agent 技能：根目录 1 个 SKILL.md，让 agent 能调用 NotebookLM 能力。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/teng-lin/notebooklm-py
- 调用: 未安装，收藏备查

### [tewarishishir/dataforge（指标数据流水线技能）](cards/external-collection/tewarishishir-dataforge.md)

- 一句话: 四个技能按项目清单构建指标流水线，技能本身不含你的目录、表或领域名（Databricks 与 DuckDB）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tewarishishir/dataforge
- 调用: 未安装，收藏备查

### [thatmike1/claude-skills（多 Agent 会话管理技能集）](cards/external-collection/thatmike1-claude-skills.md)

- 一句话: 同时跑多个 Claude Code / Codex agent 的技能与脚本：会话阅读、线程分诊、盲验委派、晨晚简报与思维结构化。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/thatmike1/claude-skills
- 调用: 未安装，收藏备查

### [thedotmack/claude-mem（跨会话持久记忆）](cards/external-collection/thedotmack-claude-mem.md)

- 一句话: 让 agent 在会话间持久化上下文：记录每个 session 的行为，AI 压缩后在未来 session 注入相关上下文，含 41 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/thedotmack/claude-mem
- 调用: 未安装，收藏备查

### [threerocks/article2media（文章一键转多平台媒体）](cards/external-collection/threerocks-article2media.md)

- 一句话: 把一篇文章或一条视频（抖音、B 站、YouTube，先转逐字稿）一键做成小红书图文、杂志长图、公众号排版和 AI 配音口播短视频，21 套主题、自动验收、零 npm 依赖，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/threerocks/article2media
- 调用: 未安装，收藏备查

### [timeqx/Be4fter（本地项目记忆技能）](cards/external-collection/timeqx-be4fter.md)

- 一句话: AI 编码 agent 的本地项目记忆单技能：交接任务、续写上下文，换会话不断档。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/timeqx/Be4fter
- 调用: 未安装，收藏备查

### [tise-genene/RAGE-SWARM（多 Agent 蜂群单技能）](cards/external-collection/tise-genene-rage-swarm.md)

- 一句话: xQc 式 rageprompting 多 agent 蜂群单技能，适配 Claude Code、Cursor、Codex 与 Gemini，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tise-genene/RAGE-SWARM
- 调用: 未安装，收藏备查

### [titanwings/distilly（思维蒸馏成技能）](cards/external-collection/titanwings-distilly.md)

- 一句话: 把「他们是怎么思考的」蒸馏成可复用的 Skills（默认分支就叫 dot-skill）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/titanwings/distilly
- 调用: 未安装，收藏备查

### [tomoyaf/tiktok-slideshow-skill（TikTok 幻灯片视频技能）](cards/external-collection/tomoyaf-tiktok-slideshow-skill.md)

- 一句话: 免费的 agent 技能：规划并制作 TikTok 幻灯片视频，兼容 Claude Code、Codex、Cursor、Gemini CLI，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tomoyaf/tiktok-slideshow-skill
- 调用: 未安装，收藏备查

### [tornikeo/declaude（Claude 残留规则取证技能）](cards/external-collection/tornikeo-declaude.md)

- 一句话: Agent 技能 + 只读取证扫描器：找出并修复 Claude 留下的静默覆盖、植入规则、隐藏拒绝、ML 破坏与机密泄露，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tornikeo/declaude
- 调用: 未安装，收藏备查

### [tradermonty/claude-trading-skills（股票交易 74 技能）](cards/external-collection/tradermonty-claude-trading-skills.md)

- 一句话: 给股票投资者与交易员的 Claude Code 技能：行情分析、技术图表、经济日历、选股器、交易策略开发，可交付约 74 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tradermonty/claude-trading-skills
- 调用: 未安装，收藏备查

### [trevhud/rote（把技能编译成确定性流水线）](cards/external-collection/trevhud-rote.md)

- 一句话: 把 AI agent 技能编译成便宜、快速、确定性的流水线，运行时不需要 LLM 参与，22 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/trevhud/rote
- 调用: 未安装，收藏备查

### [tt-a1i/archify（交互式图解技能）](cards/external-collection/tt-a1i-archify.md)

- 一句话: 把任何想法、计划或代码库变成漂亮交互式图表的 agent skill，面向 Claude Code / Codex 等，5 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tt-a1i/archify
- 调用: 未安装，收藏备查

### [tw93/Waza（工程习惯技能集）](cards/external-collection/tw93-waza.md)

- 一句话: 把你已经懂的工程习惯变成 Claude Code、Codex、Cursor 能跑的技能：check/health/hunt/learn/read/think/ui/write 8 个，树内 16 个 SKILL.md 含插件复本。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/tw93/Waza
- 调用: 未安装，收藏备查

### [ueberdosis/tiptap（Tiptap 编辑器集成技能）](cards/external-collection/ueberdosis-tiptap.md)

- 一句话: Tiptap 无头富文本编辑器框架仓内附带的 2 个 agent 技能：tiptap 集成技能与 create-pr，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ueberdosis/tiptap
- 调用: 未安装，收藏备查

### [umitunc/gemini-best-practice-skills（Gemini 与 Antigravity 最佳实践技能集）](cards/external-collection/umitunc-gemini-best-practice-skills.md)

- 一句话: 2026 Gemini 与 Google Antigravity 宪法、省 token 模型路由、确定性 hooks 与生产级 Agent 技能，覆盖工程、UI/动效、3D/CAD、游戏/VR、音乐/音频、视频与艺术。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/umitunc/gemini-best-practice-skills
- 调用: 未安装，收藏备查

### [uxpilot-ai/frontend-design-skill（UX Pilot 前端设计单技能）](cards/external-collection/uxpilot-ai-frontend-design-skill.md)

- 一句话: 先在 UX Pilot 画布上设计 UI、再落到代码里的前端设计单技能，适配 Claude Code、Codex 与 Cursor。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/uxpilot-ai/frontend-design-skill
- 调用: 未安装，收藏备查

### [vadiole/skills（触感与加载态技能）](cards/external-collection/vadiole-skills.md)

- 一句话: 触感与加载态技能 3 个：触觉反馈、加载状态与触摸交互。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/vadiole/skills
- 调用: 未安装，收藏备查

### [valeman/pyconformal（共形预测技能）](cards/external-collection/valeman-pyconformal.md)

- 一句话: 让 AI 编码 agent 直接用 pyconformal：100+ 共形预测与预测方法（表格回归、时间序列、风险控制、LLM 事实性过滤等），1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/valeman/pyconformal
- 调用: 未安装，收藏备查

### [vargHQ/skills（73 个 AI 视频技能）](cards/external-collection/varghq-skills.md)

- 一句话: 73 个 AI 视频技能：视频脚本、预演、分镜、配音、音效、评审等，覆盖 Claude Code、Codex、Grok、Cursor 等多个 agent。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/vargHQ/skills
- 调用: 未安装，收藏备查

### [vector-digital-studios/vector-digital-skills（西班牙语生产技能集）](cards/external-collection/vector-digital-studios-vector-digital-skills.md)

- 一句话: 经生产验证的西班牙语 agent 技能 18 个：内容、数据、研究、方法、运维、健康、安全与视频。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/vector-digital-studios/vector-digital-skills
- 调用: 未安装，收藏备查

### [vedantdhande04/matchcut-studio（动态拼贴短视频技能）](cards/external-collection/vedantdhande04-matchcut-studio.md)

- 一句话: 用 Claude 做动态拼贴 reels：带可编辑离线工作室、定时图层与音频混音的技能，根目录 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/vedantdhande04/matchcut-studio
- 调用: 未安装，收藏备查

### [vercel-labs/agent-browser（Agent 浏览器技能）](cards/external-collection/vercel-labs-agent-browser.md)

- 一句话: Vercel 出品的 agent 浏览器自动化 CLI 附带技能：浏览器操作、沙箱、部署与 WebMCP 生成，共 11 个 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/vercel-labs/agent-browser
- 调用: 未安装，收藏备查

### [vercel-labs/agent-skills（Vercel 官方 Agent 技能集）](cards/external-collection/vercel-labs-agent-skills.md)

- 一句话: Vercel 官方的 9 个 agent 技能：React/Next.js 最佳实践、Web 设计指南、视图过渡、Vercel 优化与部署，共 9 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/vercel-labs/agent-skills
- 调用: 未安装，收藏备查

### [vercel-labs/skills（npx skills 工具与找技能技能）](cards/external-collection/vercel-labs-skills.md)

- 一句话: 开源 agent 技能工具 `npx skills` 本体：装技能的命令行工具，仓内附带 1 个可交付技能 find-skills（帮你找技能）与内部自动化技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/vercel-labs/skills
- 调用: 未安装，收藏备查

### [verri0129-png/agent-skills（prune-my-md 指令文件修剪）](cards/external-collection/verri0129-png-agent-skills.md)

- 一句话: 可复用 Agent Skills 集，目前 1 个 SKILL.md（prune-my-md）：审计并修剪常驻加载的 AI 指令与记忆文件，先备份、给 diff、批准后才写。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/verri0129-png/agent-skills
- 调用: 未安装，收藏备查

### [vibe-motion/sound（视频音效技能）](cards/external-collection/vibe-motion-sound.md)

- 一句话: 给做视频的 Agent 找音效的单技能：把画面动作翻成英文关键词，按真人反馈排序，从 Pixabay、Freesound、Mixkit、Kenney 找音效，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX；仓库未声明开源许可）
- 位置: https://github.com/vibe-motion/sound
- 调用: 未安装，收藏备查

### [vinvcn/mattpocock-skills-zh-CN（Matt Pocock 技能简体中文版）](cards/external-collection/vinvcn-mattpocock-skills-zh-cn.md)

- 一句话: Matt Pocock 技能的简体中文本地化：人工审核每次更新、定期同步上游，支持 Claude、Codex 与 DSH 插件，共 39 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/vinvcn/mattpocock-skills-zh-CN
- 调用: 未安装，收藏备查

### [virgiliojr94/book-to-skill（书转技能）](cards/external-collection/virgiliojr94-book-to-skill.md)

- 一句话: 把技术书（PDF / EPUB / DOCX / HTML / Markdown / 纯文本 / RTF / MOBI）转成 Claude 系 Agent 技能——抽的是框架、心智模型、原则、技术和反模式，不是摘要。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/virgiliojr94/book-to-skill
- 调用: 未安装，收藏备查

### [voidd0/apify-skills（Apify 数据采集技能集）](cards/external-collection/voidd0-apify-skills.md)

- 一句话: 给 Claude Code、Codex、Copilot 与 Cursor 的 Apify 数据技能：广告库、应用商店数据、电商、招聘、房产、研报新闻等，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/voidd0/apify-skills
- 调用: 未安装，收藏备查

### [wanshuiyin/Auto-claude-code-research-in-sleep（ARIS 自主 ML 研究技能）](cards/external-collection/wanshuiyin-auto-claude-code-research-in-sleep.md)

- 一句话: ARIS：睡觉时让 agent 自己做 ML 研究——纯 Markdown 技能，跨模型互审、点子发现、实验自动化，共 197 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep
- 调用: 未安装，收藏备查

### [wavemanco/tuesday（求职 4 技能）](cards/external-collection/wavemanco-tuesday.md)

- 一句话: 求职 agent 技能：要不要投这份工作、面试准备、按真实经历改简历——每条建议都落在你的真实经历上，不替你编造。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/wavemanco/tuesday
- 调用: 未安装，收藏备查

### [wheakerd/axiom（Codex/Claude Code 工作流技能）](cards/external-collection/wheakerd-axiom.md)

- 一句话: 面向 Codex 与 Claude Code 的聚焦型工作流技能：把请求变成清晰可执行的任务，共 14 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/wheakerd/axiom
- 调用: 未安装，收藏备查

### [whozghiar/opengoal-modding-kb（OpenGOAL Modding 知识技能库）](cards/external-collection/whozghiar-opengoal-modding-kb.md)

- 一句话: 经核验的 OpenGOAL modding 知识，做成 Agent Skills：关卡编辑器、Remotion 视频、文档与写作，共 22 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/whozghiar/opengoal-modding-kb
- 调用: 未安装，收藏备查

### [why20261/douyin-competitor-radar（抖音竞品雷达技能）](cards/external-collection/why20261-douyin-competitor-radar.md)

- 一句话: 对比品牌在抖音的内容表现、互动数据与讨论趋势，输出差异、证据与可执行机会的竞品分析单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/why20261/douyin-competitor-radar
- 调用: 未安装，收藏备查

### [why20261/douyin-video-words（抖音视频文案提取）](cards/external-collection/why20261-douyin-video-words.md)

- 一句话: 输入抖音视频链接，用千问 LLM 做智能语音转写，把视频文案提取出来，支持普通话、粤语等方言及外语。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/why20261/douyin-video-words
- 调用: 未安装，收藏备查

### [why20261/kuaishou-opportunity-research（快手机会研究）](cards/external-collection/why20261-kuaishou-opportunity-research.md)

- 一句话: 研究快手搜索结果、作品结构、达人数据和用户反馈，筛选值得继续验证的机会，服务快手选题、增长与用户痛点分析。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/why20261/kuaishou-opportunity-research
- 调用: 未安装，收藏备查

### [will-wright-eng/skills（设计评审与研究方法技能集）](cards/external-collection/will-wright-eng-skills.md)

- 一句话: Claude Code 与其他编码 agent 的技能集：设计评审、自主研究方法、代码库架构、ADR 蒸馏等，共 19 个 SKILL.md。
- 来源: 外部
- 许可: 未标注（API 未返回 SPDX）
- 位置: https://github.com/will-wright-eng/skills
- 调用: 未安装，收藏备查

### [wondelai/skills（畅销书方法论技能库）](cards/external-collection/wondelai-skills.md)

- 一句话: 把畅销书的方法论做成 agent 技能：商业、营销、UX 与编码框架，树内 199 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/wondelai/skills
- 调用: 未安装，收藏备查

### [wshobson/agents（多 harness 插件市场）](cards/external-collection/wshobson-agents.md)

- 一句话: 面向多 harness 的 agentic 插件市场（Claude Code / Codex / Cursor / OpenCode / Copilot / Antigravity / Pi），含 185 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/wshobson/agents
- 调用: 未安装，收藏备查

### [xezom-labs/xezom-macos-accessibility（macOS 无障碍界面单技能）](cards/external-collection/xezom-labs-xezom-macos-accessibility.md)

- 一句话: macOS 无障碍界面单技能：根目录 1 个 SKILL.md（SwiftUI 原生 Mac 界面的无障碍构建与验证）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xezom-labs/xezom-macos-accessibility
- 调用: 未安装，收藏备查

### [xezom-labs/xezom-web-accessibility（Web 无障碍单技能）](cards/external-collection/xezom-labs-xezom-web-accessibility.md)

- 一句话: Web 无障碍单技能：根目录 1 个 SKILL.md（从开发初期就把无障碍带进网站与 Web 应用）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xezom-labs/xezom-web-accessibility
- 调用: 未安装，收藏备查

### [xiaoguo123456/qc-meteo（中国城市天气技能）](cards/external-collection/xiaoguo123456-qc-meteo.md)

- 一句话: 免费中国城市天气（3577 城）、中央气象台实时预警与数值预报 API：零依赖 CLI / AI Skill / Remote MCP，2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xiaoguo123456/qc-meteo
- 调用: 未安装，收藏备查

### [xiaoming728/mstack（从想法到可合并 PR 的 23 技能）](cards/external-collection/xiaoming728-mstack.md)

- 一句话: 23 个 agent 技能把想法带到可合并的 PR：think、spec、build、verify、ship，23 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xiaoming728/mstack
- 调用: 未安装，收藏备查

### [xikhar/papercraft（立体剪纸风游戏与动画技能）](cards/external-collection/xikhar-papercraft.md)

- 一句话: 手作立体剪纸风的 agent 技能：做游戏、交互场景、网页与动画，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xikhar/papercraft
- 调用: 未安装，收藏备查

### [xikhar/pixelcore（像素风游戏与动画单技能）](cards/external-collection/xikhar-pixelcore.md)

- 一句话: 像素风游戏与动画单技能：像素画场景、游戏、影片与循环动画，skills/pixelcore 下 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xikhar/pixelcore
- 调用: 未安装，收藏备查

### [xingkongliang/skills-manager（技能管理桌面应用）](cards/external-collection/xingkongliang-skills-manager.md)

- 一句话: 跨 50+ 编码工具管理、同步与组织 AI agent 技能的轻量桌面应用，树内 1 个 SKILL.md（manage-skills）。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xingkongliang/skills-manager
- 调用: 未安装，收藏备查

### [xraymemory/shrooms.md（用途未明单技能）](cards/external-collection/xraymemory-shrooms.md.md)

- 一句话: 仓库简介仅为一句口号、未说明用途的根目录单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/xraymemory/shrooms.md
- 调用: 未安装，收藏备查

### [yan-labs/yan-skills（Yan 的 Agent 技能集）](cards/external-collection/yan-labs-yan-skills.md)

- 一句话: Yan 的 agent 技能合集：Google Trends SEO 工作流、AI 新闻、外链、博客、出图与 agent 编队，共 11 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/yan-labs/yan-skills
- 调用: 未安装，收藏备查

### [yangchenghan2515/paper-snowball-no-s2（无 S2 文献滚雪球单技能）](cards/external-collection/yangchenghan2515-paper-snowball-no-s2.md)

- 一句话: 不用 Semantic Scholar API 的文献滚雪球单技能：走 OpenAlex 加本地 SPECTER2，根目录 SKILL.md。
- 来源: 外部
- 许可: Apache-2.0
- 位置: https://github.com/yangchenghan2515/paper-snowball-no-s2
- 调用: 未安装，收藏备查

### [ydmitry/skill-finder（找技能的技能）](cards/external-collection/ydmitry-skill-finder.md)

- 一句话: 任务来了先问「哪个已装技能能干这个」：在全机已装技能里按短语检索、读最佳匹配并出报告，还能把选中的技能拷进运行目录供新会话调用，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/ydmitry/skill-finder
- 调用: 未安装，收藏备查

### [yhyhlqzj-spec/agent-playbook（Agent 工作手册单技能）](cards/external-collection/yhyhlqzj-spec-agent-playbook.md)

- 一句话: Agent 工作手册单技能，skills/agent-playbook 下 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/yhyhlqzj-spec/agent-playbook
- 调用: 未安装，收藏备查

### [yikart/AiToEarn（AI 内容变现平台技能插件）](cards/external-collection/yikart-aitoearn.md)

- 一句话: 「用 AI 赚钱」的内容生产平台附带 Claude 插件技能：视频生成、剪辑、配音、图片、频道发布等 14 个技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/yikart/AiToEarn
- 调用: 未安装，收藏备查

### [yoorrard/hangeul-gosu（韩文 HWPX 文档技能）](cards/external-collection/yoorrard-hangeul-gosu.md)

- 一句话: 用 AI 制作并检查韩文（HWPX）文档：报告、计划书、提案的表与图按韩文排版，并核查文句、数值与个人信息。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/yoorrard/hangeul-gosu
- 调用: 未安装，收藏备查

### [yusufkaraaslan/Skill_Seekers（文档转技能技能）](cards/external-collection/yusufkaraaslan-skill-seekers.md)

- 一句话: 把文档站、GitHub 仓库、PDF 转成 Claude 技能，带自动冲突检测，2 个可交付技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/yusufkaraaslan/Skill_Seekers
- 调用: 未安装，收藏备查

### [yzfly/awesome-dsh-skills（DeepSeek Harness 技能清单）](cards/external-collection/yzfly-awesome-dsh-skills.md)

- 一句话: 清单型合集：DeepSeek Harness（DSH）技能的自动发现、验证与编目清单，仓内只有清单没有 SKILL.md 本体。
- 来源: 外部
- 许可: CC0-1.0
- 位置: https://github.com/yzfly/awesome-dsh-skills
- 调用: 未安装，收藏备查

### [z-k-i/remote-mode（远程模式技能）](cards/external-collection/z-k-i-remote-mode.md)

- 一句话: Codex 与 Claude Code 的远程模式单技能：远程开文件、放媒体，让 agent 在远端接着干活。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/z-k-i/remote-mode
- 调用: 未安装，收藏备查

### [zanwei/design-dna（参考 UI 转量化设计 DNA 单技能）](cards/external-collection/zanwei-design-dna.md)

- 一句话: 把参考 UI（图片、截图、网址）拆成量化的 Design DNA JSON——设计 token、定性风格、视觉效果——再按你的内容生成风格一致的 UI，单技能。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zanwei/design-dna
- 调用: 未安装，收藏备查

### [zayansalman/brew-secretary（V60 手冲咖啡单技能）](cards/external-collection/zayansalman-brew-secretary.md)

- 一句话: 按你的磨豆机、水与豆子适配 V60 配方、一次只改一个变量迭代的单技能，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zayansalman/brew-secretary
- 调用: 未安装，收藏备查

### [zbkkkkz/swiftui-guided-design（SwiftUI 受控设计单技能）](cards/external-collection/zbkkkkz-swiftui-guided-design.md)

- 一句话: AI 可以设计、你保持掌控：SwiftUI 设计先渲染提案，只建你批准的，再做像素级 diff 核对，1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zbkkkkz/swiftui-guided-design
- 调用: 未安装，收藏备查

### [zemul/wifi-optimizer（Wi-Fi 深度排查与优化技能）](cards/external-collection/zemul-wifi-optimizer.md)

- 一句话: macOS/Windows 的 Wi-Fi 深度排查技能：只读诊断，定位信道、带宽、AWDL、VPN 等根因，给最小修复方案并前后复测，根目录 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zemul/wifi-optimizer
- 调用: 未安装，收藏备查

### [zenstory-ai/drama-skills（AI 短剧/漫剧创作技能合集）](cards/external-collection/zenstory-ai-drama-skills.md)

- 一句话: 开源 AI 短剧/漫剧创作技能合集：剧本、角色资产、分镜、图片/视频提示词、审查，适配 Claude Code 与 Codex，共 12 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zenstory-ai/drama-skills
- 调用: 未安装，收藏备查

### [zenstory-ai/oh-story-claudecode（中文网文写作技能）](cards/external-collection/zenstory-ai-oh-story-claudecode.md)

- 一句话: 给 Claude Code / Codex / OpenCode 写中文网文的 agent 技能包：长短篇分析、扫描、写作、审校、封面、导入与发布。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zenstory-ai/oh-story-claudecode
- 调用: 未安装，收藏备查

### [zenstory-ai/oh-story（网文写作技能包）](cards/external-collection/zenstory-ai-oh-story.md)

- 一句话: 网文写作 Agent 技能包：扫榜、拆文、大纲细纲、长短篇连载、伏笔追踪、去 AI 味与封面生成，14 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zenstory-ai/oh-story
- 调用: 未安装，收藏备查

### [zenstory-ai/video-recap-skills（AI 视频解说技能包）](cards/external-collection/zenstory-ai-video-recap-skills.md)

- 一句话: AI 视频解说 Agent 技能包：自动切镜、看画面写解说词、配音混音合成成片，可导出剪映/CapCut 草稿，无需 GPU，共 2 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zenstory-ai/video-recap-skills
- 调用: 未安装，收藏备查

### [zhanghao123vip/ai-manju-skills（21 题材 AI 漫剧全流程技能）](cards/external-collection/zhanghao123vip-ai-manju-skills.md)

- 一句话: 21 个题材的 AI 漫剧全流程技能：一句点子生成企划案、资产图提示词、分集剧本、分镜与视频提示词，适配 Claude Code、WorkBuddy、DeepSeek。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zhanghao123vip/ai-manju-skills
- 调用: 未安装，收藏备查

### [zhuyansen/awesome-claude-video-skills（视频技能合集）](cards/external-collection/zhuyansen-awesome-claude-video-skills.md)

- 一句话: 专收「让编程 agent 做视频」的开源 skills 与工具包的清单型合集，带预览图，中文作者维护。
- 来源: 外部
- 许可: 见上游（API 标注 NOASSERTION）
- 位置: https://github.com/zhuyansen/awesome-claude-video-skills
- 调用: 未安装，收藏备查

### [zszdsze/metro-anything（Metro 单技能）](cards/external-collection/zszdsze-metro-anything.md)

- 一句话: Metro 主题的 agent 单技能，skills/metro 下 1 个 SKILL.md。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zszdsze/metro-anything
- 调用: 未安装，收藏备查

### [zubair-trabzada/geo-seo-claude（GEO 优先的 SEO 技能）](cards/external-collection/zubair-trabzada-geo-seo-claude.md)

- 一句话: GEO 优先的 SEO 技能：为 AI 搜索优化网站的可引用性、爬虫可见性与品牌权威。
- 来源: 外部
- 许可: MIT
- 位置: https://github.com/zubair-trabzada/geo-seo-claude
- 调用: 未安装，收藏备查
