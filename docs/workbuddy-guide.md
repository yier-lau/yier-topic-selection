# 在 WorkBuddy 中安装

1. 下载 [WorkBuddy 版 ZIP](https://github.com/yier-lau/yier-topic-selection/releases/download/v1.2.0/topic-selection-v1.2.0-workbuddy.zip)。
2. 打开 WorkBuddy 桌面端，在侧栏进入「专家·技能·连接器」的「技能」页，选择「添加技能」中的「上传技能」，选中下载的 ZIP。
3. 在「已安装」中确认 `topic-selection` 已启用。开启新会话，从技能列表选择它，或输入「使用 topic-selection，帮我判断这个选题值不值得拍」。

更新时替换旧版，保持一个同名 Skill 处于启用状态。若客户端要求选择文件夹，解压后选择直接包含 `SKILL.md` 的 `topic-selection` 文件夹。安装后可用 [验收场景](../skills/topic-selection/references/tests.md) 检查选题调用和案例检索。

## 适配字段

WorkBuddy 包在通用版的 `name` 和 `description` 之外显式带有两个字段，作为对原适配包行为的保留。WorkBuddy Code CLI 文档将 `user-invocable` 的默认值列为 `true`。`agent_created` 来自原包的本地适配配置，其是否为桌面导入必需字段仍待宿主验证。

```yaml
agent_created: true
user-invocable: true
```

[WorkBuddy 桌面上传说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy Code CLI 技能字段](https://www.workbuddy.cn/docs/cli/skills)
