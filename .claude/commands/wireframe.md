---
description: 와이어프레임 생성/수정/배포용 변환 워크플로우
argument-hint: <service | 소스파일 경로 | update {service} {screen} | dist>
allowed-tools: Read, Write, Glob, Grep, Bash, Task
---

# 와이어프레임 생성/수정 워크플로우

`$ARGUMENTS`를 분석하여 와이어프레임을 생성·수정하거나 배포용으로 변환합니다.

## Step 0: dist 서브커맨드 분기 (최우선 판정)

**`$ARGUMENTS`의 첫 토큰이 `dist`이면**, 아래 절차만 실행하고 Step 1 이후는 **모두 건너뜁니다**.

이 분기는 배포용(`dist/`) 폴더 변환을 슬래시 커맨드로 노출한 것입니다. 사용자가 `/wireframe dist`를 입력했으면 명시적 요청으로 간주하고 진행합니다.

### 0-1. 원본 복사

소스 와이어프레임 HTML을 `dist/` 하위로 **덮어쓰기** 복사합니다.

| 복사 원본 | 복사 대상 |
|-----------|-----------|
| `mes/docs/wireframes/*.html` | `dist/mes/docs/wireframes/` |
| `mdm/docs/wireframes/*.html` | `dist/mdm/docs/wireframes/` |
| `smarthaccp/docs/wireframes/*.html` | `dist/smarthaccp/docs/wireframes/` (원본·대상 폴더 모두 존재할 때만) |

Windows(PowerShell) 환경 예시:
```powershell
Copy-Item mes/docs/wireframes/*.html dist/mes/docs/wireframes/ -Force
Copy-Item mdm/docs/wireframes/*.html dist/mdm/docs/wireframes/ -Force
```

bash 환경 예시:
```bash
cp mes/docs/wireframes/*.html dist/mes/docs/wireframes/
cp mdm/docs/wireframes/*.html dist/mdm/docs/wireframes/
```

### 0-2. 변환 스크립트 실행

프로젝트 루트(`wireframe-starter/`)에서 실행합니다.

- 우선: `python transform_dist.py`
- 대안 (Python 사용 불가 시): `node transform_dist.js`

스크립트는 `dist/` 폴더 내 파일을 **인플레이스** 변환(덮어쓰기)합니다.

### 0-3. 처리 내용 (참고)

| 대상 파일 | 처리 내용 |
|-----------|-----------|
| 개별 화면 (`index.html` 제외) | `dev-note` div 블록 전체 제거 |
| 인덱스 (`index.html`) | `stats` · `version-filter` · `changelog` div 블록 제거, `data-version="archive"` 카드 제거, 상태 태그 배지(`<span class="tag ...">`) 제거, `filterVersion` · `toggleChangelog` JS 함수 제거, `onclick="filterVersion(...)"` · `data-version` 속성 제거 |

### 0-4. 결과 보고

스크립트 콘솔 출력(처리된 파일 목록)을 사용자에게 그대로 전달하고, `dist/{서비스}/docs/wireframes/index.html`을 브라우저에서 확인하라고 안내합니다.

---

> **이하 Step 1~6은 `dist`가 아닌 경우(생성/수정 시나리오)에만 수행합니다.**

## Step 1: 가이드 읽기

먼저 와이어프레임 표준 가이드를 읽습니다:

```
Read docs/WIREFRAME_GUIDE.md
```

이 가이드는 CSS 컴포넌트 라이브러리, HTML 템플릿, 컴포넌트 패턴, dev-note 규칙 등 모든 표준을 포함합니다.

## Step 2: 대상 식별 및 시나리오 판단

`$ARGUMENTS`를 분석하여 아래 3가지 시나리오 중 하나를 판별합니다:

### 시나리오 A: 신규 생성
- 인수 형태: `{service}` (예: `smarthaccp`, `mes`)
- 동작: 해당 서비스의 와이어프레임 디렉토리 전체 생성

### 시나리오 B: 소스 파일 기반 생성
- 인수 형태: 파일 경로 (예: `~/Desktop/spec.pdf`, `./requirements.md`)
- 동작: 소스 파일을 분석하여 와이어프레임 생성

### 시나리오 C: 기존 수정
- 인수 형태: `update {service} {screen-name}` (예: `update mes order-manage`)
- 동작: 기존 와이어프레임 파일을 수정

## Step 3: 병렬 탐색 (3개 에이전트)

### 에이전트 1: 소스 자료 분석
- 시나리오 A: 루트 `CLAUDE.md`의 업체 정보 테이블 확인 → 업종, 서비스, 특이사항 파악. 기존 와이어프레임 HTML의 dev-note를 참조하여 도메인 컨텍스트 이해
- 시나리오 B: 소스 파일 내용 분석 (PDF는 Read 도구로 읽기)
- 시나리오 C: 수정 대상 파일 읽기 + 변경 요구사항 파악

