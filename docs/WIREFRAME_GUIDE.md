# AIXERA 와이어프레임 작성 가이드

> HTML 기반 와이어프레임 표준 — 프론트엔드 개발 참고용 목업 화면

---

## 1. 개요

### 목적
- 프론트엔드 개발자가 화면 레이아웃, 컴포넌트 구성, 비즈니스 규칙을 빠르게 파악하도록 지원
- 기획자/디자이너 없이도 개발자가 즉시 구현 시작 가능한 수준의 상세 목업 제공
- 백엔드 API 설계와 프론트 화면을 동시에 참고할 수 있는 단일 문서

### 핵심 원칙

| 원칙 | 설명 |
|------|------|
| **Standalone HTML** | 외부 의존성 없음. 단일 `.html` 파일로 브라우저에서 바로 열림 |
| **목업 데이터** | 실제 데이터가 아닌 현실적인 더미 데이터. 업종/도메인에 맞는 구체적 데이터 사용 |
| **dev-note 필수** | 모든 화면에 프론트엔드 개발 가이드 (개발자 주석) 포함 |
| **API 더미** | 실제 API 미정 시 "더미 (새로 설계 필요)" 표기. 확정된 API는 테이블로 명시 |
| **wireframe-note** | 화면 상단에 "와이어프레임 — 목업 데이터" 안내 표시 |

---

## 2. 디렉토리 구조

```
{service}/docs/wireframes/
├── index.html              # 인덱스 (전체 화면 목록 + 구조도)
├── order-manage.html       # 개별 화면
├── business-partner.html
├── stock-status.html
└── ...
```

### 규칙

| 항목 | 규칙 |
|------|------|
| **위치** | `{service}/docs/wireframes/` (서비스별 분리) |
| **파일명** | kebab-case (예: `order-manage.html`, `stock-status.html`) |
| **인덱스** | 각 디렉토리에 `index.html` 필수 (전체 화면 목록 + 네비게이션) |
| **링크** | 인덱스에서 각 화면으로 링크, 각 화면에서 인덱스로 breadcrumb 링크 |

### 예시
```
mes/docs/wireframes/           # MES
smarthaccp/docs/wireframes/    # SmartHACCP
mdm/docs/wireframes/           # MDM
```

---

## 3. HTML 기본 템플릿

### 3-1. 개별 화면 템플릿

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{화면명} - {회사명} 와이어프레임</title>
<style>
  /* === 섹션 4의 CSS 컴포넌트 전체를 여기에 복사 === */
</style>
</head>
<body>
<div class="page">
  <!-- 페이지 헤더 -->
  <div class="page-header">
    <div>
      <div class="breadcrumb"><a href="index.html">&larr; 와이어프레임 목록</a> / {카테고리}</div>
      <h1>{화면명}</h1>
    </div>
    <div style="display:flex;gap:8px;">
      <!-- 상단 액션 버튼 -->
    </div>
  </div>

  <!-- 와이어프레임 안내 -->
  <div class="wireframe-note">
    <strong>와이어프레임</strong> &mdash; 실제 데이터가 아닌 목업 데이터입니다. 프론트엔드 레이아웃 참고용.
  </div>

  <!-- 개발자 주석 (dev-note) — 섹션 5-2 참조 -->
  <div class="dev-note">
    <!-- ... -->
  </div>

  <!-- 화면 본문 컴포넌트 -->
</div>

