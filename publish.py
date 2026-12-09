#!/usr/bin/env python3
"""Regenerate index.html list, sitemap.xml and rss.xml from articles.json."""
import json, html, datetime, os
BASE = "https://homedoors.xyz/"
D = os.path.dirname(os.path.abspath(__file__))
arts = json.load(open(os.path.join(D, "articles.json"), encoding="utf-8"))
arts.sort(key=lambda a: a["date"], reverse=True)

items = []
for a in arts:
    items.append(
        '<div class="item">\n<h2><a href="%s">%s</a></h2>\n<p>%s <span class="tag">%s</span></p>\n</div>'
        % (a["file"], html.escape(a["title"]), html.escape(a["desc"]), html.escape(a["tag"]))
    )
index = open(os.path.join(D, "index.tpl.html"), encoding="utf-8").read().replace("<!--ITEMS-->", "\n".join(items))
open(os.path.join(D, "index.html"), "w", encoding="utf-8").write(index)

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (BASE, arts[0]["date"]),
      '<url><loc>%sabout.html</loc><lastmod>%s</lastmod></url>' % (BASE, arts[0]["date"])]
for a in arts:
    sm.append('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>' % (BASE, a["file"], a["date"]))
sm.append('</urlset>')
open(os.path.join(D, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

rss = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>', '<title>HomeDoors</title>',
       '<link>%s</link>' % BASE,
       '<description>Evidence-based explainers on nutrition, blood sugar and everyday metabolic health.</description>',
       '<language>en</language>']
for a in arts:
    d = datetime.datetime.strptime(a["date"], "%Y-%m-%d").replace(hour=9, tzinfo=datetime.timezone.utc)
    rss += ['<item>', '<title>%s</title>' % html.escape(a["title"]),
            '<link>%s%s</link>' % (BASE, a["file"]),
            '<guid>%s%s</guid>' % (BASE, a["file"]),
            '<pubDate>%s</pubDate>' % d.strftime("%a, %d %b %Y %H:%M:%S +0000"),
            '<description>%s</description>' % html.escape(a["desc"]), '</item>']
rss.append('</channel></rss>')
open(os.path.join(D, "rss.xml"), "w", encoding="utf-8").write("\n".join(rss) + "\n")
print("published %d articles; index, sitemap, rss updated" % len(arts))
