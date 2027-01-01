# Offline Android build environment for benchmark runs. Build it with ./build.sh, which stages the context.
# linux/amd64 only: Google's Linux build tools and Robolectric's native graphics have no Linux arm64 build.
FROM --platform=linux/amd64 node:24-bookworm-slim@sha256:1e2a191da7ef812346099744c3eabe9206ad21fdde53e9c2f5d2eaa76aeb60e0 AS node

FROM --platform=linux/amd64 eclipse-temurin:17-jdk-noble@sha256:71b30e42e26c0ab1dbeff385b60b21fbfd20a512ac2605bd7ff04bf1310cc7e7 AS base
RUN apt-get update \
 && apt-get install -y --no-install-recommends git python3 unzip curl ca-certificates fontconfig \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --create-home --uid 10001 eval

ENV ANDROID_HOME=/opt/android-sdk
# The licence file is the operator's own earlier acceptance, copied from their SDK by build.sh.
COPY licenses/ /opt/android-sdk/licenses/
RUN curl -fsSL -o /tmp/tools.zip https://dl.google.com/android/repository/commandlinetools-linux-12266719_latest.zip \
 && echo "47e61d3bb57b5e907a74f225a767a767a8b4d7a5  /tmp/tools.zip" | sha1sum -c - \
 && unzip -q /tmp/tools.zip -d /tmp/tools \
 && /tmp/tools/cmdline-tools/bin/sdkmanager --sdk_root="$ANDROID_HOME" \
      "platforms;android-34" "build-tools;34.0.0" "platform-tools" < /dev/null \
 && test -f "$ANDROID_HOME/platforms/android-34/android.jar" \
 && rm -rf /tmp/tools /tmp/tools.zip

RUN curl -fsSL -o /tmp/kotlin.zip https://github.com/JetBrains/kotlin/releases/download/v2.2.21/kotlin-compiler-2.2.21.zip \
 && echo "a623871f1cd9c938946948b70ef9170879f0758043885bbd30c32f024e511714  /tmp/kotlin.zip" | sha256sum -c - \
 && unzip -q /tmp/kotlin.zip -d /opt && rm /tmp/kotlin.zip

# Robolectric downloads this at test time, which an offline container cannot do.
RUN mkdir /opt/robolectric && cd /opt/robolectric \
 && curl -fsSLO https://repo.maven.apache.org/maven2/org/robolectric/android-all-instrumented/14-robolectric-10818077-i6/android-all-instrumented-14-robolectric-10818077-i6.jar \
 && echo "7d7c075c4194778786c3e00e7aaa4f44feb6a5be68c0b194f5043a762c3f0927  android-all-instrumented-14-robolectric-10818077-i6.jar" | sha256sum -c -

ENV PATH=/opt/kotlinc/bin:/opt/android-sdk/platform-tools:/opt/java/openjdk/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
    JAVA_TOOL_OPTIONS="-Drobolectric.offline=true -Drobolectric.dependency.dir=/opt/robolectric"

# Fill the Gradle cache from the pinned project. One plain unit test makes Gradle resolve the test runtime too.
FROM base AS warm
ENV GRADLE_USER_HOME=/opt/gradle-seed
COPY project/ /warm/
WORKDIR /warm/android
RUN ./gradlew --no-daemon --console=plain :app:assembleDebug \
      :app:testDebugUnitTest --tests com.example.notesapp.SearchQueryTest \
 && rm -rf /opt/gradle-seed/daemon /opt/gradle-seed/.tmp
# The project's own static checks download their tools on first use.
RUN ./gradlew --no-daemon --console=plain --continue :app:ktlintCheck :app:detekt :app:lintDebug \
 && rm -rf /opt/gradle-seed/daemon /opt/gradle-seed/.tmp
# ktlint and detekt are the same releases in the older versions, whose own code may have findings that fail them.
COPY older/ /older/
RUN set -e; for app in /older/*/android; do cd "$app"; \
      ./gradlew --no-daemon --console=plain :app:testDebugUnitTest --tests '*.TabSelectionViewModelTest'; \
      ./gradlew --no-daemon --console=plain :app:lintDebug; \
    done; rm -rf /opt/gradle-seed/daemon /opt/gradle-seed/.tmp
# Packaging the device tests needs more libraries. The grader builds them here and runs them on an emulator outside.
RUN set -e; for app in /warm/android /older/*/android; do cd "$app"; \
      ./gradlew --no-daemon --console=plain :app:assembleDebug :app:assembleDebugAndroidTest; \
    done; rm -rf /opt/gradle-seed/daemon /opt/gradle-seed/.tmp

FROM base
# Tools the full harness calls. Every profile gets the same image, so tool availability is not a variable.
RUN apt-get update \
 && apt-get install -y --no-install-recommends jq ripgrep shellcheck python3-pil \
 && rm -rf /var/lib/apt/lists/*
COPY --from=node /usr/local/bin/node /usr/local/bin/node
COPY --from=node /usr/local/lib/node_modules /usr/local/lib/node_modules
RUN ln -s ../lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \
 && ln -s ../lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx \
 && npm install -g jscpd@5.4.3 && jscpd --version
RUN curl -fsSL -o /usr/local/bin/claude https://downloads.claude.ai/claude-code-releases/2.1.333/linux-x64/claude \
 && echo "d8b4eb85b7df544a72d690779048ec5eff60c1475f00cdd4f73d0c473634967b  /usr/local/bin/claude" | sha256sum -c - \
 && chmod 755 /usr/local/bin/claude
# Only the dependency cache is kept; the warm-up copy of the project is not in the final image.
# Writable by any user: each container gets its own copy of this directory, so runs never share it.
COPY --from=warm --chmod=a+rwX /opt/gradle-seed /opt/gradle-seed
COPY exclude-tests.gradle /opt/gradle-seed/init.d/exclude-tests.gradle
# COPY --chmod does not reach the folder itself, and Gradle creates new folders in it.
RUN chmod a+rwx /opt/gradle-seed
COPY proxy.py enter.sh /opt/eval/
ENV GRADLE_USER_HOME=/opt/gradle-seed
ENTRYPOINT ["bash", "/opt/eval/enter.sh"]
USER eval
WORKDIR /home/eval
