# nebula-desktop-theme

Herdr 앱과 Discord(Vencord)를 같은 네뷸라 배경, 보라 포인트, Monoplex KR Nerd Font 서체로 맞추는 개인 테마입니다.
다른 PC에서는 아래 "AI 에이전트 적용 절차"를 에이전트에게 그대로 시키면 됩니다.

## 들어 있는 것

| 경로 | 내용 |
|---|---|
| `herdr/layouts/main-nebula.json` | Herdr 기본 테마 레이아웃. 기본 `main`(0.1.21)에서 생성기로 만든 것으로, 구조, 모드, Look 옵션은 `main`과 같고 보이는 면만 다름. 창 전체에 네뷸라 이미지를 `cover`로 깔고 `window_blur`로 창 뒤를 흐리게 비춤(glass). 탭 줄, 활성 탭, 패널 헤더, 터미널은 비치는 면, 사이드바와 Files·Changes 패널은 반투명 남색(`chrome` = `#16172bb3`) |
| `herdr/layouts/main-nebula-glass.json` | macOS 움직이는 바탕화면용 프리셋(`--glass`). 네뷸라 이미지 없이 반투명 남색(`#0b1024c0`) 너머로 바탕화면 영상을 비춤 |
| `herdr/layouts/*.svg` | 두 레이아웃의 미리보기(설정 › Look에 보이는 그림) |
| `herdr/backgrounds/nebula-1536x1024.png` | 배경 이미지 원본 |
| `herdr/backgrounds/nebula-1536x1024-glass.png` | `main-nebula`가 쓰는 배경. 원본을 불투명도 80%로 만든 것이라 창 뒤가 흐리게 비침 |
| `herdr/themes/dracula.json` | Herdr 색 테마(Herdr에 이미 있으면 건드리지 않음) |
| `herdr/settings.theme.json` | Herdr `settings.json`에 합칠 항목: 서체, 크기, dark, dracula |
| `discord/theme.src.css` | Discord 테마 원본. 배경 자리는 `__NEBULA_BG_DATA_URI__` |
| `discord/nebula-bg.jpg` | Discord용 배경(원본 PNG를 JPEG로 줄인 것) |
| `discord/nowaywork.theme.css` | 실제로 넣는 완성본(배경이 data URI로 들어 있음). 파일 이름은 처음 만들 때 이름을 그대로 씀 |
| `discord/nebula-glass.quick.css` | macOS용 Vencord QuickCSS. 글꼴과 포인트 색은 유지하고 정적 이미지를 반투명 남색으로 바꿈 |
| `scripts/apply.py` | 적용 스크립트(파이썬 표준 라이브러리만 사용) |
| `scripts/build_herdr_layouts.py` | 설치된 Herdr의 기본 `main.json`에서 두 레이아웃을 다시 만들고, `--check`로 낡았는지 검사 |
| `scripts/build_discord_theme.py` | `theme.src.css` + `nebula-bg.jpg` → `nowaywork.theme.css` |

Discord 테마 요약: 배경은 네뷸라 이미지 위에 검정 30%, 포인트는 보라 `#A97BFF`(호버 `#BC97FF`, 누름 `#9161F0`, 버튼 글자 흰색), 상태색(온라인, 성공)은 초록 `#57D98B`, 경고 `#FFD75D`, 오류 `#FF5D5D`, 서체는 전부 Monoplex KR Nerd Font, 글자에 옅은 그림자.

## 사전 조건

- Herdr 앱 0.1.21 이상(레이아웃의 `cloned_from.version`). `apply.py`가 버전을 확인하고, 낮으면 아무것도 쓰지 않고 멈춥니다.
- Python 3.9 이상. Windows에서 `python`이 Microsoft Store 바로가기뿐이면(`python --version`이 버전을 출력하지 않음) Python을 설치합니다.
- 서체 **Monoplex KR Nerd Font**: https://github.com/y-kim/monoplex 릴리스 `monoplex-kr-nerd-font-1.3.0`(Latest인 CJK판이 아님)의 `MonoplexKRNerdFont_v1.3.0.zip` 안에 있는 `MonoplexKRNerdFont-*.ttf`를 설치합니다.
  - 패밀리 이름은 `Monoplex KR Nerd Font`입니다. 예전 버전(0.0.x, 패밀리 `Monoplex KR Nerd`)이 깔려 있으면 지우고, 그 이름을 쓰는 다른 앱 설정도 새 이름으로 바꿉니다. macOS에서는 `~/.config` 말고도 `~/Library/Application Support/{Code,Cursor}/User/settings.json` 같은 곳에 예전 이름이 남기 쉽습니다.
  - macOS: `~/Library/Fonts/`에 복사
  - Linux: `~/.local/share/fonts/`에 복사 후 `fc-cache -f`
  - Windows: 각 ttf를 "모든 사용자용으로 설치" 또는 `%LOCALAPPDATA%\Microsoft\Windows\Fonts`에 설치
  - 확인: macOS `system_profiler SPFontsDataType | grep "Family: Monoplex KR Nerd Font" | sort -u`, Linux `fc-list : family | grep "Monoplex KR Nerd Font" | sort -u`
