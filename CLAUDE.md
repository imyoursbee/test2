# bakerydemo 현대화 — 2022 원본 → Wagtail 8.1 · Django 6 · Python 3.12

## 목표

- Wagtail 2.16.3 · Django 4.0.10 · Python 3.10.22(태그 `legacy-start`)를 **Wagtail 8.1 · Django 6.0 · Python 3.12**로 올린다.
- 유저가 쓰는 화면과 외부 연동 API(`/api/v2/`)는 그대로 둔다 — 기준은 `notes/request.md` · `notes/keep.md` · `TEST/checklist.md`. 관리 화면(`/admin/`)은 범위 밖이다.
- 지키는 것은 「옳은 동작」이 아니라 「원본 동작」이다. 원본 버그(`⚠원본 동작`)도 고치지 않는다.
- 풀 문제는 `notes/problems.md`, 그 근거는 `notes/gap.md`, 내가 내린 판단은 `notes/decisions.md`에 있다.

## 실행 명령

Windows PowerShell, 이 폴더(저장소 맨 위)에서 친다. 가상환경은 활성화하지 않고 경로로 부른다. 명령은 한 줄에 하나씩, 앞에 `cd … &&`를 붙이지 않는다.

| 하는 일 | 원본 (`.venv` — Python 3.10) | 새 판 (`.venv312` — 4부에서 만든다) |
|---|---|---|
| 서버 | `.\.venv\Scripts\python.exe manage.py runserver 8040` | `.\.venv312\Scripts\python.exe manage.py runserver 8040` |
| 기능 중심 테스트 | `.\.venv\Scripts\python.exe manage.py test TEST` | `.\.venv312\Scripts\python.exe manage.py test TEST` |
| 경고까지 보며 테스트 | `.\.venv\Scripts\python.exe -Wa manage.py test TEST` | `.\.venv312\Scripts\python.exe -Wa manage.py test TEST` |
| Django 점검 | `.\.venv\Scripts\python.exe manage.py check` | `.\.venv312\Scripts\python.exe manage.py check` |
| 빠진 마이그레이션 | — | `.\.venv312\Scripts\python.exe manage.py makemigrations --check --dry-run` |
| 설치된 판 | `py -3.12 ..\setup\kituv.py pip list -p .venv` | `.\.venv312\Scripts\python.exe -m pip show wagtail django` |

- 서버는 127.0.0.1에만 띄운다. 가상환경에 설치하기 전에는 서버를 끈다(Windows는 쓰는 파일을 잠근다).
- 새 가상환경: `& (Get-ChildItem ..\.tools\python\cpython-3.12.16-*\python.exe).FullName -m venv .venv312`
- 원본을 실측할 때는 실제 DB 대신 **DB 복사본**을 쓴다(검색 · 문의가 DB에 기록을 남긴다). 복사본과 확인용 스크립트는 저장소 밖(세션 scratchpad)에 둔다.

## 폴더 규칙

| 폴더 · 파일 | 역할 | Claude가 해도 되는 일 |
|---|---|---|
| `notes/` | 기록 — 요청 · 지킬 기능 · 차이 분석 · 문제 · 판단 · 보고 | 묻지 않고 쓴다. 단 `decisions.md`의 판단은 내가 정한 것만 적는다 |
| `TEST/` | 기능 중심 테스트 · 기대값(`TEST/expected/`) · 체크리스트 · 테스트 규칙(`TEST/AGENTS.md`) | `feature-tests` 스킬로만 쓴다. 기준점 태그 뒤에는 **고치지 않는다** |
| `harness/` | 검증 기준(`CONTRACT.md`) | 쓸 때마다 묻는다 |
| `requirements/` · `requirements.txt` · `runtime.txt` | 의존성 | 고칠 때마다 묻는다 |
| `.claude/` · `CLAUDE.md` | 스킬 · 권한 · 이 규칙 | 고칠 때마다 묻는다 |
| `bakerydemo/` | 앱 코드 · 템플릿 · 정적 파일 · 마이그레이션 | 4부 올리기(`fix-issue` 스킬)에서만 고친다. 그 전에는 읽기만 한다 |
| `.venv/` · `bakerydemodb` · `bakerydemo/media/` | 원본 가상환경 · 실제 DB · 업로드 그림 | 건드리지 않는다. 실제 DB 올리기는 내가 따로 맡길 때만 한다 |
| `..\setup\` · `..\.tools\` | 키트 셋업 | 고치지 않는다 |
| `modernize-챌린지.html` | 교안(git 제외) | 읽기만 한다. git에 올리지 않는다 |

## 공통 규칙

1. 목표 판으로 **한 번에** 올린다. 실패가 많아 원인을 가릴 수 없으면 멈추고, LTS 판으로 나눠 올리는 계획을 제안한다(`notes/gap.md` §1).
2. 테스트가 실패하면 테스트와 기대값은 그대로 두고 멈춘다. 무엇이 깨졌는지부터 알린다. 테스트 규칙 전체는 `TEST/AGENTS.md`를 따른다.
3. 새 판이 원본 동작을 바꾸면(원본 버그가 저절로 고쳐지는 것 포함) 고치지 말고 묻는다. 정한 것은 내가 `notes/decisions.md`에 적는다.
4. 원인에 직접 관련된 코드만, 어떤 입력에도 맞는 일반적인 코드로 고친다. 테스트 데이터 값에 맞춘 분기 · 상수는 넣지 않는다.
5. 패키지 설치 · 가상환경 만들기 · 실제 DB 마이그레이션은 할 때마다 묻는다.
6. `git commit` · `git tag` · `git push` · `git reset --hard` · `git clean`은 하지 않는다. 커밋과 태그는 내가 한다.
7. 직접 실행해 확인하지 못한 것은 「추측」이라고 쓴다.
8. 답과 보고는 한국어로 쓴다.

## 보고 형식

1. 결론 한 줄
2. 근거 표 하나: 구분 | 항목 | 결과 | 근거(파일:줄 또는 명령 출력 그대로)
3. 읽을 곳: 이번에 바꾸거나 만든 파일
4. 내가 판단할 것: 1~3줄. 확인하지 못한 것은 「추측」으로 표시

## 스킬

| 스킬 | 언제 |
|---|---|
| `/feature-tests` | 4부 기능 고정 — 원본 실측값으로 `TEST/`에 테스트를 만든다 |
| `/fix-issue safe` · `/fix-issue fast` | 4부 올리기 — 안정성(단계마다 승인) · 효율성(병렬 에이전트 한 번) |
| `/analyze-cause` | 올리다 막혔을 때 — 고치지 않고 원인 · 고칠 방법 두 가지 · 영향 범위를 `notes/analysis-*.md`에 |
| `/review-diff` | 올린 뒤 — 이 대화를 모르는 새 에이전트가 범위 · 기능 · 완료 조건을 리뷰 |
| `/upgrade-wagtail` | 공개 스킬(고정본, 고치지 않음) — 릴리스 노트의 고려 사항을 찾는 데만 쓴다. 그 안의 「단계마다 커밋」 · 「테스트를 고치라」는 따르지 않는다(이 파일의 공통 규칙이 우선) |
