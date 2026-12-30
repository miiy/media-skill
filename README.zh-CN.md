# Media Skills

[English](README.md) | 中文

面向各类智能体的媒体处理 Skill 集合。每个可用 Skill 都放在独立的顶层目录中，
并以 `SKILL.md` 作为入口；脚本、依赖和资源也由该目录自行管理。

Skill 安装目录只存放说明、脚本、依赖清单和内置资源。运行时以用户工作区
作为工作目录，输入、输出、本地模型、下载文件等数据都保存在用户工作区或用户明确
指定的位置，不写入 Skill 安装目录。

## Skills

- [`video-edit-skill`](video-edit-skill/README.zh-CN.md)：使用 FFmpeg 对本地视频执行剪切、变换、拼接和添加片头片尾
- [`transcribe-skill`](transcribe-skill/README.zh-CN.md)：将本地音视频转写为 SRT 字幕
- [`file-analysis-skill`](file-analysis-skill/README.zh-CN.md)：统计本地目录大小、文件数量并导出 CSV 报告
- [`video-grid-skill`](video-grid-skill/README.zh-CN.md)：从本地视频均匀抽帧，生成视频网格图（contact sheet）
- [`thumbnail-skill`](thumbnail-skill/README.zh-CN.md)：使用统一命令为本地视频和图片生成 JPEG 缩略图
- [`kmplayer-ahk-skill`](kmplayer-ahk-skill/README.zh-CN.md)：在 Windows 上通过 AutoHotkey v2 操作 KMPlayer 生成视频网格图
- [`html-ppt-skill`](html-ppt-skill/SKILL.md)：HTML 演示文稿参考，目前仅收录参考链接，规则和流程待定
- [`yt-dlp-skill`](yt-dlp-skill/README.zh-CN.md)：查看媒体格式并下载音视频
- [`browser-skill`](browser-skill/README.zh-CN.md)：检查浏览器渲染后的网页、提取可见文本、生成截图并执行范围明确的浏览器检查
- [`md-to-docx-skill`](md-to-docx-skill/README.zh-CN.md)：把 markdown 源稿转成带封面、目录域、页眉页脚的中文 Word 文档，可选经 LibreOffice 转 PDF
- [`workbuddy-auto-signin-skill`](workbuddy-auto-signin-skill/README.zh-CN.md)：从安装到使用 WorkBuddy 自动签到，完成每日签到、Buddy 旅行奖励与成长中心任务

各 Skill 的安装方式和命令示例见对应目录的 `README.md` 或 `README.zh-CN.md`。
