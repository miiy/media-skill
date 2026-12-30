# workbuddy-auto-signin-skill

English | [简体中文](README.zh-CN.md)

An agent skill for WorkBuddy / Qoder CN daily check-in and growth-center
rewards (Buddy travel gifts, Buddy dispatch, streak rewards), covering the whole
path from installation to daily use. It wraps the open-source
[`workbuddy-auto-signin`](https://github.com/88lin/workbuddy-auto-signin) single-file
`signin.py` (standard library only) without modifying it. The script is
idempotent: an unsigned day is signed, a returned Buddy trip is claimed, and an
idle Buddy is dispatched only when daily slots remain; rerunning never
double-claims.

## Install

1. Have WorkBuddy desktop installed and signed in (on Windows/Linux, a signed-in
   CodeBuddy CLI also works) and `python3` available.
2. Clone the script (or download the ZIP) into `<install-dir>` (the current workspace is recommended), outside the skill directory:

```bash
git clone https://github.com/88lin/workbuddy-auto-signin.git <install-dir>/workbuddy-auto-signin
python3 <install-dir>/workbuddy-auto-signin/signin.py doctor   # offline self-check
python3 <install-dir>/workbuddy-auto-signin/signin.py status   # read-only auth/status check
```

On Windows use `python`. No `pip install` is needed.

## First-time setup (optional, multi-account)

Single account works with no setup. For multiple accounts, sign in to each one
in the desktop app and bind it once; then `auto` rotates through all bound
accounts:

```bash
python3 <install-dir>/workbuddy-auto-signin/signin.py bind work
python3 <install-dir>/workbuddy-auto-signin/signin.py accounts
python3 <install-dir>/workbuddy-auto-signin/signin.py use work
python3 <install-dir>/workbuddy-auto-signin/signin.py unbind home
```

When switching accounts, fully quit the desktop app and move/remove the local
credential file before signing in to the next account — do not click "Log out",
which revokes the token. Never commit or share `accounts/`; it holds local
credential snapshots.

## Usage

```bash
python3 <skill-dir>/scripts/run_signin.py auto
```

`auto` is the default mode (check-in + growth center). The wrapper resolves
`signin.py` via `--script`, `WORKBUDDY_SIGNIN_SCRIPT`, or common install
locations such as the current workspace and `~/WorkBuddy/*/workbuddy-auto-signin/`
(newest copy wins). Preview the command without running it:

```bash
python3 <skill-dir>/scripts/run_signin.py --print-command auto
```

Other modes: `status` (read-only), `doctor` (offline), `growth`, `claim`,
`silent`, `silent-poll`, `all`. Pass `--account <alias|current>` to target one
account. You can also call `signin.py` directly with the same arguments.

## Reporting

Parse the single JSON line printed by the script and relay its `report` field in
one or two plain-language sentences. When `needs_attention` is true, the exit
code is nonzero, or the run fails, add the concrete reason; mention
`update_hint` if present. For multi-account runs, report each entry in
`accounts[]`. Never read or echo tokens, cookies, or login-state files — the
script reads credentials locally on its own. Do not modify `signin.py`.

## Scheduling

- WorkBuddy automation (cross-platform): point it at
  `scripts/run_signin.py auto`, daily at 00:05; optionally add a 4-hour polling
  automation that still uses `auto` (also covers a missed check-in).
- Zero-token system schedule: use the upstream Windows `install-windows.ps1`
  or the macOS launchd template. See `SKILL.md` for details and troubleshooting.
