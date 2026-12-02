# 发布新版本

1. 修改 `skills/topic-selection/` 中的通用内容，更新 [版本记录](../CHANGELOG.md)、[README](../README.md) 和两份 [Codex](codex-guide.md)／[WorkBuddy](workbuddy-guide.md) 指南中的版本与下载链接。
2. 检查 Skill 的相对引用、案例编号和原作品链接。确认公开文件只包含可分发材料，核对暂存清单和提交差异。
3. 合入 `main` 后，为对应提交创建版本标签。下面以 `v1.2.0` 为例，后续版本替换命令中的版本号。

   ```bash
   git tag -a v1.2.0 -m 'v1.2.0'
   git push origin main
   git push origin refs/tags/v1.2.0
   python scripts/package-release.py v1.2.0 dist
   ```

4. 打包脚本从指定标签读取整个 Skill 和许可证，为 WorkBuddy 附件加入上架元数据和桌面适配字段，取标签的数字部分作为 Skill 版本。解压两个附件核对后，把 `dist` 中这两个 ZIP 上传到同一标签的 GitHub Release。
5. 在未登录状态下打开仓库和 Release，核对 README 中的下载链接，下载附件并再次解压检查。