<script>
// 모달 토글 등 인터랙션
function showModal(id) {
  document.getElementById(id).classList.remove('hidden');
}
function hideModal(id) {
  document.getElementById(id).classList.add('hidden');
}
</script>
</body>
</html>
```

### 3-2. 인덱스 페이지 템플릿

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{회사명} {서비스명} 화면 와이어프레임</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: 'Pretendard', -apple-system, sans-serif; background: #f5f5f5; color: #333; }
  .container { max-width: 1200px; margin: 40px auto; padding: 0 20px; }
  h1 { font-size: 28px; margin-bottom: 4px; }
  .sub { color: #888; margin-bottom: 32px; font-size: 14px; }

  .menu-group { margin-bottom: 36px; }
  .menu-group-header { display: flex; align-items: center; gap: 12px; margin-bottom: 14px; padding-bottom: 8px; border-bottom: 2px solid #333; }
  .menu-group-title { font-size: 16px; font-weight: 700; }
  .menu-group-badge { display: inline-block; font-size: 11px; padding: 3px 10px; border-radius: 12px; font-weight: 600; }
  .menu-group-desc { font-size: 12px; color: #888; margin-bottom: 14px; line-height: 1.6; }

  .cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
  .card { background: #fff; border: 1px solid #e0e0e0; border-radius: 10px; padding: 18px; text-decoration: none; color: inherit; transition: all .15s; display: block; }
  .card:hover { border-color: #333; transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,0,0,.08); }
  .card .title { font-size: 15px; font-weight: 600; margin-bottom: 4px; }
  .card .desc { font-size: 11px; color: #666; line-height: 1.5; }
  .card .tag { display: inline-block; font-size: 10px; padding: 2px 6px; border-radius: 3px; margin-top: 8px; }
  .tag.new { background: #e3f2fd; color: #1976d2; }
  .tag.crud { background: #f5f5f5; color: #666; }
  .tag.wip { background: #fff8e1; color: #f9a825; }
  .tag.diff { background: #fce4ec; color: #c62828; }

  .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 32px; }
  .stat { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 16px; text-align: center; }
  .stat .s-value { font-size: 24px; font-weight: 700; }
  .stat .s-label { font-size: 11px; color: #888; margin-top: 2px; }

  .footer { margin-top: 32px; padding-top: 16px; border-top: 1px solid #e0e0e0; font-size: 12px; color: #999; display: flex; justify-content: space-between; }

  /* 미팅 노트 (필요시) */
  .meeting-note { background: #e8f5e9; border: 1px solid #c8e6c9; border-radius: 8px; padding: 14px 18px; margin-bottom: 24px; font-size: 12px; color: #2e7d32; line-height: 1.7; }
  .meeting-note strong { color: #1b5e20; }
</style>
</head>
<body>
<div class="container">
  <h1>{회사명} {서비스명} 화면 와이어프레임</h1>
  <p class="sub">{설명} - 프론트엔드 개발 참고용 (각 화면을 클릭하여 레이아웃을 확인하세요)</p>

  <!-- 통계 -->
  <div class="stats">
    <div class="stat"><div class="s-value">{N}</div><div class="s-label">전체 화면</div></div>
    <!-- ... -->
  </div>

  <!-- 메뉴 그룹 -->
  <div class="menu-group">
    <div class="menu-group-header">
      <div class="menu-group-title">{그룹명}</div>
      <span class="menu-group-badge" style="background:{색상};color:{텍스트색상};">{배지}</span>
    </div>
    <div class="cards">
      <a class="card" href="{파일명}.html">
        <div class="title">{화면명}</div>
        <div class="desc">{설명}</div>
        <span class="tag crud">CRUD</span>
      </a>
      <!-- ... -->
    </div>
  </div>

  <div class="footer">
    <span>{회사명} {서비스명} 와이어프레임 v{버전}</span>
    <span>원본: <code>{원본 경로}</code></span>
  </div>
</div>
</body>
</html>
```

---

## 4. CSS 컴포넌트 라이브러리

> 아래 CSS를 **그대로 복사**하여 각 화면의 `<style>` 태그에 사용합니다.
> 모든 화면에 필요한 컴포넌트만 선택적으로 포함해도 됩니다.

### 4-0. 색상 팔레트

```
Primary (기본):    #333 / #555 (hover)
Success (성공):    #4caf50 / #2e7d32 (텍스트)
Warning (경고):    #ff9800 / #e65100 (텍스트)
Info (정보):       #2196f3 / #1565c0 (텍스트)
Danger (위험):     #e53935 / #c62828 (텍스트)
Purple (OEM):      #9c27b0 / #7b1fa2 (텍스트)
Background:        #f5f5f5
Surface:           #fff
Border:            #e0e0e0
Border Light:      #eee / #f0f0f0 / #f5f5f5
Text Primary:      #333
Text Secondary:    #666 / #555
Text Muted:        #888 / #999
Text Disabled:     #aaa / #bbb
```

### 4-1. Reset + Body

```css
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: 'Pretendard', -apple-system, sans-serif; background: #f5f5f5; color: #333; font-size: 13px; }
```

### 4-2. 페이지 레이아웃

