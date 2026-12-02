#!/bin/sh
# Runs TicTacToeTest from the terminal, without IntelliJ, so an agent can run
# the tests too. Uses the JUnit 5.12.2 jars IntelliJ downloaded to ~/.m2.
set -e
cd "$(dirname "$0")"
R="$HOME/.m2/repository"
CP=""
for j in org/junit/jupiter/junit-jupiter-api/5.12.2 org/junit/jupiter/junit-jupiter-params/5.12.2 \
         org/junit/jupiter/junit-jupiter-engine/5.12.2 org/junit/platform/junit-platform-commons/1.12.2 \
         org/junit/platform/junit-platform-engine/1.12.2 org/junit/platform/junit-platform-launcher/1.12.2 \
         org/opentest4j/opentest4j/1.3.0 org/apiguardian/apiguardian-api/1.1.2; do
  for f in $(find "$R/$j" -name '*.jar' ! -name '*sources*' ! -name '*javadoc*'); do CP="$CP$f:"; done
done
OUT=$(mktemp -d)
cp TicTacToe.java TicTacToeTest.java "$OUT/"
cp steps/RunTests.java.txt "$OUT/RunTests.java"
javac -cp "$CP" -d "$OUT" "$OUT"/*.java
java -cp "$CP$OUT" RunTests 2>&1 | grep -v WARN
