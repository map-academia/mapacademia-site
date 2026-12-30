# MaP Academia V1.5

Structure:
- `/` language gateway
- `/zh/` Chinese gateway
- `/zh/education/` Chinese education hub
- `/zh/education/neurobiology-of-early-adversity.html` first interactive education page
- `/en/` English placeholder
- `/ja/` Japanese placeholder

Upload all extracted files to the root of the GitHub repository and commit to `main`.

## Portfolio redesign (local draft)

The language gateways and homepages are generated from `scripts/build_portfolio.py`. To update the selected publications or translations:

```sh
python scripts/build_portfolio.py
python -m http.server 8769 --bind 127.0.0.1
```

The root, English, Chinese, and Japanese pages use `assets/portfolio.css`; previous courses, articles, education, tools, contacts and archive pages retain their original paths. The existing CNAME is unchanged. The independent care website is linked, not hosted here. The reflective health tool remains forthcoming. The sitemap intentionally lists substantive pages, not old skeleton content.

Before publishing, confirm copy/translations, publication metadata and service links, preview all layouts and check Search Console after the intended deployment. Do not publish this draft until reviewed.
