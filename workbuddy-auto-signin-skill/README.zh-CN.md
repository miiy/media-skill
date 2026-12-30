# workbuddy-auto-signin-skill

[English](README.md) | 中文

WorkBuddy / Qoder CN 每日自动签到与成长中心奖励（Buddy 旅行礼物、派 Buddy、连登奖励）技能，覆盖**从安装到日常使用**的完整流程。底层调用开源项目 [`workbuddy-auto-signin`](https://github.com/88lin/workbuddy-auto-signin) 的单文件 `signin.py`（仅标准库），不修改脚本。脚本幂等：今天未签会补签，Buddy 旅行已到达会领奖励，Buddy 空闲且今日还有名额才会派出；重复运行不会重复领取。

## 安装

1. 已安装并登录 WorkBuddy 桌面端（Windows / Linux 也可用已登录的 CodeBuddy CLI），本机有 `python3`。
2. 克隆脚本（或下载 ZIP）到 `<install-dir>`（建议当前工作区），不要装进技能目录：

```bash
git clone https://github.com/88lin/workbuddy-auto-signin.git <install-dir>/workbuddy-auto-signin
python3 <install-dir>/workbuddy-auto-signin/signin.py doctor   # 离线自检
python3 <install-dir>/workbuddy-auto-signin/signin.py status   # 只读检查认证与今日状态
```

Windows 把 `python3` 换成 `python`，无需 `pip install`。

## 首次配置（可选，多账号）

单账号开箱即用。多账号时，每登录一个账号绑定一次，之后 `auto` 会自动轮转全部账号：

```bash
python3 <install-dir>/workbuddy-auto-signin/signin.py bind work
python3 <install-dir>/workbuddy-auto-signin/signin.py accounts
python3 <install-dir>/workbuddy-auto-signin/signin.py use work
python3 <install-dir>/workbuddy-auto-signin/signin.py unbind home
```

切换账号时先完全关闭桌面端、移走或删除本机凭据文件再登录下一个账号，不要点客户端里的「退出登录」（会吊销令牌）。`accounts/` 是本机凭据副本，不要提交或分享。

## 使用

```bash
python3 <skill-dir>/scripts/run_signin.py auto
```

`auto` 为默认模式（签到 + 成长中心）。包装器按 `--script` → `WORKBUDDY_SIGNIN_SCRIPT` → 常见安装位置（当前工作区及 `~/WorkBuddy/*/workbuddy-auto-signin/` 等，多份取最近更新）定位 `signin.py`。只查看解析出的命令：`python3 <skill-dir>/scripts/run_signin.py --print-command auto`。

其他模式：`status`（只读）、`doctor`（离线）、`growth`、`claim`、`silent`、`silent-poll`、`all`。`--account <别名|current>` 指定单个账号；也可以直接用相同参数调用 `signin.py`。

## 汇报

解析脚本输出的单行 JSON，把 `report` 字段用一两句中文如实转述。`needs_attention` 为 `true`、退出码非 0 或命令失败时补充具体原因；有 `update_hint` 一并告知。多账号结果在 `accounts[]` 中逐个汇报。不要读取或输出任何 token、cookie、登录态内容，凭据由脚本在本机自行读取；不要修改 `signin.py`。

## 定时

- WorkBuddy 自动化（跨平台）：指向 `scripts/run_signin.py auto`，每天 00:05 一次；可再加每 4 小时轮询（仍用 `auto`，顺带兜底补签）。
- 零 token 系统定时：Windows 用上游 `install-windows.ps1`，macOS 用 launchd 模板。详见 `SKILL.md`。
