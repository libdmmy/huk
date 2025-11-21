from pathlib import Path

ANDROID_JAR = '/home/dmy/coding/!toolchains/android/android-13/android.jar'
JDK8_JAVAC = '/usr/lib/jvm/java-8-openjdk/bin/javac'
AAPT = '/home/dmy/.local/bin/aapt'
D8 = '/home/dmy/.local/bin/d8'

BUILD_FOLDER = 'build/'

OUTPUT_APK = 'huk.apk'
KEYSTORE = {
  'path': 'debug.keystore',
  'pwd': 'android',
  'alias': 'android',
  'alias_pwd': 'android',
}

DEV_NULL_SHELL = '> /dev/null'

if Path('custom_conf.py').exists():
  from custom_conf import * # type: ignore
