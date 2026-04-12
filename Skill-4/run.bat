@echo off
echo Building and running the Maven project...

IF NOT EXIST "apache-maven-3.9.6" (
    echo Downloading a local copy of Maven since it is not installed globally...
    powershell -Command "Invoke-WebRequest -Uri 'https://archive.apache.org/dist/maven/maven-3/3.9.6/binaries/apache-maven-3.9.6-bin.zip' -OutFile 'maven.zip'; Expand-Archive -Path 'maven.zip' -DestinationPath '.'"
)

echo Starting the application...
.\apache-maven-3.9.6\bin\mvn.cmd clean compile exec:java
