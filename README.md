# 作品集网站

在线地址：https://rall-j.github.io/portfolio/

## 结构

- `gen.py`：唯一源文件，生成 `site/` 里的全部页面、样式和脚本
- `site/`：生成后的静态网页，GitHub Pages 直接发布这个目录
- `.github/workflows/deploy.yml`：push 到 `main` 后自动发布到 GitHub Pages

## 修改网站

1. 改 `gen.py`
2. 运行 `py -3 gen.py`，重新生成 `site/`
3. 提交并推送：

```bash
git add -A
git commit -m "更新网站"
git push
```

推送后 GitHub 自动重新发布，通常 1 分钟左右线上生效。
