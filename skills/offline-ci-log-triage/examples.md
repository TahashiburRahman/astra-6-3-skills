# Examples

## A TypeScript build failure

Check a saved local build log. Identify the compiler diagnostic by line, without copying any raw text from the log.

## A wrapper-only exit

If a saved log contains only a process exit code, return unknown and the wrapper count. Do not invent the missing cause.

## A Go or Java build with a wrapper failure

Locate a recognized Go compiler error or javac diagnostic ahead of the build's exit summary. When the log includes only a Go package failure or a Maven/Gradle wrapper, report unknown instead.
