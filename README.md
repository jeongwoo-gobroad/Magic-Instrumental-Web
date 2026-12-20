# Magic-Instrumental Web

[소개와 PC 앱 다운로드](https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/) · [웹 재생기 열기](https://jeongwoo-gobroad.github.io/Magic-Instrumental/) · [기기별 설치 안내](https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/#tablet-install)

Windows·Mac용 앱에서 음원과 악보를 준비하고, 저장한 `.magic` 파일을 컴퓨터·휴대폰·태블릿에서 재생할 수 있습니다. 웹 앱을 설치할 때는 **웹 재생기를 연 뒤** 브라우저의 설치 메뉴를 사용하세요. 기존 사용자는 설치한 아이콘을 계속 쓰면 됩니다.

## 게시 구조

이 저장소의 `main` 브랜치에서 `/docs` 폴더만 GitHub Pages로 공개합니다. `.nojekyll`은 정적 파일을 그대로 제공하도록 합니다. 별도 빌드 서비스나 서버 인증이 필요하지 않습니다.

| 기능 | 관리 위치 |
|---|---|
| 안내 페이지 원본과 화면 테스트 | [Magic-Instrumental의 landing](https://github.com/jeongwoo-gobroad/Magic-Instrumental/tree/main/landing) |
| 공개 HTML과 화면 이미지 | 이 저장소의 `docs/index.html`, `docs/web-hero.png` |
| Windows·Mac 설치 및 업데이트 ZIP | [공식 릴리스](https://github.com/jeongwoo-gobroad/Magic-Instrumental/releases) |
| 설치형 재생기와 오프라인 업데이트 | [mobile-player](https://github.com/jeongwoo-gobroad/Magic-Instrumental/tree/mobile-player) |
| 합주 방, 시각 동기화, 임시 파일 공유 | [Session 중계 서버](https://github.com/jeongwoo-gobroad/Magic-Instrumental/blob/main/docs/SESSION_SERVER.md) |

기존 플레이어의 시작 주소와 서비스 워커 범위를 유지합니다. 이 페이지에는 서비스 워커나 별도 앱 매니페스트를 추가하지 않습니다. 두 사이트는 브라우저에서 같은 출처를 사용하므로 저장소와 캐시를 일괄 삭제하지 마세요. 합주용 호스트의 DNS는 중계 서버를 계속 가리켜야 합니다.

## 릴리스 반영

검토한 원본 저장소와 이 저장소를 나란히 두고 Python 3.10 이상으로 실행하세요. 새 버전의 공식 릴리스가 공개된 뒤 진행합니다.

```sh
python sync.py ../Magic-Instrumental
python sync.py ../Magic-Instrumental --check
git diff -- docs
```

`sync.py`는 설치·업데이트 ZIP을 각각 다운로드해 릴리스의 `SHA256SUMS.txt`와 비교하고, 원본 화면 이미지를 릴리스 태그와 대조합니다. 버전과 필수 링크를 확인한 다음 이미지 주소만 상대 경로로 바꿔 두 공개 파일을 갱신합니다. `--check`는 파일을 쓰지 않습니다.

작은 화면과 큰 화면에서 버튼·이미지·설치 안내·합주 링크를 검토하고, 두 파일의 변경분만 커밋해 이 저장소의 `main`에 푸시하세요. Pages 배포가 끝나면 공개 루트와 `index.html`, 이미지가 모두 일치하는지 검사합니다.

```sh
python sync.py ../Magic-Instrumental --live
```

되돌릴 때는 해당 게시 커밋을 revert하고 이전 원본으로 재검증하세요. 서버 운영 절차는 [배포 문서](https://github.com/jeongwoo-gobroad/Magic-Instrumental/blob/main/docs/DEPLOYMENT_BRANCHES.md)에 있습니다.

원본 코드와 문서의 라이선스는 [GPL-3.0-only](LICENSE)입니다.