- Herdr 앱: 한 번 실행해서 `~/.config/herdr-app`(또는 `HERDR_APP_HOME`)이 있어야 합니다.
- Discord + Vencord: Vencord가 설치되어 있고 Discord를 한 번 실행했어야 합니다. 설정 폴더는
  - macOS `~/Library/Application Support/Vencord`
  - Linux `~/.config/Vencord`(`XDG_CONFIG_HOME` 반영)
  - Windows `%APPDATA%\Vencord`
  - Vesktop은 폴더 구조가 다르므로 이 스크립트 대상이 아닙니다.

## 반투명(glass)

기본 `main-nebula`가 이미 glass입니다. 네뷸라 이미지를 불투명도 80%로 깔고 `window_blur`를 켜서, 이미지 뒤로 창 뒤 화면이 흐리게 비칩니다. Herdr의 `window_blur`는 macOS, Windows, 일부 Wayland 컴포지터에서 동작합니다(Windows 0.1.20에서 확인). 블러를 지원하지 않는 환경에서는 이미지가 덜 진하게 보일 수 있습니다. 비침 정도를 바꾸려면 원본에서 불투명도를 달리해 `nebula-1536x1024-glass.png`를 다시 만듭니다.

## macOS 움직이는 바탕화면 프리셋

MacBook처럼 바탕화면에 네뷸라 영상을 깔고 쓰려면 아래 적용 절차의 명령에 `--glass`를 붙입니다(macOS 전용). 이 프리셋은 네뷸라 이미지를 빼고 바탕화면만 비춥니다.

```sh
python3 scripts/apply.py --glass --dry-run
python3 scripts/apply.py --glass --only herdr
# Discord를 Cmd+Q로 완전히 종료한 뒤 실행하고 다시 엽니다.
python3 scripts/apply.py --glass --only discord
```

- Herdr는 `main-nebula-glass`로 전환합니다. 원래 `main-nebula` 레이아웃도 함께 설치됩니다.
- Discord는 기존 NOWAYWORK 테마를 유지하고, QuickCSS에 이 저장소가 관리하는 블록만 추가합니다. 개인 QuickCSS는 보존합니다.
- 움직이는 바탕화면은 별도입니다. 이 스크립트는 Wallnetic을 설치하거나 영상을 다운로드하지 않습니다. 원한다면 Wallnetic에서 Looksets의 **Cosmic Purple Nebula** MP4를 설정합니다. Discord에서 영상 움직임이 창을 통해 보이는지는 확인하지 않았습니다.
- 네뷸라 이미지 테마로 돌아가려면 `--glass` 없이 다시 실행합니다. Herdr는 `main-nebula`로 돌아가고, Discord는 관리 블록만 제거합니다.

## AI 에이전트 적용 절차

에이전트는 이 순서를 지키고, 각 단계의 확인 결과를 사람에게 보고합니다.

1. 이 저장소를 클론하고 루트로 이동합니다.
2. 서체가 설치되어 있는지 확인하고, 없으면 위 "사전 조건"대로 설치합니다.
3. 바꿀 내용을 먼저 확인합니다: `python3 scripts/apply.py --dry-run`
   - Herdr나 Vencord 폴더를 못 찾으면 여기서 멈추고 사람에게 알립니다.
4. Herdr 적용: `python3 scripts/apply.py --only herdr`
   - 레이아웃, 배경, 설정은 Herdr가 바로 다시 읽습니다(재시작 불필요).
   - `herdr-app`가 PATH에 있으면 스크립트가 `herdr-app do layout.switch '{"name":"main-nebula"}'`로 레이아웃을 바꾸고, `herdr-app status`로 그 레이아웃이 오류 없이 보이는지 확인합니다(아니면 실패 코드로 끝남). 없으면 앱에서 `ctrl-shift-l`로 `main-nebula`를 고르라고 사람에게 안내합니다.
   - 확인: `herdr-app shot herdr.png`로 창을 캡처해 배경 이미지가 보이는지 봅니다(화면 녹화 권한 불필요). 이 캡처는 반투명 부분을 알파로 저장할 뿐 창 뒤를 담지 않으므로, glass는 실제 화면(전체 화면 캡처)으로 확인합니다.
5. Discord 적용: **Discord를 완전히 종료한 뒤**(macOS는 Cmd+Q) `python3 scripts/apply.py --only discord`를 실행하고 Discord를 다시 켭니다.
   - Vencord는 설정을 메모리에 들고 있어서, Discord가 켜진 채로 설정 파일을 고치면 반영되지 않고 나중에 덮어써질 수 있습니다.
   - 사람이 Discord를 쓰고 있으면 종료 전에 반드시 허락을 받습니다.
   - 확인: Discord 설정 → Vencord → Themes에서 `NOWAYWORK`가 켜져 있는지, 채팅 화면에 네뷸라 배경과 보라 멘션이 보이는지 봅니다.
