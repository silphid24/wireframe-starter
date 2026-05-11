# 고객사 배포용(`dist/`) 와이어프레임 폴더 생성 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** MES + MDM 와이어프레임 HTML 파일을 `dist/` 폴더에 복사하고, 개발 전용 콘텐츠를 제거하고 "개발 검토 단계" 배너를 추가하여 고객사 배포 가능한 상태로 만든다.

**Architecture:** Python 스크립트로 HTML 파일을 일괄 복사·변환한다. div 블록은 중첩 깊이 카운터로 정확히 제거한다. index.html(서비스 목록 페이지)과 개별 화면 파일을 분리 처리한다.

**Tech Stack:** Python 3, 표준 라이브러리(os, re, shutil)만 사용

---

## File Structure

| 경로 | 역할 |
|------|------|
| `dist/index.html` | 통합 포털 (신규 생성) |
| `dist/mes/docs/wireframes/*.html` | MES 화면 42개 (복사+변환) |
| `dist/mdm/docs/wireframes/*.html` | MDM 화면 19개 (복사+변환) |
| `transform_dist.py` | 변환 스크립트 (실행 후 삭제해도 됨) |

---

### Task 1: 디렉터리 생성 및 HTML 파일 복사

**Files:**
- Create: `dist/mes/docs/wireframes/` (디렉터리)
- Create: `dist/mdm/docs/wireframes/` (디렉터리)

- [ ] **Step 1: 디렉터리 생성 및 파일 복사**

```bash
BASE="c:/Users/kyssm/OneDrive - 에스엠해썹/전사조직 - 프로젝트/@@ 25년 프로젝트/251105~260805 리빙라이프(식품업 고도화)_공장/30. 개발자료/33. 설계단계/Wireframe_고객dist/wireframe-starter/wireframe-starter"

mkdir -p "$BASE/dist/mes/docs/wireframes"
mkdir -p "$BASE/dist/mdm/docs/wireframes"

cp "$BASE/mes/docs/wireframes/"*.html "$BASE/dist/mes/docs/wireframes/"
cp "$BASE/mdm/docs/wireframes/"*.html "$BASE/dist/mdm/docs/wireframes/"
```

Expected: 42개(MES) + 19개(MDM) = 61개 HTML 파일 복사됨

- [ ] **Step 2: 복사 확인**

```bash
ls "$BASE/dist/mes/docs/wireframes/" | wc -l
ls "$BASE/dist/mdm/docs/wireframes/" | wc -l
```

Expected output: `42`, `19`

---

### Task 2: 변환 스크립트 작성

**Files:**
- Create: `wireframe-starter/wireframe-starter/transform_dist.py`

- [ ] **Step 1: transform_dist.py 생성**

