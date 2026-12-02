# 仓库协作约定

- 本仓库为纯静态博客（`TOUGHNK`），`master` 分支同时自动发布至 GitHub Pages（`https://kongdada.github.io/`）与 Cloudflare Pages（`https://toughnk.pages.dev/`）。
- **发布流程**：每当收到「发布」指令时，先阅读并完整执行 [PUBLISH_CHECKLIST.md](./PUBLISH_CHECKLIST.md)（包含运行 `python3 scripts/check.py`），全部通过后再 `git commit` + `git push origin master` 并核验线上页面 HTTP 200 及最新内容生效。
