#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
배포용(`dist/`) 폴더 단일 HTML 빌드 스크립트
- dist/ 폴더의 MDM + MES 모든 와이어프레임을 1개 HTML 파일로 통합
- iframe srcdoc 방식으로 각 화면 격리 렌더링 (CSS/JS 충돌 없음)
- 좌측 사이드바 네비게이션(서비스 → 그룹 → 화면) + 우측 iframe 뷰어
- 사용법: python build_single_html.py
- 출력:  dist/wireframe-단일.html
"""
import re
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
OUT = DIST / "wireframe-단일.html"


def extract_title(html_content):
    m = re.search(r"<title>([^<]*)</title>", html_content)
    return m.group(1).strip() if m else "Untitled"


def parse_groups(index_path):
    """인덱스 HTML에서 menu-group 구조 파싱."""
    if not index_path.exists():
        return []
    content = index_path.read_text(encoding="utf-8")
    groups = []

    # menu-group 시작 위치 수집 (다음 시작 위치까지를 한 블록으로 처리)
    starts = [m.start() for m in re.finditer(r'<div class="menu-group">', content)]
    if not starts:
        return []
    starts.append(len(content))

    for i in range(len(starts) - 1):
        block = content[starts[i]:starts[i + 1]]
        title_m = re.search(r'<div class="menu-group-title">([^<]*)</div>', block)
        if not title_m:
            continue
        title = title_m.group(1).strip()

        cards = []
        for card_m in re.finditer(
            r'<a class="card"\s+href="([^"]+\.html)"[^>]*>\s*<div class="title">([^<]*)</div>',
            block,
        ):
            cards.append({"href": card_m.group(1), "title": card_m.group(2).strip()})
        if cards:
            groups.append({"title": title, "cards": cards})
    return groups


def build_service(service):
    """dist/{service}/docs/wireframes/ 의 모든 와이어프레임을 그룹별로 묶는다."""
    wf_dir = DIST / service / "docs" / "wireframes"
    index = wf_dir / "index.html"

    groups = parse_groups(index)

    used = set()
    out_groups = []
    for g in groups:
        cards = []
        for c in g["cards"]:
            fp = wf_dir / c["href"]
            if not fp.exists():
                continue
            cards.append({
                "id": f"{service}/{Path(c['href']).stem}",
                "title": c["title"],
                "html": fp.read_text(encoding="utf-8"),
            })
            used.add(c["href"])
        if cards:
            out_groups.append({"title": g["title"], "cards": cards})

    # 인덱스에 없는 와이어프레임은 "기타" 그룹으로
    orphans = []
    for fp in sorted(wf_dir.glob("*.html")):
        if fp.name == "index.html" or fp.name in used:
            continue
        body = fp.read_text(encoding="utf-8")
        orphans.append({
            "id": f"{service}/{fp.stem}",
            "title": extract_title(body),
            "html": body,
        })
    if orphans:
        out_groups.append({"title": "기타", "cards": orphans})

    return {"service": service.upper(), "groups": out_groups}


TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>리빙라이프 와이어프레임 — 산출물 제출용 (단일 패키지)</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background: #f5f5f5; height: 100vh; display: flex; flex-direction: column; overflow: hidden; color: #333; }

.top-banner { background: #fff9c4; border-bottom: 1px solid #ffe082; padding: 8px 16px; font-size: 12px; color: #f57f17; text-align: center; flex-shrink: 0; }
.top-banner strong { color: #e65100; }

.header { background: #fff; padding: 12px 20px; border-bottom: 1px solid #e0e0e0; display: flex; align-items: center; justify-content: space-between; flex-shrink: 0; }
.header .h-title { font-size: 16px; font-weight: 600; color: #222; }
.header .h-title .h-sub { font-size: 11px; font-weight: 500; color: #888; margin-left: 8px; }
.header .h-meta { font-size: 12px; color: #888; }

.layout { display: flex; flex: 1; overflow: hidden; }
.sidebar { width: 320px; background: #fff; border-right: 1px solid #e0e0e0; overflow-y: auto; padding-bottom: 16px; flex-shrink: 0; }
.main { flex: 1; overflow: hidden; background: #f5f5f5; }
.main iframe { width: 100%; height: 100%; border: none; background: #fff; display: block; }

.search-box { padding: 10px 14px; border-bottom: 1px solid #f0f0f0; position: sticky; top: 0; background: #fff; z-index: 5; }
.search-box input { width: 100%; padding: 7px 10px; border: 1px solid #ddd; border-radius: 6px; font-size: 12px; }
.search-box input:focus { outline: none; border-color: #1976d2; }

.svc-section { margin-top: 8px; }
.svc-title { padding: 10px 16px 6px; font-size: 11px; font-weight: 700; color: #999; text-transform: uppercase; letter-spacing: .5px; border-top: 1px solid #f5f5f5; }
.svc-title:first-of-type { border-top: none; }

.group { margin-bottom: 2px; }
.group-title { padding: 6px 16px; font-size: 11px; font-weight: 600; color: #666; background: #fafafa; border-top: 1px solid #f0f0f0; border-bottom: 1px solid #f0f0f0; }
.nav-item { padding: 7px 22px; font-size: 12px; color: #444; cursor: pointer; transition: background .12s; border-left: 3px solid transparent; }
.nav-item:hover { background: #f0f7ff; }
.nav-item.active { background: #e3f2fd; border-left-color: #1976d2; color: #0d47a1; font-weight: 600; }

.nav-item.hidden, .group.hidden, .svc-section.hidden { display: none; }

.empty-state { padding: 80px 30px; text-align: center; color: #aaa; font-size: 13px; }
</style>
</head>
<body>

<div class="top-banner">
  &#9888; <strong>산출물 제출용</strong> &mdash; 리빙라이프 식품업 고도화 프로젝트 와이어프레임 (단일 파일 패키지) &middot; MDM + MES
</div>

<div class="header">
  <div class="h-title">리빙라이프 와이어프레임<span class="h-sub">단일 HTML 패키지</span></div>
  <div class="h-meta" id="hMeta">화면을 선택하세요</div>
</div>

<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="search-box">
      <input type="search" id="search" placeholder="화면 검색 (예: 로케이션, 재고)" autocomplete="off">
    </div>
  </aside>
  <main class="main">
    <iframe id="viewer" title="와이어프레임 뷰어"></iframe>
  </main>
</div>

<script id="data" type="application/json">__DATA__</script>
<script>
(function(){
  var DATA = JSON.parse(document.getElementById('data').textContent);
  var sidebar = document.getElementById('sidebar');
  var viewer = document.getElementById('viewer');
  var hMeta = document.getElementById('hMeta');
  var search = document.getElementById('search');
  var allItems = [];
  var idMap = {};

  function buildService(svc) {
    var section = document.createElement('div');
    section.className = 'svc-section';
    section.dataset.svc = svc.service;
    var t = document.createElement('div');
    t.className = 'svc-title';
    t.textContent = svc.service;
    section.appendChild(t);

    svc.groups.forEach(function(g) {
      var grp = document.createElement('div');
      grp.className = 'group';
      var gt = document.createElement('div');
      gt.className = 'group-title';
      gt.textContent = g.title;
      grp.appendChild(gt);
      var label = svc.service + ' / ' + g.title;
      g.cards.forEach(function(c) {
        var item = document.createElement('div');
        item.className = 'nav-item';
        item.textContent = c.title;
        item.dataset.id = c.id;
        item.dataset.search = (c.title + ' ' + label).toLowerCase();
        item.addEventListener('click', function(){ selectItem(c.id); });
        grp.appendChild(item);
        allItems.push(item);
        idMap[c.id] = { item: item, card: c, label: label };
      });
      section.appendChild(grp);
    });
    sidebar.appendChild(section);
  }

  function selectItem(id) {
    var entry = idMap[id];
    if (!entry) return;
    allItems.forEach(function(x){ x.classList.remove('active'); });
    entry.item.classList.add('active');
    viewer.srcdoc = entry.card.html;
    hMeta.textContent = entry.label + ' / ' + entry.card.title;
    /* 사이드바 자동 스크롤 */
    var rect = entry.item.getBoundingClientRect();
    var sbRect = sidebar.getBoundingClientRect();
    if (rect.top < sbRect.top + 60 || rect.bottom > sbRect.bottom - 20) {
      entry.item.scrollIntoView({ block: 'nearest' });
    }
  }

  buildService(DATA.mdm);
  buildService(DATA.mes);

  if (allItems.length > 0) {
    selectItem(allItems[0].dataset.id);
  }

  search.addEventListener('input', function() {
    var q = this.value.trim().toLowerCase();
    allItems.forEach(function(it) {
      var match = !q || it.dataset.search.indexOf(q) >= 0;
      it.classList.toggle('hidden', !match);
    });
    document.querySelectorAll('.group').forEach(function(g) {
      var visible = g.querySelectorAll('.nav-item:not(.hidden)').length;
      g.classList.toggle('hidden', visible === 0);
    });
    document.querySelectorAll('.svc-section').forEach(function(s) {
      var visible = s.querySelectorAll('.group:not(.hidden)').length;
      s.classList.toggle('hidden', visible === 0);
    });
  });
})();
</script>

</body>
</html>
"""


def main():
    print("=== 단일 HTML 빌드 시작 ===")
    if not DIST.exists():
        print(f"[오류] dist 폴더가 없습니다: {DIST}")
        sys.exit(1)

    mdm = build_service("mdm")
    mes = build_service("mes")
    payload = {"mdm": mdm, "mes": mes}

    json_str = json.dumps(payload, ensure_ascii=False)
    # </script>가 JSON 문자열 안에 있으면 wrapping <script>를 닫아버림 → 차단
    json_str = json_str.replace("</", "<\\/")

    output = TEMPLATE.replace("__DATA__", json_str)
    OUT.write_text(output, encoding="utf-8")

    mdm_count = sum(len(g["cards"]) for g in mdm["groups"])
    mes_count = sum(len(g["cards"]) for g in mes["groups"])
    size_mb = OUT.stat().st_size / 1024 / 1024

    print(f"  MDM: {mdm_count}건 ({len(mdm['groups'])} 그룹)")
    print(f"  MES: {mes_count}건 ({len(mes['groups'])} 그룹)")
    print(f"  출력: {OUT}")
    print(f"  크기: {size_mb:.2f} MB")
    print("=== 완료 ===")


if __name__ == "__main__":
    main()
