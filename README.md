# AIXERA 와이어프레임 스타터

기획자가 Claude Code만으로 와이어프레임을 독립적으로 작성할 수 있는 스타터 레포입니다.

## 사전 준비

1. **Claude Code 설치**: [Claude Code 설치 가이드](https://docs.anthropic.com/en/docs/claude-code) 참조
2. **이 레포를 fork**: GitHub에서 fork 후 로컬에 clone

```bash
git clone https://github.com/{your-org}/wireframe-starter.git
cd wireframe-starter
```

## 초기 설정

`CLAUDE.md` 파일의 **업체 정보** 테이블을 해당 업체에 맞게 수정합니다:

```markdown
| 항목 | 값 |
|------|-----|
| **업체명** | 광천김 |
| **업종** | 식품 제조업 |
| **사용 서비스** | MES, MDM, SmartHACCP |
| **특이사항** | OEM 생산 있음, CCP 3공정 |
```

## 사용법

Claude Code를 실행하고 `/wireframe` 커맨드를 사용합니다:

### 신규 와이어프레임 생성

```
/wireframe mes
```

MES 서비스의 새 와이어프레임 세트를 생성합니다.

### 기존 와이어프레임 수정

```
/wireframe update mes order-manage
```

기존 `mes/docs/wireframes/order-manage.html` 파일을 수정합니다.

### 소스 파일 기반 생성

```
/wireframe ~/Desktop/기능스펙.pdf
```

PDF/문서 파일을 분석하여 와이어프레임을 생성합니다.

## 완료 후 개발팀 전달

와이어프레임 작성이 완료되면 해당 서비스의 wireframes 폴더를 백엔드 레포에 복사합니다:

```bash
# 예: MES 와이어프레임을 백엔드 레포에 복사
cp -r mes/docs/wireframes/ /path/to/aixera-platform-backend/mes/docs/wireframes/
```

또는 PR을 생성하여 백엔드 레포에 반영합니다.

## 디렉토리 구조

```
├── CLAUDE.md                    # 프로젝트 지침 (업체 정보 수정)
├── README.md                    # 이 파일
├── .claude/commands/
│   └── wireframe.md             # /wireframe 커맨드
├── docs/
│   └── WIREFRAME_GUIDE.md       # CSS/패턴 가이드
├── mes/docs/wireframes/         # MES 와이어프레임 (19개)
├── mdm/docs/wireframes/         # MDM 와이어프레임 (17개)
└── smarthaccp/docs/wireframes/  # SmartHACCP 와이어프레임 (54개)
```

## 참고

- 와이어프레임 CSS/패턴 가이드: `docs/WIREFRAME_GUIDE.md`
- 기존 와이어프레임 HTML을 참고하여 일관된 스타일 유지
- 모든 HTML은 외부 의존성 없이 브라우저에서 바로 열립니다
