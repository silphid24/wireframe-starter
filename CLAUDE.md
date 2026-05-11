# AIXERA 와이어프레임 스타터

> 프론트엔드 개발 참고용 와이어프레임을 기획자가 독립적으로 작성하는 레포

## 응답 언어
- 기본 응답 언어: 한국어

---

## 업체 정보

| 항목 | 값 |
|------|-----|
| **업체명** | 리빙라이프 |
| **업종** | 식품 제조업 |
| **사용 서비스** | MES, MDM |
| **특이사항** | - |

---

## 서비스 및 와이어프레임 경로

| 서비스 | 설명 | 경로 |
|--------|------|------|
| MES | 생산 실행 시스템 | `mes/docs/wireframes/` |
| MDM | 기준정보 관리 | `mdm/docs/wireframes/` |
| ~~SmartHACCP~~ | ~~HACCP 관리~~ (비활성) | `smarthaccp/docs/wireframes/` |

---

## 디렉토리 구조

```
├── CLAUDE.md                    # 이 파일 (프로젝트 지침)
├── README.md                    # 시작 가이드
├── .claude/commands/
│   └── wireframe.md             # /wireframe 커맨드
├── docs/
│   └── WIREFRAME_GUIDE.md       # CSS/패턴 가이드
├── mes/docs/wireframes/         # MES 와이어프레임
├── mdm/docs/wireframes/         # MDM 와이어프레임
├── smarthaccp/docs/wireframes/  # SmartHACCP 와이어프레임
├── transform_dist.py            # 배포용 변환 스크립트 (Python)
├── transform_dist.js            # 배포용 변환 스크립트 (Node.js)
└── dist/                        # 배포용(`dist/`) 출력 폴더 (복사 + 변환 결과물)
    ├── mes/docs/wireframes/
    └── mdm/docs/wireframes/
```

---

## 커맨드

| 명령어 | 설명 |
|--------|------|
| `/wireframe {service}` | 해당 서비스의 신규 와이어프레임 생성 |
| `/wireframe update {service} {screen}` | 기존 와이어프레임 수정 |
| `/wireframe {소스파일 경로}` | 소스 파일 기반 와이어프레임 생성 |
| `/wireframe dist` | 배포용(`dist/`) 폴더로 소스 복사 → 변환 스크립트 실행 (아래 섹션 참고) |

---

## 작업 플로우

```
/wireframe {service}       → 와이어프레임 생성
       ↓
  브라우저에서 HTML 확인    → 레이아웃 검토
       ↓
  개발팀에 전달             → 개발자가 직접 복제 프로젝트에 적용
```

---

## 주의사항

- **CSS는 가이드에서만**: `docs/WIREFRAME_GUIDE.md`의 CSS 컴포넌트를 사용. 임의 스타일 금지
- **API는 더미로**: 백엔드 API가 미정이므로, 모든 API 섹션은 `api-dummy-note`로 표시
- **기존 패턴 우선**: 같은 서비스에 기존 와이어프레임이 있으면 그 구조/스타일을 우선 따름
- **Standalone HTML**: 외부 의존성 없이 단일 `.html` 파일로 브라우저에서 바로 열림
- **`.env` 파일 금지**: `.env` 파일은 절대 수정/생성하지 않음
- **목업 데이터**: 업체 정보 테이블의 업종에 맞는 현실적인 더미 데이터 사용

---

## 수정·신규 작업 시 선질문 원칙

**수정·추가·변경·신규 페이지 생성** 요청을 받으면 **바로 구현하지 말고**, 먼저 다음을 점검한 뒤 의문점을 질문한다:

1. **잠재적 문제점**: 이 변경/신규 추가가 다른 화면/모듈/데이터 흐름에 부정적 영향을 주지 않는지
2. **추가 검토 필요 사항**: 요구사항에 명시되지 않았지만 결정이 필요한 세부 규칙 (예: 상태머신, 권한, 엣지 케이스, 연동 화면 범위)
3. **개선 가능 부분**: 요청된 범위를 넘어서 함께 반영하면 더 좋은 아이디어

질문할 게 있으면 작업 전에 정리해서 물어보고, 답변을 받은 뒤에야 실제 작업을 시작한다.

### 적용 규칙

- **단순 수정** (오타·라벨·색상·문구 한 줄 수정): 질문 없이 바로 진행
- **복합 수정** (2개 이상 파일, 비즈니스 규칙 변경, 상태머신, 데이터 구조, UX 흐름): 반드시 질문 단계를 거침
- **신규 페이지 생성**: 항상 질문 단계를 거침. 최소 확인 항목:
  1. 레이아웃 유형 (리스트 / Split / 대시보드 / 모바일)
  2. 필터·검색 조건
  3. 연동되는 기존 화면과 데이터 흐름
  4. 상태 정의 (status enum)
  5. 권한 범위 (누가 접근/수정 가능한지)
  6. 모바일/데스크톱 여부
  7. 목업 데이터 기준 (업체·품목·수량)
