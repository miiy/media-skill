# Media Skills

English | [Simplified Chinese](README.zh-CN.md)

A collection of media-processing Skills for agent runtimes. Each Skill
lives in its own top-level directory and uses `SKILL.md` as the entry point;
scripts, dependencies, and bundled resources are managed inside that directory.

Installed Skill directories should contain only instructions, scripts,
dependency manifests, and bundled resources. At runtime, commands should use the
user workspace as the working directory. Inputs, outputs, local models,
downloads, and other runtime data should stay in the user workspace or another
location explicitly requested by the user, not in the Skill installation
directory.

## Skills

- [`video-edit-skill`](video-edit-skill/README.md): trim, transform, concatenate,
  and add intros or outros to local videos with FFmpeg
- [`transcribe-skill`](transcribe-skill/README.md): transcribe local audio and
  video into SRT subtitles
- [`file-analysis-skill`](file-analysis-skill/README.md): summarize local directory sizes,
  file counts, and export CSV reports
- [`video-grid-skill`](video-grid-skill/README.md): sample frames evenly from
  local videos and create contact sheets
- [`thumbnail-skill`](thumbnail-skill/README.md): generate JPEG thumbnails for
  local videos and images with one unified command
- [`kmplayer-ahk-skill`](kmplayer-ahk-skill/README.md): automate KMPlayer
  video grid captures on Windows with AutoHotkey v2
- [`html-ppt-skill`](html-ppt-skill/SKILL.md): HTML presentation reference;
  rules and workflows are not yet defined
- [`yt-dlp-skill`](yt-dlp-skill/README.md): inspect media formats and download
  audio or video
- [`browser-skill`](browser-skill/README.md): inspect rendered web pages, extract
  visible text, capture screenshots, and run focused browser checks
- [`md-to-docx-skill`](md-to-docx-skill/README.md): turn markdown drafts into
  Chinese Word documents with cover page, TOC field, header/footer, and table and
  mermaid handling; optional LibreOffice PDF export
- [`workbuddy-auto-signin-skill`](workbuddy-auto-signin-skill/README.md): install and run the
  WorkBuddy auto sign-in script for daily check-in, Buddy travel rewards, and
  growth-center tasks

See each Skill's `README.md` for installation details and command examples.