6. 바꾼 파일은 모두 같은 폴더에 `*.bak-<시각>`으로 백업되어 있습니다. 되돌릴 때는 그 파일을 원래 이름으로 복사합니다.

`apply.py`는 여러 번 실행해도 안전합니다. 같은 파일은 `same`으로 건너뛰고, `settings.json`은 덮어쓰지 않고 테마 항목만 합칩니다(줌, 소리, 기기별 값은 유지).

## 운영체제별 차이

- macOS: Vencord `transparent: true`, `macosVibrancyStyle: fullscreen-ui`(원래 맥북과 같은 값). 기본 정적 프리셋에서는 배경 이미지가 창을 덮으므로 블러는 사실상 보이지 않습니다. 시험해 본 재질 중 `sidebar`, `hud`는 탁한 회색, `under-page`, `window`는 불투명해서 쓰지 않습니다.
- Windows, Linux: `transparent: true`만 설정합니다. 배경 이미지가 창을 덮으므로 결과는 같습니다. Windows 블러(`windowsMaterial`)는 설정하지 않습니다.

## 수정하는 법

- Discord 색, 투명도: `discord/theme.src.css`를 고친 뒤 `python3 scripts/build_discord_theme.py`로 완성본을 다시 만들고 커밋합니다. 검정 농도는 `--nww-glass`(현재 `rgba(5, 5, 5, 0.3)`)입니다.
- 배경 이미지 교체: `herdr/backgrounds/`에 새 이미지를 넣고 `scripts/build_herdr_layouts.py`의 `VARIANTS["main-nebula"]["background"]`를 바꾼 뒤 `python3 scripts/build_herdr_layouts.py`로 다시 만듭니다. `apply.py`가 설치하는 배경 목록도 함께 바꿉니다. Discord용은 같은 이미지를 JPEG(가로 1536px 안팎, 100KB 이하 권장)로 줄여 `discord/nebula-bg.jpg`에 덮어쓴 뒤 빌드합니다. Vencord는 외부 URL 이미지를 막으므로 data URI로 넣는 이 방식을 유지합니다.
- Vencord 테마 페이지의 성능 경고대로 `:has()` 선택자는 쓰지 않습니다.

## 알려진 점

- 두 레이아웃은 손으로 고치지 않고 `scripts/build_herdr_layouts.py`로 만듭니다. 설치된 Herdr의 기본 `layouts/main.json`을 읽어 보이는 값만 바꿉니다.
  - Herdr를 업데이트한 뒤 `python3 scripts/build_herdr_layouts.py --check`가 `stale`을 내면, 인자 없이 다시 실행해 레이아웃을 새로 만들고 적용을 확인한 뒤 커밋합니다. 기본 구조가 바뀌어 바꿀 노드를 못 찾으면 생성기가 어느 값이 달라졌는지 말하고 멈춥니다.
  - 색 원칙: `main`의 토큰 의미를 유지합니다. `colors.background`와 `canvas`는 투명(테마 색조, 알파 0)이라 기본 모드가 칠하는 활성 탭, 탭 발, 패널 헤더가 시트와 한 면이 됩니다. `colors.chrome`은 반투명 남색이고 `sidebar`, `panel`만 이 색으로 칠합니다. 투명한 활성 탭은 틴트된 탭 줄을 뚫을 수 없으므로 탭 줄은 칠하지 않습니다.
  - 분할 패널은 서로 맞닿은 1px 테두리(`gap: 0`)로 구분합니다. Pane gaps(4/8/12)에서도 시트는 비치는 면이고, 카드는 테두리로 구분합니다.
  - `corners`는 모두 뺍니다. 블러를 켜면 Herdr가 어차피 둥근 모서리를 끄고, 불투명 바깥색이 이미지 위에 각진 조각으로 보이기 때문입니다.
  - 색 값을 바꾸려면 `build_herdr_layouts.py`의 `VARIANTS`를 고치고 다시 만듭니다. 미리보기 SVG는 손으로 관리합니다.
- Herdr 0.1.21의 넘친 탭 가장자리 페이드는 반투명 `chrome`에서 그려지지 않습니다. 기본 `sheet-tabs` 모드가 `chrome` 뒤에 `00`을 붙여 그라데이션 색을 만드는데, `#rrggbbaa`에 붙으면 잘못된 색이 되어 그라데이션이 빠집니다. 숨은 탭 개수 표시와 목록은 정상입니다. 모드를 복제하면 업데이트를 못 받으므로 고치지 않고 Herdr 쪽 수정을 기다립니다.
- Discord 화면 확인용으로 창만 따로 캡처하면(macOS Cmd+Shift+4 → 스페이스) 창 뒤가 빠져서 실제와 다르게 보일 수 있습니다. 영역이나 전체 화면 캡처로 확인합니다.
