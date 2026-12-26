# [Rattle Hub](https://tianzhaoxjtu.github.io/rattle-lab/)

[打开学习导航 · Open the library](https://tianzhaoxjtu.github.io/rattle-lab/) · [发布记录 · Publishing runs](https://github.com/tianzhaoxjtu/rattle-lab/actions)

| 在线学习 · Open online | 课程内容 · Coverage | 源文件 · Source |
| --- | --- | --- |
| [Rattle Lab](https://tianzhaoxjtu.github.io/rattle-lab/rattle-lab.html) | 14 个模块、72 个单元、11 个项目 · 14 modules, 72 units and 11 projects | [rattle-lab.html](./rattle-lab.html) |
| [Rattle Course](https://tianzhaoxjtu.github.io/rattle-lab/Rattle-course-offline.html) | 4 个模块、21 节课 · 21 lessons across M01, M02, M03 and M07 | [Rattle-course-offline.html](./Rattle-course-offline.html) |

两套课程分别在当前浏览器保存进度。原版的章节链接仍可使用，根网址与 `#home` 现在打开导航。首页支持搜索（按 `/` 聚焦）、列表、下载、明暗主题与中英对照。新页面的标题和简介保留作者使用的语言。

Each course keeps separate progress in this browser. Existing Lab lesson links still work. The root URL and `#home` now open the library. Press `/` to search, switch views or themes, download a file or use bilingual mode. New titles and descriptions stay in their original language.

<a id="publish"></a>
## 添加页面 · Add a page

1. 把公开发布的 HTML 放进仓库根目录或普通子目录。保留根目录的 `index.html`，它是导航模板。使用 UTF-8，建议写好 `<title>` 和 `<meta name="description" content="…">`。没有标题时使用文件名。页面引用的图片、脚本和样式表请一起放入，并使用相对路径。
2. 在 GitHub Desktop 选择 `main`，检查本次文件，填写摘要，点击 **Commit to main** 和 **Push origin**。也可在 GitHub 网页直接上传到 `main`。
3. 在 [Actions](https://github.com/tianzhaoxjtu/rattle-lab/actions) 查看 **Publish Rattle Hub** 与 **pages build and deployment**。部署完成后刷新首页。后续重命名、替换或删除也会在下次成功部署后生效。

1. Add public HTML to the root or an ordinary subfolder. Keep the root `index.html` for the library template. Use UTF-8 and optionally set `<title>` and a standard description meta tag. The filename is the fallback title. Include images, scripts and stylesheets with relative paths.
2. In GitHub Desktop, select `main`, review the files, enter a summary, **Commit to main** and **Push origin**. You can also upload to `main` on GitHub.
3. Check **Publish Rattle Hub** and **pages build and deployment** in [Actions](https://github.com/tianzhaoxjtu/rattle-lab/actions). Refresh the library once deployment completes. Renaming, replacing or deleting files works the same way.

**示例 · Example**　`notes/proofs.html` → `https://tianzhaoxjtu.github.io/rattle-lab/notes/proofs.html`

本仓库公开。请只提交允许公开且代码可信的文件。各页面在同一来源运行，可以访问同源浏览器存储。请先备份重要笔记，不要上传密钥、私人资料或未审查的脚本。

This repository is public. Publish only trusted files intended for public access. All pages run on the same origin and can access its browser storage. Back up important notes and keep secrets, personal data and unreviewed scripts out of the repository.

## 维护 · Maintenance

- `main` 保存源文件。`gh-pages` 是自动生成的发布快照，请勿手动编辑。每次推送先运行临时仓库测试，再递归扫描 Git 跟踪的 `.html` 与 `.htm` 文件（扩展名大小写不限）。除根目录导航模板外，普通子目录中的 `index.html` 也会收录。隐藏路径、符号链接、`node_modules` 和 `__pycache__` 不参与构建。其他普通文件会随站点发布。
- `main` holds the source files. The generated `gh-pages` branch is replaced on publication and should not be edited manually. Pushes run a disposable repository test, then discover tracked HTML and HTM files recursively, case-insensitively, including nested index files. Hidden paths, symbolic links, `node_modules` and `__pycache__` are excluded. Other regular files ship with the site.
- 本地预览完整目录需要 Git 和 Python 3.10+，在仓库根目录执行以下命令。第二条命令使用空目录，浏览器打开输出的 `index.html`。
  For a full local preview with Git and Python 3.10+, run these commands from the repository root. Use an empty output directory and open the generated `index.html`.

```sh
python3 -B .github/scripts/test_library.py
python3 -B .github/scripts/library.py ../rattle-preview
```

独立学习资料 · Independent learning resources · [anthropics/rattle](https://github.com/anthropics/rattle)