```css
.page { max-width: 1400px; margin: 0 auto; padding: 20px; }
.page-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; }
.page-header h1 { font-size: 20px; font-weight: 600; }
.breadcrumb { font-size: 12px; color: #999; margin-bottom: 4px; }
.breadcrumb a { color: #999; text-decoration: none; }
```

### 4-3. 필터 바

```css
.filter-bar { display: flex; gap: 10px; align-items: center; margin-bottom: 16px; background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 12px 16px; flex-wrap: wrap; }
.filter-bar select, .filter-bar input { padding: 6px 10px; border: 1px solid #ddd; border-radius: 6px; font-size: 12px; background: #fff; }
.filter-bar input[type="text"] { width: 150px; }
.filter-bar .filter-label { font-size: 12px; color: #888; white-space: nowrap; }
.filter-bar .spacer { flex: 1; }
.filter-bar .sep { width: 1px; height: 20px; background: #e0e0e0; }
```

### 4-4. 버튼

```css
.btn { padding: 7px 16px; border-radius: 6px; font-size: 12px; cursor: pointer; border: 1px solid #ddd; background: #fff; }
.btn:hover { background: #f5f5f5; }
.btn-primary { background: #333; color: #fff; border-color: #333; }
.btn-primary:hover { background: #555; }
.btn-success { background: #4caf50; color: #fff; border-color: #4caf50; }
.btn-info { background: #2196f3; color: #fff; border-color: #2196f3; }
.btn-warn { background: #ff9800; color: #fff; border-color: #ff9800; }
```

### 4-5. 테이블 섹션

```css
.table-section { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; overflow: hidden; margin-bottom: 20px; }
.table-header { display: flex; align-items: center; justify-content: space-between; padding: 12px 16px; border-bottom: 1px solid #eee; }
.table-header h3 { font-size: 14px; font-weight: 600; }
.table-header .result-count { font-size: 12px; color: #888; }
.table-actions { display: flex; gap: 8px; }

table { width: 100%; border-collapse: collapse; }
th { padding: 10px 12px; text-align: left; font-size: 12px; font-weight: 600; color: #666; background: #fafafa; border-bottom: 1px solid #eee; white-space: nowrap; }
td { padding: 10px 12px; font-size: 13px; border-bottom: 1px solid #f5f5f5; }
tr:hover td { background: #f8f9ff; }
.amount { text-align: right; font-variant-numeric: tabular-nums; }
.checkbox-col { width: 36px; text-align: center; }
```

### 4-6. 상태 배지

```css
.status-badge { display: inline-block; padding: 3px 8px; border-radius: 4px; font-size: 11px; font-weight: 500; }
/* 도메인별로 커스터마이징 — 아래는 공통 예시 */
.status-badge.active { background: #e8f5e9; color: #2e7d32; }
.status-badge.inactive { background: #f5f5f5; color: #999; }
```

**도메인별 상태 배지 예시:**

```css
/* 발주 상태 (MES 영업) */
.status-badge.uploaded { background: #e3f2fd; color: #1565c0; }
.status-badge.requested { background: #fff3e0; color: #e65100; }
.status-badge.in-production { background: #f3e5f5; color: #7b1fa2; }
.status-badge.ready { background: #e8f5e9; color: #2e7d32; }
.status-badge.shipped { background: #e0e0e0; color: #555; }

/* HACCP 상태 */
.status-badge.normal { background: #e8f5e9; color: #2e7d32; }
.status-badge.caution { background: #fff3e0; color: #e65100; }
.status-badge.danger { background: #ffebee; color: #c62828; }
```

### 4-7. 타입/카테고리 배지

```css
.type-badge { display: inline-block; padding: 2px 6px; border-radius: 3px; font-size: 10px; font-weight: 600; }
.type-badge.food { background: #fff3e0; color: #e65100; }
.type-badge.dist { background: #e3f2fd; color: #1565c0; }
.type-badge.oem { background: #f3e5f5; color: #7b1fa2; }

.cat-badge { display: inline-block; padding: 2px 6px; border-radius: 3px; font-size: 10px; font-weight: 600; }
.cat-badge.main { background: #e3f2fd; color: #1565c0; }
.cat-badge.sub { background: #f5f5f5; color: #666; }
```

### 4-8. 대시보드 / 요약 카드

