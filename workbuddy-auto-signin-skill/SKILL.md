---
name: workbuddy-auto-signin-skill
description: WorkBuddy / Qoder CN 每日自动签到与成长中心（Buddy 旅行奖励、派 Buddy、连登奖励）领取，覆盖从安装到使用。凡用户要求「自动签到」「领今日积分」「领 Buddy 旅行奖励」「查连续签到天数」「安装/配置 workbuddy-auto-signin」「设置每日定时签到」时使用本技能。底层调用官方开源脚本 workbuddy-auto-signin 的 signin.py，不修改脚本、不重复领取。
---

# workbuddy-auto-signin-skill

WorkBuddy / Qoder CN 每日自动签到与成长中心奖励（Buddy 旅行、派 Buddy、连登等）。核心是开源项目 [workbuddy-auto-signin](https://github.com/88lin/workbuddy-auto-signin) 的单文件 `signin.py`（仅标准库），本技能提供包装脚本与操作规范。脚本幂等，重复运行不会重复领取。

## 安装

```bash
git clone https://github.com/88lin/workbuddy-auto-signin.git <install-dir>/workbuddy-auto-signin
python3 <install-dir>/workbuddy-auto-signin/signin.py doctor   # 离线自检
python3 <install-dir>/workbuddy-auto-signin/signin.py status   # 只读验证
```

`<install-dir>` 为脚本安装位置，默认放在当前工作区，不要放进技能目录。

需已登录 WorkBuddy 桌面端（Windows / Linux 可用已登录的 CodeBuddy CLI）；Windows 把 `python3` 换成 `python`；无需 `pip install`。多账号可选：每个账号登录后 `bind <名字>`，用 `accounts` / `use` / `unbind` 管理；切号时完全关闭客户端并移走本机凭据文件，不要点「退出登录」。`accounts/` 是凭据副本，不入库、不分享。

## 使用

```bash
python3 <skill-dir>/scripts/run_signin.py auto   # 默认模式
```

包装器按 `--script` → 环境变量 `WORKBUDDY_SIGNIN_SCRIPT` → 常见目录（当前工作区及 `~/WorkBuddy/*/workbuddy-auto-signin/` 等，多份取最近更新）定位 `signin.py`；`--print-command` 只查看命令，`--account <名字|current>` 指定账号。也可直接运行 `signin.py`。

| 模式 | 作用 |
|------|------|
| `auto` | 签到（未签补签）+ 成长中心（幂等领取） |
| `status` / `doctor` | 只读查签到状态 / 离线检查凭据与环境 |
| `growth` / `claim` / `all` | 仅成长中心 / 仅签到 / 完整调试 |
| `silent` / `silent-poll` | 同 `auto` / 轮询，结果写日志而非 stdout |

## 汇报规则

- 每次请求只跑一次 `auto`；解析最后一行 JSON，用一两句中文如实转述 `report`。
- `needs_attention` 为 `true`、退出码非 0 或失败时补充具体原因；有 `update_hint` 一并告知；多账号逐个转述 `accounts[]`。
- 可顺带提及 `growth`（Buddy 去向与余额）和 `pending_activities`（未完成任务）。
- 不读取或输出任何 token、cookie、登录态及 `accounts/` 内容；不修改 `signin.py`。

## 输出字段

`report` 汇报话术；`result` 结果码；`today_credit` / `streak_days` / `total_credits` 签到数据；`remaining_credits` / `credits_gained` 余额与本次到账；`growth` 成长中心动作；`pending_activities` 未完成任务；`needs_attention` / `update_hint` 异常与更新提示。

## 定时

- WorkBuddy 自动化：指向 `run_signin.py auto`，每天 00:05；可加每 4 小时轮询（仍用 `auto`，顺带兜底补签）。
- 零 token：Windows 用上游 `install-windows.ps1`，macOS 用 launchd 模板。

## 排错

- 找不到脚本：按「安装」克隆，或用 `--script` / `WORKBUDDY_SIGNIN_SCRIPT` 指定。
- 运行异常：`doctor` 查本地凭据与环境，`status` 只读查服务端；凭据过期重新登录，多账号执行 `bind <名字> --force`。
- 超时：检查网络后重试，不要并发。怀疑重复领取：用 `status` 确认，勿连跑 `claim`。
