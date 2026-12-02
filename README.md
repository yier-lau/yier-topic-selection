# 一贰 · 选题 Skill

把你的经历、笔记、观众评论和未成形的想法，变成有理由开拍的自媒体选题。也可以拿一个已经想好的题来判断它值不值得做、适合谁看、你手上的素材能不能讲清楚。

轻交互 · 重分析 · 轻交付 · 单一职责

## 下载与安装

| 你使用的工具 | 下载 v1.2.1 | 安装步骤 |
| --- | --- | --- |
| Codex 或其他兼容 Agent Skills 的工具 | [通用版 ZIP](https://github.com/yier-lau/yier-topic-selection/releases/download/v1.2.1/topic-selection-v1.2.1.zip) | [Codex 安装指南](docs/codex-guide.md) |
| WorkBuddy | [WorkBuddy 版 ZIP](https://github.com/yier-lau/yier-topic-selection/releases/download/v1.2.1/topic-selection-v1.2.1-workbuddy.zip) | [WorkBuddy 安装指南](docs/workbuddy-guide.md) |

装好后就可以从一句话开始。把示例里的素材换成你自己的。

> 小二，我记了三条观众常问的问题，帮我选一个最适合这周拍的方向，说说为什么。

显式点名 `topic-selection` 也可以直接调用。只说「帮我想几个选题」时，Skill 会先问是否用小二，本次任务确认一次即可。

## 它怎么帮你选

你可以让普通 AI 一次给出很多点子。这个 Skill 会先过一遍素材和受众，再解释哪些方向值得拍、手里已有的依据够不够。默认给 3–5 个候选及简短理由，素材较窄时按实际可用方向给结果。你有明确的数量要求时，材料不足的方向会标为待研究。

| 你现在需要什么 | Skill 怎么处理 |
| --- | --- |
| **快速** · 素材已经有了，直接选 | 用现有信息筛选，尽量少问 |
| **协作** · 想法还模糊，一起找 | 优先问一个会实质改变选题的问题 |
| **深度** · 想比较几个选题或研究同行案例 | 按需查研究库和可访问的原作品，交代依据和缺口 |

- **五维判断能不能做。** 检查对象、需求、价值、完整性和兑现条件。
- **九维判断值不值得做。** 从观众、传播和创作者三个角度定性比较，再结合素材准备度、时效和制作成本判断先做哪个。
- **复用创作者上下文。** 优先使用本轮素材、已有对话，以及你授权宿主读取的创作者资料。
- **只做选题。** 交付方向与筛选理由，需要详细交付时可用选题卡。定下选题后，标题和脚本等工作留给对应流程。

## 研究从哪里来

研究库收录木易杨的 **69 条**和亲爱的安先生的 **98 条**原作品来源记录，共 **167 条**，用于查找作品和研究线索。其中 **24 条**整理为结构化选题案例，结合一贰自己的研究与创作实践归纳方法。

研究资料区分作品观察、作者自述、方法归纳和待验证假设。索引标出缺稿与重复样本。现有研究缺少后台播放、留存、互动和画面数据，无法验证作品的传播效果。

[研究索引](skills/topic-selection/references/shared-research-topic-index.md) · [结构化案例库](skills/topic-selection/references/case-cards.md) · [研究来源与版权](skills/topic-selection/docs/research-sources.md)

## 项目信息

一贰有权授权的原创内容采用 MIT 协议。第三方作品、题名、品牌及相关权利由各权利人保留。[MIT 许可证](LICENSE) · [版本记录](CHANGELOG.md) · [反馈问题](https://github.com/yier-lau/yier-topic-selection/issues/new/choose)