```python
#!/usr/bin/env python3
"""dist 폴더용 와이어프레임 변환 스크립트"""
import os, re, shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIST_MES = os.path.join(BASE_DIR, 'dist', 'mes', 'docs', 'wireframes')
DIST_MDM = os.path.join(BASE_DIR, 'dist', 'mdm', 'docs', 'wireframes')

BANNER = (
    '<div style="background:#fff8e1;border-bottom:2px solid #f9a825;'
    'padding:10px 20px;font-size:13px;font-weight:600;color:#795548;'
    'text-align:center;position:sticky;top:0;z-index:999;">\n'
    '  &#9888;&nbsp; 개발 검토 단계 &mdash; 최종 확정 전 검토용 화면입니다\n'
    '</div>'
)

def remove_div_block(html, class_name):
    """클래스명으로 div 블록 제거 (중첩 div 정확 처리)"""
    pattern = re.compile(
        r'[ \t]*<div[^>]*\bclass="[^"]*\b' + re.escape(class_name) + r'\b[^"]*"[^>]*>',
        re.DOTALL
    )
    result = html
    while True:
        match = pattern.search(result)
        if not match:
            break
        start = match.start()
        pos = match.end()
        depth = 1
        end = pos
        while depth > 0 and pos < len(result):
            o = result.find('<div', pos)
            c = result.find('</div>', pos)
            if c == -1:
                break
            if o != -1 and o < c:
                depth += 1
                pos = o + 4
            else:
                depth -= 1
                pos = c + 6
                if depth == 0:
                    end = pos
        result = result[:start].rstrip('\n') + '\n' + result[end:].lstrip('\n')
    return result

def remove_tag_spans(html):
    return re.sub(r'[ \t]*<span class="tag[^"]*">.*?</span>', '', html, flags=re.DOTALL)

def remove_archive_cards(html):
    return re.sub(
        r'[ \t]*<a class="card"[^>]*data-version="archive"[^>]*>.*?</a>\s*',
        '', html, flags=re.DOTALL
    )

def remove_js_function(html, func_name):
    pattern = re.compile(
        r'\s*function\s+' + re.escape(func_name) + r'\s*\([^)]*\)\s*\{',
        re.DOTALL
    )
    result = html
    while True:
        match = pattern.search(result)
        if not match:
            break
        start = match.start()
        pos = match.end()
        depth = 1
        end = pos
        while depth > 0 and pos < len(result):
            o = result.find('{', pos)
            c = result.find('}', pos)
            if c == -1:
                break
            if o != -1 and o < c:
                depth += 1
                pos = o + 1
            else:
                depth -= 1
                pos = c + 1
                if depth == 0:
                    end = pos
        result = result[:start] + result[end:]
    return result

def add_banner(html):
    return re.sub(r'(<body[^>]*>)', r'\1\n' + BANNER, html, count=1)

def process_individual(fpath):
    with open(fpath, encoding='utf-8') as f:
        html = f.read()
    html = remove_div_block(html, 'dev-note')
    html = add_banner(html)
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  [개별] {os.path.basename(fpath)}')

def process_index(fpath):
    with open(fpath, encoding='utf-8') as f:
        html = f.read()
    html = remove_div_block(html, 'stats')
    html = remove_div_block(html, 'version-filter')
    html = remove_div_block(html, 'changelog')
    html = remove_archive_cards(html)
    html = remove_tag_spans(html)
    html = remove_js_function(html, 'filterVersion')
    html = remove_js_function(html, 'toggleChangelog')
    html = re.sub(r'\s*onclick="filterVersion\([^)]*\)"', '', html)
    html = re.sub(r'\s*data-version="[^"]*"', '', html)
    html = add_banner(html)
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  [인덱스] {os.path.basename(fpath)}')

def process_dir(dirpath):
    for fname in sorted(os.listdir(dirpath)):
        if not fname.endswith('.html'):
            continue
        fpath = os.path.join(dirpath, fname)
        if fname == 'index.html':
            process_index(fpath)
        else:
            process_individual(fpath)

if __name__ == '__main__':
    print('=== MES 처리 중...')
    process_dir(DIST_MES)
    print('=== MDM 처리 중...')
    process_dir(DIST_MDM)
    print('=== 완료!')
```

---

### Task 3: 변환 스크립트 실행

**Files:**
- Modify: `dist/mes/docs/wireframes/*.html`
- Modify: `dist/mdm/docs/wireframes/*.html`

- [ ] **Step 1: 스크립트 실행**

```bash
cd "c:/Users/kyssm/OneDrive - 에스엠해썹/전사조직 - 프로젝트/@@ 25년 프로젝트/251105~260805 리빙라이프(식품업 고도화)_공장/30. 개발자료/33. 설계단계/Wireframe_고객dist/wireframe-starter/wireframe-starter"
python transform_dist.py
```

Expected output:
```
=== MES 처리 중...
  [인덱스] index.html
  [개별] approval-inbox.html
  [개별] dashboard.html
  ...
=== MDM 처리 중...
  [인덱스] index.html
  ...
=== 완료!
```

- [ ] **Step 2: 변환 결과 검증 — dev-note 제거 확인**

```bash
grep -l "dev-note" "dist/mes/docs/wireframes/"*.html
grep -l "dev-note" "dist/mdm/docs/wireframes/"*.html
```

Expected: 출력 없음 (dev-note가 모두 제거됨)

- [ ] **Step 3: 변환 결과 검증 — 배너 추가 확인**

```bash
grep -c "개발 검토 단계" "dist/mes/docs/wireframes/index.html"
grep -c "개발 검토 단계" "dist/mes/docs/wireframes/sales-order.html"
```

Expected: `1`, `1`

- [ ] **Step 4: 변환 결과 검증 — changelog/stats 제거 확인 (index만)**

```bash
grep -c "changelog\|class=\"stats\"\|version-filter" "dist/mes/docs/wireframes/index.html"
grep -c "changelog\|class=\"stats\"\|version-filter" "dist/mdm/docs/wireframes/index.html"
```

Expected: `0`, `0`

---