- 질문은 번호 매겨서 명확히 제시 (1, 2, 3...)
- 각 질문에 선택지(A/B/C) 또는 예상 답변을 함께 제공하여 사용자가 빠르게 답변할 수 있도록 함
- 질문할 게 없다고 판단되면 "검토 결과 별도 확인사항 없어 바로 진행하겠습니다" 한 줄 안내 후 진행

---

## 변경 로그 자동화 규칙

와이어프레임을 **수정·추가·변경**할 때마다 해당 서비스의 `index.html` changelog에 **반드시 자동으로** 로그를 추가한다.

### 대상 서비스
| 서비스 | changelog 위치 |
|--------|---------------|
| MES | `mes/docs/wireframes/index.html` |
| MDM | `mdm/docs/wireframes/index.html` |
| SmartHACCP | `smarthaccp/docs/wireframes/index.html` (changelog 섹션 있을 때) |

### 로그 항목 형식

```html
<div class="log-item">
  <span class="log-date">YYYY-MM-DD</span>
  <span class="log-screen">{화면명} <span class="log-ver">{v번호} {신규|변경}</span></span>
  <span class="log-desc">
    <span class="log-tag {new|add|update}">{신규|추가|변경}</span>
    변경 내용 요약.
  </span>
</div>
```

- **삽입 위치**: `<div class="changelog-body" id="changelogBody">` 바로 다음 (최상단)
- **날짜**: 작업 당일 날짜 (`YYYY-MM-DD`)
- **log-tag 선택**: `new`(신규 화면) / `add`(기존 화면에 기능 추가) / `update`(기존 내용 변경)

### 이전 로그 회색 처리 (superseded)

새 로그를 추가할 때, **동일 화면명**의 이전 로그 항목에 `superseded` 클래스를 추가한다.

1. 새 로그의 `log-screen` 화면명(`<span class="log-ver">` 앞 텍스트)을 확인
2. changelog 내 동일 화면명의 모든 이전 `<div class="log-item">` 검색
3. `<div class="log-item">` → `<div class="log-item superseded">`로 변경

```css
/* 각 index.html에 정의됨 */
.log-item.superseded { opacity: 0.35; }
```

**화면명 매칭 기준**: `log-screen` 텍스트 중 버전 태그 앞 부분이 정확히 일치하는 항목. 슬래시(`/`)로 구분된 복합 화면명(예: `POP(생산) / workflow`)은 개별 매칭 적용.

---

## `/wireframe dist` 명령어

배포용(`dist/`) 폴더 변환은 **슬래시 커맨드 `/wireframe dist`로만** 실행한다. 자연어 요청("배포용 업데이트 해줘" 등)은 더 이상 트리거가 아니며, 사용자에게 `/wireframe dist`를 안내한다.

> **⚠ 자동 실행 금지**
>
> - 와이어프레임 수정·신규 생성 작업 후에 **자동으로 `dist/` 폴더를 업데이트하지 않는다.**
> - 사용자가 `/wireframe dist`를 명시적으로 입력했을 때만 절차가 실행된다.
> - 일반적인 파일 수정 작업이 끝나면 소스(`mes/`·`mdm/`) 변경만 반영하고, `dist/` 폴더는 **건드리지 않는다.**
> - 단일 파일을 수정한 경우에도 사용자 요청 없이 `dist/`에 개별 복사·재변환을 시도하지 않는다.

### 처리 순서 (요약)

1. **원본 복사** — `mes/docs/wireframes/*.html` → `dist/mes/docs/wireframes/`, `mdm/docs/wireframes/*.html` → `dist/mdm/docs/wireframes/` (덮어쓰기). SmartHACCP는 원본·대상 폴더가 모두 존재할 때만 동일하게 복사.
2. **변환 스크립트 실행** — 프로젝트 루트(`wireframe-starter/`)에서 `python transform_dist.py` 우선, 실패 시 `node transform_dist.js`. `dist/` 내 파일을 **인플레이스** 변환.

상세 절차·명령 예시는 `.claude/commands/wireframe.md`의 **Step 0** 섹션을 참고한다.

### 변환 스크립트(`transform_dist.py` / `transform_dist.js`)가 처리하는 내용

| 대상 파일 | 처리 내용 |
|-----------|-----------|
| 개별 화면 (`index.html` 제외) | `dev-note` div 블록 전체 제거 |
| 인덱스 (`index.html`) | `stats` · `version-filter` · `changelog` div 블록 제거, `data-version="archive"` 카드 제거, 상태 태그 배지(`<span class="tag ...">`) 제거, `filterVersion` · `toggleChangelog` JS 함수 제거, `onclick="filterVersion(...)"` · `data-version` 속성 제거 |

### 실행 후 확인

스크립트 실행이 완료되면 처리된 파일 목록이 콘솔에 출력된다. 변환 후 `dist/` 폴더의 `index.html`을 브라우저에서 열어 changelog·stats·아카이브 카드가 없는지 간략히 확인한다.
