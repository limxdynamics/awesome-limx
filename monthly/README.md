# Project of the month

Each month we pick one project from the list and write it up in depth. The newest pick sits at the top of the [gallery](https://limxdynamics.github.io/awesome-limx/), each pick gets its own article page, and [all picks](https://limxdynamics.github.io/awesome-limx/monthly/) are kept in an archive.

## Before the first pick

`upcoming.json` (`{"month": "YYYY-MM"}`) shows a "coming soon" card for that month at the top of the gallery while no month folder exists yet. Once a month folder is added, its pick replaces the card; the file can then be deleted.

## Adding a month

1. Copy `_template/` to a folder named after the month, e.g. `2027-01/`.
2. In `pick.json`, set `id` to the entry's anchor in the README (the part after `p-`).
3. Write `en.md` (required) and any of `cn.md`, `ja.md`, `ko.md`. Each starts with `# <headline>`, then one summary paragraph (shown on the gallery card), then the article under `## ` headings. Paragraphs, `- ` lists, `1. ` lists, `> ` quotes, links, **bold** and `code` are supported.
4. Run `python scripts/build_gallery.py --strict` to check, then `python scripts/build_gallery.py` to write `docs/`.

## Picking and writing

- Pick a project whose code is public and runs, ideally verified on a real LimX robot, with a usable README.
- Write in our own words. Every claim and number should come from the project's paper, README or project page, linked in the text.
- Before publishing, tell the authors and ask them to read it. Set `reviewed_by_author` to `true` only after they have, and the article will say so.
- Images and videos follow the gallery rule: link to them, don't copy them, unless the authors have given us permission in writing.

---

## 每月精选（中文说明）

每月从列表里选一个项目做深度介绍：最新一期显示在图库顶部，每期有独立的文章页，往期都收在归档页。

新增一期：复制 `_template/`，文件夹以月份命名（如 `2027-01/`）；在 `pick.json` 填写条目 id；写 `en.md`（必需）和 `cn.md` 等其他语言；运行 `python scripts/build_gallery.py`。

上线前：`upcoming.json` 写上月份，图库顶部会显示「即将揭晓」卡片；放进第一期后自动换成正式精选。

写作要求：用我们自己的话写，每个说法和数字都要能在论文、README 或项目主页找到出处并附链接；发布前请作者审阅，审阅后再把 `reviewed_by_author` 设为 `true`；图片和视频只放链接，除非作者书面同意。
