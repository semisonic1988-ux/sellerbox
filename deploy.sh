#!/usr/bin/env bash
# 셀러박스 배포: 빌드 -> 커밋 -> 푸시 -> GitHub Pages 활성화
set -euo pipefail
REPO="semisonic1988-ux/sellerbox"
cd "$(dirname "$0")"

python3 build.py

git add -A
git -c user.name="semisonic1988-ux" -c user.email="quicko888@gmail.com" \
  commit -m "셀러박스 사이트 빌드 $(date '+%Y-%m-%d %H:%M')" || echo "커밋할 변경 없음"

if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "https://github.com/${REPO}.git"
fi
git branch -M main
git push -u origin main

# Pages 활성화 (이미 켜져 있으면 PUT)
gh api -X POST "repos/${REPO}/pages" -f "source[branch]=main" -f "source[path]=/" >/dev/null 2>&1 \
  || gh api -X PUT "repos/${REPO}/pages" -f "build_type=legacy" -f "source[branch]=main" -f "source[path]=/" >/dev/null 2>&1 \
  || echo "Pages 설정은 GitHub 화면에서 확인하세요: https://github.com/${REPO}/settings/pages"

gh api "repos/${REPO}/pages" --jq '.html_url + " (status: " + .status + ")"' 2>/dev/null || true
