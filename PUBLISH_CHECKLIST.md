# TOUGHNK 发布前 Checklist

> **约定**：当作者发出「发布」指令时，Agent 必须先逐项执行本清单；**全部通过后**再执行 `git commit`、`git push origin master` 及线上可访问核验。若任意一项失败，先修复并重跑，严禁带病发布。

---

## 一、自动化静态检查（必跑）

在仓库根目录执行：

```bash
python3 scripts/check.py
```

脚本会自动校验以下 6 项硬门槛：

1. **核心部署文件存在**：`index.html`、`404.html`、`archives/index.html`、`about/index.html`、`assets/site.css`、`assets/site.js`、`.nojekyll`、`wrangler.jsonc`、`.assetsignore`。
2. **全站本地链接完整性**：扫描仓库内所有 `.html` 文件的本地 `href` / `src`，确保 **0 失效链接、0 缺失图片/资源**。
3. **域名无关性**：全站 HTML / CSS / JS 中不允许写死 `kongdada.github.io` 或 `toughnk.pages.dev` 绝对链接，保证双域名点击导航不互相跳串。
4. **文章篇数一致性**：核对首页（`index.html`）、归档页（`archives/index.html`）列出的文章条数与实际文章文件数量一致，且提示文案中的篇数同步更新。
5. **前端资源语法**：校验 `assets/site.js` 语法（`node --check`）及 `assets/site.css` 花括号闭合、基础 HTML 结束标签完整。
6. **工作区整洁度**：确认无临时调试文件或未清理的旧遗留产物误入提交，且 `PUBLISH_CHECKLIST.md`、`scripts/` 已列入 `.assetsignore`。

---

## 二、人工/视觉核对（涉及样式或新文章时）

- [ ] **浅色 / 深色模式**：确认无文字发虚、背景对比度不足、内嵌 SVG 出现刺眼色块等问题。
- [ ] **关键页面无断层**：首页个人区 + 纸张卡片列表、归档年份分组、关于页、新文章页（含 `← 所有文章`、章节编号、代码块复制、目录）、404 页。
- [ ] **本地预览已关闭**：确认发布前已停止临时的本地预览服务，不残留后台端口进程。

---

## 三、提交与双端发布

1. 检查变更列表：`git status -s`（确认无无关文件）。
2. 提交并推送至 `origin/master`：
   ```bash
   git add -A
   git commit -m "<type>(<scope>): <summary>"
   git push origin master
   ```
   > `master` 分支同时绑定 **GitHub Pages**（`https://kongdada.github.io/`）与 **Cloudflare Pages**（`https://toughnk.pages.dev/`），一次推送双端自动同步构建。

---

## 四、线上发布后核验（必做）

推送后等待约 30–60 秒，逐项确认：

- [ ] `https://kongdada.github.io/` 返回 HTTP `200`，且页面 `<title>` / 最新内容与本次提交一致（确认 GitHub Actions `pages-build-deployment` 成功）。
- [ ] `https://kongdada.github.io/assets/site.css` 与 `https://kongdada.github.io/notes/mattpocock-skills-guide.html` 返回 HTTP `200`。
- [ ] `https://toughnk.pages.dev/` 返回 HTTP `200` 且已同步到最新内容（国内直连若受 `pages.dev` 线路干扰，可记录现状并重点保证主访问链路可用）。