```css
/* 요약 카드 행 (발주관리 등) */
.summary-row { display: grid; grid-template-columns: repeat(5, 1fr); gap: 12px; margin-bottom: 20px; }
.summary-card { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 14px; text-align: center; cursor: pointer; transition: all .15s; }
.summary-card:hover { border-color: #999; }
.summary-card.active { border-color: #333; box-shadow: 0 0 0 1px #333; }
.summary-card .label { font-size: 11px; color: #888; margin-bottom: 2px; }
.summary-card .value { font-size: 22px; font-weight: 700; }
/* 컬러 바리에이션 — s1~s5 또는 의미적 클래스 사용 */
.summary-card.s1 { border-top: 3px solid #333; }
.summary-card.s2 { border-top: 3px solid #ff9800; }
.summary-card.s3 { border-top: 3px solid #2196f3; }
.summary-card.s4 { border-top: 3px solid #4caf50; }
.summary-card.s5 { border-top: 3px solid #9c27b0; }

/* 대시보드 카드 (재고현황 등) */
.dashboard-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 20px; }
.dash-card { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 20px; }
.dash-card .label { font-size: 12px; color: #888; margin-bottom: 4px; }
.dash-card .value { font-size: 28px; font-weight: 700; }
.dash-card .sub { font-size: 11px; color: #aaa; margin-top: 4px; }
.dash-card.warn { border-left: 3px solid #e53935; }
.dash-card.info { border-left: 3px solid #1976d2; }
.dash-card.ok { border-left: 3px solid #4caf50; }
.dash-card.total { border-left: 3px solid #333; }
```

### 4-9. Split 레이아웃 + 상세 패널

```css
.split-layout { display: grid; grid-template-columns: 1fr 400px; gap: 16px; }

.detail-panel { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; overflow: hidden; position: sticky; top: 20px; }
.detail-panel-header { padding: 16px; border-bottom: 1px solid #eee; background: #fafafa; }
.detail-panel-header h3 { font-size: 15px; font-weight: 600; margin-bottom: 4px; }
.detail-panel-header .sub { font-size: 12px; color: #888; }
.detail-section { padding: 16px; border-bottom: 1px solid #f0f0f0; }
.detail-section:last-child { border-bottom: none; }
.detail-section h4 { font-size: 13px; font-weight: 600; margin-bottom: 12px; color: #555; }
.info-grid { display: grid; grid-template-columns: 100px 1fr; gap: 8px 12px; font-size: 12px; }
.info-grid .label { color: #888; }
.info-grid .value { font-weight: 500; }

/* 테이블 행 선택 (split-layout용) */
tr { cursor: pointer; }
tr.selected td { background: #e8eaf6; }
```

### 4-10. 모달

```css
.modal-overlay { position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,.5); display: flex; align-items: center; justify-content: center; z-index: 100; }
.modal-overlay.hidden { display: none; }
.modal { background: #fff; border-radius: 12px; max-height: 90vh; overflow-y: auto; box-shadow: 0 20px 60px rgba(0,0,0,.2); }
.modal.sm { width: 560px; }
.modal.lg { width: 780px; }
.modal-header { padding: 20px 24px; border-bottom: 1px solid #eee; display: flex; align-items: center; justify-content: space-between; }
.modal-header h3 { font-size: 16px; font-weight: 600; }
.modal-close { background: none; border: none; font-size: 20px; color: #999; cursor: pointer; }
.modal-body { padding: 24px; }
.modal-footer { padding: 16px 24px; border-top: 1px solid #eee; display: flex; justify-content: flex-end; gap: 8px; }
```

### 4-11. 폼

```css
.form-group { display: flex; flex-direction: column; gap: 4px; margin-bottom: 16px; }
.form-group label { font-size: 12px; font-weight: 600; color: #555; }
.form-group label .req { color: #e53935; }
.form-group select, .form-group input, .form-group textarea { padding: 8px 10px; border: 1px solid #ddd; border-radius: 6px; font-size: 13px; font-family: inherit; }
.form-group.full { grid-column: 1 / -1; }

/* 등록/수정 폼 3열 그리드 */
.form-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-bottom: 16px; }
.form-actions { display: flex; justify-content: flex-end; gap: 8px; margin-top: 20px; padding-top: 16px; border-top: 1px solid #eee; }

/* 등록 섹션 (토글 표시) */
.register-section { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 24px; margin-bottom: 20px; display: none; }
.register-section.active { display: block; }
```

