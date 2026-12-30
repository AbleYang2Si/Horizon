#!/usr/bin/env bash
# 由 Mac Mini launchd 在每天 08:30 调用，触发 GitHub 上的日报 workflow。
# 用法:
#   ./scripts/dispatch-daily-summary.sh
#   ./scripts/dispatch-daily-summary.sh --dry-run

set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WORKFLOW="daily-summary.yml"
REF="main"
DRY_RUN=0

if [[ "${1:-}" == "--dry-run" ]]; then
    DRY_RUN=1
fi

export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:${PATH:-}"
export TZ="Asia/Shanghai"

log() {
    printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

cd "$REPO_DIR"

if ! command -v gh >/dev/null 2>&1; then
    log "[dispatchDaily][找不到 gh 命令]" >&2
    exit 1
fi

if ! gh auth status >/dev/null 2>&1; then
    log "[dispatchDaily][gh 未登录或凭证失效]" >&2
    exit 1
fi

# 已有任务在排队或运行时跳过，避免同一天重复出报。
run_state="$(
    gh run list --workflow "$WORKFLOW" --limit 10 --json status,conclusion,createdAt \
        | /usr/bin/python3 -c '
import json, sys
from datetime import datetime, timedelta, timezone

shanghai = timezone(timedelta(hours=8))
today = datetime.now(shanghai).date()
active = {"queued", "in_progress", "waiting", "pending", "requested"}
for run in json.load(sys.stdin):
    if run.get("status") in active:
        print("active")
        raise SystemExit(0)
    if run.get("conclusion") == "success" and run.get("createdAt"):
        created = datetime.fromisoformat(run["createdAt"].replace("Z", "+00:00")).astimezone(shanghai).date()
        if created == today:
            print("done")
            raise SystemExit(0)
print("none")
'
)"

if [[ "$run_state" == "active" ]]; then
    log "[dispatchDaily][已有日报任务在排队或运行，本轮跳过]"
    exit 0
fi

if [[ "$run_state" == "done" ]]; then
    log "[dispatchDaily][今日日报已成功生成，本轮跳过 date($(date '+%Y-%m-%d'))]"
    exit 0
fi

if [[ "$DRY_RUN" -eq 1 ]]; then
    log "[dispatchDaily][dry-run 通过，将触发 workflow(${WORKFLOW}) ref(${REF})]"
    gh workflow view "$WORKFLOW" >/dev/null
    exit 0
fi

log "[dispatchDaily][开始触发日报 workflow(${WORKFLOW}) ref(${REF})]"
gh workflow run "$WORKFLOW" --ref "$REF"
log "[dispatchDaily][触发成功 workflow(${WORKFLOW})]"
