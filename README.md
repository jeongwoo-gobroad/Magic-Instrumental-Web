# Magic-Instrumental Web

[소개와 PC 앱 다운로드](https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/) · [웹 재생기 열기](https://jeongwoo-gobroad.github.io/Magic-Instrumental/) · [기기별 설치 안내](https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/#tablet-install)

Windows·Mac용 앱에서 음원과 악보를 준비하고, 저장한 `.magic` 파일을 컴퓨터·휴대폰·태블릿에서 재생할 수 있습니다. 웹 앱을 설치할 때는 **웹 재생기를 연 뒤** 브라우저의 설치 메뉴를 사용하세요. 기존 사용자는 설치한 아이콘을 계속 쓰면 됩니다.

5.0.0부터 혼자 연습할 때 **연습 → [맞춤형 악보 Follow-up](https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/#follow-up)**을 켜면 기타를 멈춘 곳에서 반주와 악보가 기다립니다. 이어폰 없이도 기기에서 재생한 반주를 마이크 입력에서 줄여 기타 음을 찾습니다. 반주 때문에 감지가 불안정하면 스피커 음량을 낮추거나 기타를 마이크에 가까이 두세요.

PC 앱 **3.6.1 이하**에서는 [새 업데이트 도구](https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/#update)를 반드시 한 번 사용하세요. **3.6.2 이상**에서는 앱의 **종료하고 업데이트**를 누르면 됩니다.

## 합주 시작하기

리더와 팀원 모두 웹 재생기를 **4.1.0 이상**으로 업데이트한 뒤 [Session 재생기](https://jeongwoo-gobroad.github.io/Magic-Instrumental/#ensemble)를 여세요. 리더가 새 방을 만들고 초대 코드나 QR을 팀원에게 보내면 됩니다. 이전 중계에서 발급한 초대 코드는 사용할 수 없습니다.

4.1.0부터 공개 합주는 [ChatGPT Sites 중계](https://magic-instrumental-session.xoild.chatgpt.site)를 사용합니다. 이 주소에서 중계 상태를 확인할 수 있습니다. 연결에 실패해도 이전 서버로 전환하지 않습니다.

## 게시 구조

이 저장소의 `main` 브랜치에서 `/docs` 폴더만 GitHub Pages로 공개합니다. `.nojekyll`은 정적 파일을 그대로 제공하도록 합니다. 별도 빌드 서비스나 서버 인증이 필요하지 않습니다.

| 기능 | 관리 위치 |
|---|---|
| 안내 페이지 원본과 화면 테스트 | [Magic-Instrumental의 landing](https://github.com/jeongwoo-gobroad/Magic-Instrumental/tree/main/landing) |
| 공개 HTML과 PC 앱 화면 | 이 저장소의 `docs/index.html`, `docs/web-hero.png`, `docs/web-hero-dark.png` |
| Windows·Mac 설치 및 업데이트 ZIP | [공식 릴리스](https://github.com/jeongwoo-gobroad/Magic-Instrumental/releases) |
| 설치형 재생기와 오프라인 업데이트 | [mobile-player](https://github.com/jeongwoo-gobroad/Magic-Instrumental/tree/mobile-player) |
| 합주 방, 시각 동기화, 임시 파일 공유 | [ChatGPT Sites · Session 중계 상태](https://magic-instrumental-session.xoild.chatgpt.site) |

기존 플레이어의 시작 주소와 서비스 워커 범위를 유지합니다. 이 페이지에는 서비스 워커나 별도 앱 매니페스트를 추가하지 않습니다. 안내 페이지와 웹 재생기는 브라우저에서 같은 출처를 사용하므로 저장소와 캐시를 일괄 삭제하지 마세요.

## 릴리스 반영

검토한 원본 저장소와 이 저장소를 나란히 두고 Python 3.10 이상으로 실행하세요. 새 버전의 공식 릴리스가 공개된 뒤 진행합니다.

```sh
python sync.py ../Magic-Instrumental
python sync.py ../Magic-Instrumental --check
git status --short -- docs
git diff -- docs
```

`sync.py`는 설치·업데이트 ZIP을 각각 다운로드해 릴리스의 `SHA256SUMS.txt`와 비교합니다. 원본 HTML의 버전과 링크, 화면 이미지가 모두 확인된 뒤에만 `docs`를 갱신합니다. `--check`와 `--live`는 파일을 쓰지 않습니다.

4.0.0부터 대표 이미지는 PC 앱 화면입니다. 원본 저장소의 `docs/images` 아래 두 PNG를 같은 버전의 릴리스 태그와 바이트 단위로 비교합니다. `<picture>` 안에서 다크 모드용 `<source>`가 기본 `<img>`보다 먼저 옵니다.

| 기기 설정 | 태그의 원본 | 공개 HTML의 경로 |
|---|---|---|
| 라이트 또는 기본값 | `desktop-light.png` | `src="./web-hero.png"` |
| 다크 | `desktop-dark.png` | `srcset="./web-hero-dark.png"` |

링크를 공유할 때의 `og:image`는 라이트 화면의 절대 주소 `https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/web-hero.png`를 유지합니다.

작은 화면과 큰 화면에서 기기 테마를 바꿔 두 PC 앱 화면이 보이는지 확인하세요. 설치와 업데이트 버튼, 기기별 안내도 점검합니다. **Session 재생기 열기**는 웹 재생기의 `#ensemble`로, **중계 상태 확인**은 위의 ChatGPT Sites로 연결되는지 확인하세요.

HTML과 두 PNG의 변경분을 검토해 이 저장소의 `main`에 게시하세요. Pages 배포가 끝나면 공개 루트와 `index.html`, 두 이미지가 모두 일치하는지 검사합니다. `--live`는 안내 페이지 파일을 대조하며 합주 중계의 동작은 별도로 확인해야 합니다.

```sh
python sync.py ../Magic-Instrumental --live
```

되돌릴 때는 해당 게시 커밋을 revert하고 복구할 버전의 원본 경로로 다시 검사하세요. 3.6.2 원본을 지정하면 당시 웹 재생기 이미지인 `docs/images/web-hero.png` 한 장과 HTML을 대조합니다. 다크 이미지나 `og:image`는 요구하지 않습니다.

원본 코드와 문서의 라이선스는 [GPL-3.0-only](LICENSE)입니다.