### 4-12. 업로드 영역

```css
.upload-area { border: 2px dashed #ddd; border-radius: 8px; padding: 40px 20px; text-align: center; color: #888; cursor: pointer; transition: all .15s; }
.upload-area:hover { border-color: #999; background: #fafafa; }
.upload-area .icon { font-size: 36px; margin-bottom: 8px; }
.upload-area .text { font-size: 13px; }
.upload-area .hint { font-size: 11px; color: #bbb; margin-top: 4px; }
```

### 4-13. 요청서 문서 형태

```css
.request-doc { border: 1px solid #ddd; border-radius: 8px; overflow: hidden; }
.request-doc-header { background: #f8f9fa; padding: 16px 20px; border-bottom: 1px solid #eee; display: flex; justify-content: space-between; align-items: center; }
.request-doc-header h4 { font-size: 15px; font-weight: 700; }
.request-doc-header .doc-meta { font-size: 11px; color: #888; text-align: right; line-height: 1.6; }
.request-doc-body { padding: 20px; }
.request-doc-body .info-row { display: grid; grid-template-columns: 90px 1fr 90px 1fr; gap: 8px; margin-bottom: 12px; font-size: 12px; }
.request-doc-body .info-row .lbl { color: #888; font-weight: 500; }
.request-doc-body .info-row .val { font-weight: 600; }
.request-doc-table { width: 100%; border-collapse: collapse; margin-top: 12px; }
.request-doc-table th { padding: 8px 10px; font-size: 11px; font-weight: 600; color: #666; background: #f5f5f5; border: 1px solid #eee; text-align: center; }
.request-doc-table td { padding: 8px 10px; font-size: 12px; border: 1px solid #eee; }
.request-doc-table .amt { text-align: right; font-variant-numeric: tabular-nums; }
.request-doc-table tfoot td { background: #fafafa; font-weight: 600; }
```

### 4-14. 개발자 주석 (dev-note)

```css
.dev-note { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; margin-bottom: 20px; overflow: hidden; }
.dev-note-header { background: #263238; color: #fff; padding: 10px 16px; font-size: 13px; font-weight: 600; display: flex; align-items: center; gap: 8px; }
.dev-note-header .icon { font-size: 15px; }
.dev-note-body { display: grid; grid-template-columns: 1fr 1fr; gap: 0; }
.dev-note-section { padding: 14px 16px; border-bottom: 1px solid #f0f0f0; }
.dev-note-section:nth-child(odd) { border-right: 1px solid #f0f0f0; }
.dev-note-section.full { grid-column: 1 / -1; }
.dev-note-section h5 { font-size: 11px; font-weight: 600; color: #999; text-transform: uppercase; letter-spacing: .5px; margin-bottom: 8px; }
.dev-note-section p { font-size: 12px; color: #555; line-height: 1.6; }
.dev-note-section .rule { display: flex; gap: 6px; align-items: flex-start; font-size: 12px; color: #555; margin-bottom: 4px; }
.dev-note-section .rule .dot { width: 5px; height: 5px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }
```

### 4-15. 알림 박스

```css
/* 와이어프레임 안내 (노란) */
.wireframe-note { background: #fffde7; border: 1px solid #fff9c4; border-radius: 6px; padding: 12px 16px; margin-bottom: 16px; font-size: 12px; color: #666; }
.wireframe-note strong { color: #f57f17; }

/* 플로우 안내 (파란) */
.flow-note { background: #e3f2fd; border: 1px solid #90caf9; border-radius: 6px; padding: 16px; margin-bottom: 16px; font-size: 12px; color: #1565c0; }

/* 유형 필터 안내 (녹색) */
.type-filter-note { background: #e8f5e9; border: 1px solid #c8e6c9; border-radius: 6px; padding: 10px 14px; font-size: 11px; color: #2e7d32; margin-bottom: 12px; }
```

### 4-16. API 더미 표시

```css
/* 스타일 A: 텍스트 중앙 */
.api-dummy-note { background: #f5f5f5; border: 1px solid #e0e0e0; border-radius: 6px; padding: 14px 16px; font-size: 12px; color: #888; text-align: center; }
.api-dummy-note strong { color: #666; }

/* 스타일 B: dashed border */
.api-dummy { background: #f5f5f5; border: 1px dashed #ccc; border-radius: 6px; padding: 14px 18px; font-size: 12px; color: #888; text-align: center; }
```