### 에이전트 2: 기존 패턴 참조
- 같은 서비스 내 기존 와이어프레임 디렉토리 탐색: `Glob {service}/docs/*wireframe*/**/*.html`
- 가장 완성도 높은 참조 파일 식별 (모달, 요청서, 대시보드 등 포함된 파일 우선)
- 해당 화면과 유사한 레이아웃 유형 (리스트/Split/그룹핑/대시보드) 결정

### 에이전트 3: 디렉토리 상태 확인
- 대상 디렉토리 존재 여부: `Glob {service}/docs/wireframes/`
- 기존 파일 목록 및 index.html 존재 여부

## Step 4: 작업 계획 수립

탐색 결과를 종합하여 아래 형식으로 계획을 출력하고 **사용자 확인을 받습니다**:

```
## 와이어프레임 작업 계획

### 대상
- 서비스: {서비스명}
- 디렉토리: {service}/docs/wireframes/

### 생성/수정 파일
- [ ] index.html (인덱스 페이지)
- [ ] {screen-name}.html (화면 N개)
- ...

### 각 화면별 레이아웃 유형
| 화면 | 유형 | 참조 |
|------|------|------|
| {화면명} | 리스트+요약카드 | order-manage.html |
| ... | ... | ... |

### 참조 파일
- CSS: docs/WIREFRAME_GUIDE.md 섹션 4
- 레이아웃: {참조 파일 경로}

### 확인 사항
- {사용자에게 확인할 내용}
```

## Step 5: 와이어프레임 HTML 생성

사용자 확인 후 아래 순서로 HTML 파일을 생성합니다:

1. **개별 화면 생성** (가이드 기반)
   - `docs/WIREFRAME_GUIDE.md` 섹션 3-1 (개별 화면 템플릿) 기반
   - 섹션 4 (CSS 컴포넌트 라이브러리)에서 필요한 CSS 선택 복사
   - 섹션 5 (컴포넌트 패턴)에서 레이아웃 유형에 맞는 구조 적용
   - **dev-note 5개 필수 섹션** 반드시 포함
   - 목업 데이터는 해당 도메인/업종에 맞는 현실적인 데이터 사용

2. **인덱스 페이지 생성/업데이트**
   - `docs/WIREFRAME_GUIDE.md` 섹션 3-2 (인덱스 페이지 템플릿) 기반
   - 모든 개별 화면으로의 링크 포함
   - 화면 개수 통계 정확히 반영

## Step 6: 검증

생성된 파일에 대해 아래를 확인합니다:

### 구조 검증
- [ ] 모든 HTML 파일이 standalone으로 열림 (외부 의존성 없음)
- [ ] `<title>` 태그에 화면명과 회사명 포함
- [ ] `<meta charset="UTF-8">` 포함

### 링크 검증
- [ ] breadcrumb에서 index.html로의 링크 정확
- [ ] index.html에서 각 화면으로의 링크 정확
- [ ] 파일명이 kebab-case

### 스타일 일관성
- [ ] CSS가 `docs/WIREFRAME_GUIDE.md` 컴포넌트 라이브러리와 일치
- [ ] 색상 팔레트 준수 (임의 색상 사용 금지)
- [ ] 버튼/배지/테이블 등 공통 컴포넌트 스타일 동일

### 콘텐츠 검증
- [ ] wireframe-note 안내 존재
- [ ] dev-note 5개 필수 섹션 모두 포함
- [ ] 목업 데이터가 도메인에 맞는 현실적 값
- [ ] 모달 showModal/hideModal 동작

### API 표시 검증
- [ ] 모든 API 섹션은 `api-dummy-note`로 표시 (백엔드 미연동 상태)
- [ ] 확정된 API가 없으므로 `api-table`은 기존 HTML에 이미 있는 경우에만 유지

> **참고**: 이 스타터 레포에서는 백엔드 코드가 없으므로, 모든 신규 API는 더미로 표시합니다. 개발팀에 전달 후 백엔드 구현이 완료되면 `api-table`로 업데이트됩니다.

## 주의사항

- **CSS는 가이드에서 복사**: 임의로 새로운 스타일을 만들지 않고, `docs/WIREFRAME_GUIDE.md` 섹션 4의 컴포넌트를 사용
- **도메인별 커스터마이징**: 상태 배지, 타입 배지 등은 도메인에 맞게 클래스명을 추가하되, 기본 구조(padding, border-radius, font-size)는 동일하게 유지
- **기존 패턴 우선**: 같은 서비스에 기존 와이어프레임이 있다면 그 구조와 스타일을 최우선으로 따름
- **API 섹션**: 백엔드 코드가 없으므로 모든 신규 API는 api-dummy-note 사용
