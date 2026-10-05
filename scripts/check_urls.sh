#!/usr/bin/env bash
# 批量核验仓库中 URL 的可达性。
# 用法:
#   scripts/check_urls.sh                 # 自动扫描仓库内所有 md 文件中的 URL
#   scripts/check_urls.sh urls.txt        # 核验给定文件（每行一个 URL）
#
# 输出: TSV  ->  <http_code>\t<url>
# 说明:
#   200     直接可访问
#   403/406 站点存在，被反爬/Cloudflare 拦截（浏览器通常可访问）
#   000     连接超时或 DNS 失败（当前网络不可达）
set -uo pipefail

UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36"

check() {
  local url="$1" code
  code=$(curl -s -o /dev/null -w "%{http_code}" -L --max-time 20 -A "$UA" "$url" || echo "000")
  printf "%s\t%s\n" "$code" "$url"
}
export -f check
export UA

collect() {
  if [[ $# -ge 1 && -f "$1" ]]; then
    cat "$1"
  else
    grep -rhoE 'https?://[^ )|>"]+' --include='*.md' . | sed 's/[.,;]$//' | sort -u
  fi
}

collect "$@" | xargs -P 12 -I{} bash -c 'check "$@"' _ {} | sort