### 4-17. 재고수준 바 + 창고 그룹

```css
.stock-bar { display: flex; align-items: center; gap: 8px; }
.stock-level { height: 6px; flex: 1; background: #f0f0f0; border-radius: 3px; overflow: hidden; max-width: 80px; }
.stock-level .fill { height: 100%; border-radius: 3px; }
.fill.high { background: #4caf50; }
.fill.mid { background: #ff9800; }
.fill.low { background: #e53935; }

.warehouse-group { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; margin-bottom: 12px; overflow: hidden; }
.warehouse-header { display: flex; align-items: center; justify-content: space-between; padding: 14px 16px; background: #fafafa; border-bottom: 1px solid #eee; cursor: pointer; }
.warehouse-header:hover { background: #f0f0f0; }
.warehouse-header .wh-name { font-size: 15px; font-weight: 600; }
.warehouse-header .wh-meta { display: flex; gap: 16px; font-size: 12px; color: #666; }
.warehouse-header .wh-meta .warn { color: #e53935; font-weight: 600; }
```

### 4-18. 액션 번호 배지

```css
.action-num { display: inline-flex; align-items: center; justify-content: center; width: 20px; height: 20px; border-radius: 50%; font-size: 11px; font-weight: 700; color: #fff; margin-right: 4px; }
.action-num.n1 { background: #2196f3; }
.action-num.n2 { background: #ff9800; }
.action-num.n3 { background: #4caf50; }
```

### 4-19. 에러 상태

```css
.error-example { background: #ffebee; border: 1px solid #ffcdd2; border-radius: 6px; padding: 10px 14px; margin-top: 12px; font-size: 11px; color: #c62828; display: none; }
.error-example.show { display: block; }
```

### 4-20. API 테이블 (확정된 API용)

```css
.api-table { width: 100%; border-collapse: collapse; margin-top: 8px; }
.api-table th { padding: 6px 10px; font-size: 11px; font-weight: 600; color: #666; background: #f5f5f5; border: 1px solid #eee; text-align: left; }
.api-table td { padding: 6px 10px; font-size: 11px; border: 1px solid #eee; font-family: 'SF Mono', Consolas, monospace; }
.api-table .method { font-weight: 600; }
.api-table .method.get { color: #2196f3; }
.api-table .method.post { color: #4caf50; }
.api-table .method.put { color: #ff9800; }
.api-table .method.delete { color: #e53935; }
```

---

## 5. 컴포넌트 패턴 가이드

### 5-1. 4가지 레이아웃 유형

| 유형 | 설명 | 참조 |
|------|------|------|
| **리스트 뷰** | 필터바 + 테이블 (가장 기본) | 모든 목록 화면 |
| **리스트 + 요약 카드** | 상태별 요약 카드 + 필터바 + 테이블 | `order-manage.html` |
| **Split 레이아웃** | 왼쪽 목록 + 오른쪽 상세 패널 | `business-partner.html` |
| **그룹핑 + 대시보드** | 대시보드 카드 + 그룹별 테이블 | `stock-status.html` |

### 5-2. dev-note (개발자 주석) — 6개 필수 섹션

모든 화면에 `dev-note`를 포함하며, 아래 6개 섹션을 **반드시** 포함합니다:

