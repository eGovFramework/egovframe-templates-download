# egovframe-templates-download

VS Code의 eGovFrame VSCode Initializr 확장을 위한 eGovFrame 프로젝트 템플릿 아카이브입니다. 이전 버전의 프레임워크를 계속 지원할 수 있도록, 템플릿 파일을 버전별로 보관합니다.

## 태그

이 저장소의 Git 태그는 표준프레임워크 실행환경(egovframe-runtime) 라이브러리의 버전입니다. 각 태그는 해당 실행환경 버전에 맞춘 프로젝트 템플릿 중 최신 템플릿 버전을 가리킵니다.

현재 제공 중인 버전:

- `v4.3.2`

## JDK 25에서 4.3.2 예제 빌드

배포 ZIP은 변경하지 않습니다. 아래 명령은 새로 생성한 프로젝트에서 실행합니다. `TOOLS`는 이 저장소의 `scripts` 절대 경로이고 `JAVA_HOME`은 JDK 25입니다.

### Maven

`prepare-maven.py`는 Lombok을 선언한 POM의 의존성과 애너테이션 처리 경로를 1.18.42로 맞춥니다. Python 3.9 이상이 필요하며 지정한 파일을 다시 쓰므로 기존 작업 파일이 아닌 새 사본에 적용하세요.

```sh
python3 "$TOOLS/prepare-maven.py" pom.xml
mvn -B -ntp verify -DskipTests=false
```

MSA 공통컴포넌트는 루트에서 `python3 "$TOOLS/prepare-maven.py" */pom.xml`로 하위 모듈에 적용합니다.

### MSA 포털 백엔드

Spring Boot 2.7의 `bootJar`는 Gradle 9에서 제거된 API를 사용합니다. Gradle 8.14.3 데몬에는 별도 JDK 21(`JAVA_HOME_21`)을 지정하고, 컴파일과 테스트에는 JDK 25 도구 체인을 사용합니다. 각 서비스에서 실행하세요.

```sh
bash gradlew -Dorg.gradle.java.home="$JAVA_HOME_21" \
  -Porg.gradle.java.installations.paths="$JAVA_HOME" \
  -I "$TOOLS/jdk25.gradle" build
java -Djarmode=layertools -jar build/libs/*.jar list
```

JDK 17·21에서는 위 보정 없이 기존 Maven과 Gradle 래퍼를 사용합니다. 배포본에 테스트 소스가 없는 프로젝트는 빌드 성공이 기능 테스트 통과를 뜻하지 않습니다.