### Task 4: 통합 포털 index.html 생성

**Files:**
- Create: `dist/index.html`

- [ ] **Step 1: 포털 HTML 파일 생성**

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>리빙라이프 시스템 와이어프레임</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: 'Pretendard', -apple-system, sans-serif; background: #f5f5f5; color: #333; }
  .banner { background: #fff8e1; border-bottom: 2px solid #f9a825; padding: 10px 20px;
    font-size: 13px; font-weight: 600; color: #795548; text-align: center;
    position: sticky; top: 0; z-index: 999; }
  .container { max-width: 760px; margin: 64px auto; padding: 0 20px; }
  .header { margin-bottom: 44px; text-align: center; }
  .header .client { font-size: 12px; color: #aaa; font-weight: 600;
    letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 10px; }
  .header h1 { font-size: 30px; font-weight: 700; margin-bottom: 10px; }
  .header .sub { font-size: 14px; color: #888; }
  .services { display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; margin-bottom: 44px; }
  .service-card { background: #fff; border: 1px solid #e0e0e0; border-radius: 12px;
    padding: 32px 28px; text-decoration: none; color: inherit;
    transition: all .18s; display: block; }
  .service-card:hover { border-color: #999; transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(0,0,0,.09); }
  .service-card .label { font-size: 11px; font-weight: 600; letter-spacing: 1px;
    text-transform: uppercase; margin-bottom: 10px; }
  .service-card .name { font-size: 24px; font-weight: 700; margin-bottom: 6px; }
  .service-card .eng { font-size: 12px; color: #aaa; margin-bottom: 14px; }
  .service-card .desc { font-size: 13px; color: #666; line-height: 1.6; margin-bottom: 18px; }
  .service-card .count { font-size: 13px; font-weight: 600; }
  .mes .label { color: #1565c0; }
  .mes .count { color: #1565c0; }
  .mes { border-top: 4px solid #1976d2; }
  .mdm .label { color: #2e7d32; }
  .mdm .count { color: #2e7d32; }
  .mdm { border-top: 4px solid #388e3c; }
  .footer { text-align: center; font-size: 12px; color: #bbb;
    padding-top: 20px; border-top: 1px solid #e8e8e8; }
</style>
</head>
<body>
<div class="banner">&#9888;&nbsp; 개발 검토 단계 &mdash; 최종 확정 전 검토용 화면입니다</div>
<div class="container">
  <div class="header">
    <div class="client">리빙라이프 &nbsp;|&nbsp; 식품 제조업</div>
    <h1>시스템 와이어프레임</h1>
    <p class="sub">서비스를 선택하여 화면 목록을 확인하세요</p>
  </div>
  <div class="services">
    <a class="service-card mes" href="mes/docs/wireframes/index.html">
      <div class="label">MES</div>
      <div class="name">생산 실행 시스템</div>
      <div class="eng">Manufacturing Execution System</div>
      <div class="desc">
        생산관리 · 작업지시 · POP<br>
        자재관리 · 출하관리 · 품질관리<br>
        구매관리 · 영업관리
      </div>
      <div class="count">42개 화면 &rarr;</div>
    </a>
    <a class="service-card mdm" href="mdm/docs/wireframes/index.html">
      <div class="label">MDM</div>
      <div class="name">기준정보 관리</div>
      <div class="eng">Master Data Management</div>
      <div class="desc">
        품목 · BOM · 라우팅<br>
        거래처 · 창고 · 공정<br>
        권한 · 공통코드 · 시스템 설정
      </div>
      <div class="count">19개 화면 &rarr;</div>
    </a>
  </div>
  <div class="footer">
    배포일: 2026-04-21 &nbsp;&middot;&nbsp; AIXERA &nbsp;&middot;&nbsp; 리빙라이프 식품업 고도화 프로젝트
  </div>
</div>
</body>
</html>
```

---

### Task 5: 최종 검증

- [ ] **Step 1: dist 폴더 파일 수 확인**

```bash
find dist -name "*.html" | wc -l
```

Expected: `62` (포털 1 + MES 42 + MDM 19)

- [ ] **Step 2: dev-note 잔존 여부 전수 확인**

```bash
grep -rl "class=\"dev-note\"" dist/
```

Expected: 출력 없음

- [ ] **Step 3: 배너 삽입 전수 확인**

```bash
grep -rL "개발 검토 단계" dist/
```

Expected: 출력 없음 (모든 파일에 배너 포함)