```html
<div class="dev-note">
  <div class="dev-note-header">
    <span class="icon">&#128736;</span> 프론트엔드 개발 가이드 &mdash; {화면명}
  </div>
  <div class="dev-note-body">
    <!-- 1. 화면 역할 -->
    <div class="dev-note-section">
      <h5>화면 역할</h5>
      <p>이 화면의 주요 목적과 기능 설명</p>
    </div>

    <!-- 2. 화면 경로 & 데이터 구조 -->
    <div class="dev-note-section">
      <h5>화면 경로 &amp; 데이터 구조</h5>
      <p><code>/경로/패스</code><br>
        상태값, 데이터 구조 설명</p>
    </div>

    <!-- 3. 핵심 비즈니스 규칙 -->
    <div class="dev-note-section">
      <h5>핵심 비즈니스 규칙</h5>
      <div class="rule"><span class="dot" style="background:#2196f3;"></span> <span>규칙 1</span></div>
      <div class="rule"><span class="dot" style="background:#ff9800;"></span> <span>규칙 2</span></div>
    </div>

    <!-- 4. 프론트 구현 포인트 -->
    <div class="dev-note-section">
      <h5>프론트 구현 포인트</h5>
      <div class="rule"><span class="dot" style="background:#1976d2;"></span> <span>구현 포인트 1</span></div>
    </div>

    <!-- 5. API 엔드포인트 (full-width) -->
    <div class="dev-note-section full">
      <h5>API 엔드포인트</h5>
      <!-- API 미정 시: -->
      <div class="api-dummy-note">
        <strong>더미 (새로 설계 필요)</strong> &mdash; 실제 API는 개발 시 정의 예정
      </div>
      <!-- API 확정 시: api-table 사용 -->
    </div>

    <!-- 6. API 응답 필드 → 화면 매핑 (full-width, API 확정 시 필수) -->
    <div class="dev-note-section full">
      <h5>API 응답 필드 &rarr; 화면 영역 매핑 &nbsp;<code>{API 엔드포인트}</code></h5>
      <p style="margin-bottom:8px;color:#888;">API 설명 및 프론트 활용 방법 요약</p>
      <table class="api-table">
        <thead><tr><th>분류</th><th>응답 필드</th><th>타입</th><th>용도</th></tr></thead>
        <tbody>
          <!-- 그룹 헤더 -->
          <tr style="background:#f8f9ff;">
            <td colspan="4" style="font-weight:600;color:#555;">&#9654; {그룹명}</td>
          </tr>
          <!-- 필드 행 -->
          <tr>
            <td>{분류}</td>
            <td><code>{필드명}</code></td>
            <td>{타입}</td>
            <td>{화면에서의 용도 — 어디에 어떻게 표시하는지}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
```

**6번 섹션 (API 응답 필드 매핑) 작성 규칙:**

| 규칙 | 설명 |
|------|------|
| **필수 시점** | API가 확정된 화면에서 반드시 포함. API 미정 시 생략 가능 |
| **API별 1테이블** | 화면에서 사용하는 API가 여러 개면 각각 별도 테이블로 작성 |
| **그룹 헤더** | 관련 필드를 `▶ {그룹명}` 행으로 묶어 가독성 확보 (배경: `#f8f9ff`) |
| **타입 표기** | `int`, `string`, `decimal`, `bool`, `object?`, `string?` (nullable은 `?` 접미사) |
| **용도 컬럼** | "어떤 화면 영역에서 어떻게 사용하는지" 구체적 기술 (예: "품목별 뷰: `item_code`로 그룹핑") |
| **조건부 렌더링** | 필드 값에 따라 UI 분기가 있으면 용도 컬럼에 조건 명시 |
| **그룹핑 가이드** | 단일 API로 여러 뷰를 구성하면 별도 "프론트 그룹핑 가이드" 테이블 추가 |
| **필터 파라미터** | 필터가 있는 목록 API는 별도 "필터 파라미터" 테이블 추가 |

**참조 예시:**
- `mes/docs/wireframes/work-status.html` — 단일 API → 3가지 뷰 매핑 + 그룹핑 가이드 + 필터 파라미터
- `mdm/docs/wireframes/item.html` — 목록/상세 API 분리 + 대분류별 조건부 렌더링 매트릭스

**비즈니스 규칙 dot 색상 규칙:**
- `#2196f3` (파란) — 일반 정보/기능
- `#ff9800` (주황) — 주의/조건부 규칙
- `#4caf50` (초록) — 확인/성공 조건
- `#e65100` (진주황) — 중요 주의사항
- `#7b1fa2` (보라) — OEM/특수 도메인
- `#888` (회색) — 참고/보조 정보
- `#1976d2` (진파란) — 프론트 구현 포인트

### 5-3. 모달 사용법

```html
<!-- 모달 호출 버튼 -->
<button class="btn btn-primary" onclick="showModal('myModal')">열기</button>

<!-- 모달 본문 -->
<div class="modal-overlay hidden" id="myModal">
  <div class="modal sm">  <!-- sm: 560px / lg: 780px -->
    <div class="modal-header">
      <h3>모달 제목</h3>
      <button class="modal-close" onclick="hideModal('myModal')">&times;</button>
    </div>
    <div class="modal-body">
      <!-- 내용 -->
    </div>
    <div class="modal-footer">
      <button class="btn" onclick="hideModal('myModal')">취소</button>
      <button class="btn btn-primary">확인</button>
    </div>
  </div>
</div>

<script>
function showModal(id) { document.getElementById(id).classList.remove('hidden'); }
function hideModal(id) { document.getElementById(id).classList.add('hidden'); }
</script>
```

