# 在 WorkBuddy 中安装

1. 下载 [WorkBuddy 版 ZIP](https://github.com/yier-lau/yier-topic-selection/releases/download/v1.2.1/topic-selection-v1.2.1-workbuddy.zip)。
2. 打开 WorkBuddy 桌面端，在侧栏进入「专家·技能·连接器」的「技能」页，选择「添加技能」中的「上传技能」，选中下载的 ZIP。
3. 在「已安装」中确认 Skill 已启用。开启新会话，从技能列表选择它，或输入「小二，帮我判断这个选题值不值得拍」。

更新时替换旧版，保持一个同名 Skill 处于启用状态。若客户端要求选择文件夹，解压后选择直接包含 `SKILL.md` 的 `topic-selection` 文件夹。安装后可用 [验收场景](../skills/topic-selection/references/tests.md) 检查选题调用和案例检索。

## 提交到 WorkBuddy 开放平台

在开放平台「配置技能」步骤上传同一份 WorkBuddy 版 ZIP。打包时会在 `SKILL.md` 加入平台要求的 `version`、`display_name`、`display_name_en`、`description_zh`、`description_en` 和 `author`，并带有桌面适配字段 `agent_created`、`user-invocable`。平台解析结果以开放平台实际回执为准。

[WorkBuddy 桌面上传说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy 开放平台技能规范](https://open.workbuddy.cn/docs/skill)
