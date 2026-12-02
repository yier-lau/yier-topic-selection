# 在 Codex 中安装

1. 下载 [通用版 ZIP](https://github.com/yier-lau/yier-topic-selection/releases/download/v1.2.0/topic-selection-v1.2.0.zip)，解压得到 `topic-selection` 文件夹。
2. 把整个文件夹复制到下面任一位置。仅在当前项目使用时选项目级。

   | 范围 | 解压后的入口 |
   | --- | --- |
   | 当前项目 | `<项目目录>/.agents/skills/topic-selection/SKILL.md` |
   | 当前用户 | `~/.agents/skills/topic-selection/SKILL.md`，Windows 对应 `%USERPROFILE%\.agents\skills\topic-selection\SKILL.md` |

3. 在对应项目开启新会话，输入 `$topic-selection` 并选择同名 Skill，或直接说「使用 topic-selection，帮我比较这两个方向」。

文件夹中的 `references`、`assets` 和 `docs` 随 Skill 一起复制。如果列表里找不到 Skill，先检查有没有多套一层 `topic-selection` 目录，再确认使用的是当前项目的会话。更新时替换旧 Skill 整个文件夹，填写过的创作者档案另存于你自己的工作区。

这个 Skill 使用 Markdown 指令和资料。读取个人资料或研究网上作品时，权限和可用性取决于 Codex 会话。可用 [验收场景](../skills/topic-selection/references/tests.md) 检查调用、研究检索和选题职责。

[OpenAI 官方安装路径说明](https://developers.openai.com/api/reference/cli#installation)