### 5-4. 상태 배지 규칙

상태 배지는 도메인별로 정의합니다. 색상 패턴:

| 상태 유형 | 배경색 | 텍스트색 | 예시 |
|-----------|--------|----------|------|
| 시작/신규 | `#e3f2fd` | `#1565c0` | 업로드, 접수, 신규 |
| 진행중 | `#fff3e0` | `#e65100` | 요청중, 진행중 |
| 특수 진행 | `#f3e5f5` | `#7b1fa2` | 생산중, 검사중 |
| 완료/성공 | `#e8f5e9` | `#2e7d32` | 출고준비, 활성, 완료 |
| 종료/비활성 | `#e0e0e0` | `#555` | 출고완료, 비활성 |
| 경고/위험 | `#ffebee` | `#c62828` | 부족, 초과, 에러 |

---

## 6. 도메인 적용 가이드

### 6-1. 서비스별 참고사항

| 서비스 | 와이어프레임 위치 | 특징 |
|--------|------------------|------|
| **MES** | `mes/docs/wireframes/` | 생산/재고/구매/판매/출하 화면. 업체별 영업 유형 분기 |
| **MDM** | `mdm/docs/wireframes/` | 품목/BOM/공정/라벨 기준정보. 비교적 단순한 CRUD |
| **SmartHACCP** | `smarthaccp/docs/wireframes/` | CCP 공정/기록/POP 화면. 모니터링 중심 |

### 6-2. 비즈니스 타입 배지 커스터마이징

영업 유형이나 도메인별로 타입 배지를 커스터마이징합니다:

```css
/* 광천김 MES — 영업유형 */
.type-badge.food { background: #fff3e0; color: #e65100; }  /* 식자재 */
.type-badge.dist { background: #e3f2fd; color: #1565c0; }  /* 유통 */
.type-badge.oem  { background: #f3e5f5; color: #7b1fa2; }  /* OEM */

/* SmartHACCP — CCP 유형 */
.type-badge.heating    { background: #ffebee; color: #c62828; }
.type-badge.detection  { background: #e3f2fd; color: #1565c0; }
.type-badge.cooling    { background: #e0f7fa; color: #00695c; }
```

### 6-3. 인덱스 페이지 배지 (인덱스 전용)

```css
/* 인덱스 카드 상단 메뉴 그룹 배지 */
.badge-food { background: #fff3e0; color: #e65100; }
.badge-dist { background: #e3f2fd; color: #1565c0; }
.badge-oem  { background: #f3e5f5; color: #7b1fa2; }
```

---

## 7. 체크리스트

### 개별 화면 완성 후

- [ ] 브라우저에서 `.html` 파일을 직접 열어 레이아웃 확인
- [ ] `wireframe-note` 안내 표시 존재
- [ ] `dev-note` 6개 필수 섹션 모두 포함 (화면 역할, 경로, 비즈니스 규칙, 구현 포인트, API 엔드포인트, API 응답 필드 매핑)
- [ ] breadcrumb에서 `index.html`로의 링크 동작
- [ ] 목업 데이터가 현실적이고 도메인에 맞는 구체적 값 사용
- [ ] 모달이 있다면 showModal/hideModal 동작 확인
- [ ] 상태 배지 색상이 상태 유형에 맞게 적용
- [ ] 금액/수량 컬럼에 `.amount` 클래스 적용 (우측 정렬)

### 인덱스 페이지 완성 후

- [ ] 모든 개별 화면으로의 링크가 올바르게 동작
- [ ] 화면 개수 통계 정확
- [ ] 메뉴 그룹별 분류 완료
- [ ] 버전 표기 포함

### 전체 완성 후

- [ ] 디렉토리명이 kebab-case 규칙 준수
- [ ] 모든 파일간 상호 링크 동작
- [ ] CSS 스타일이 이 가이드의 컴포넌트 라이브러리와 일치
