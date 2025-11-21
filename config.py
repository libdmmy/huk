from pathlib import Path

ANDROID_JAR = '/home/dmy/coding/!toolchains/android/android-13/android.jar'

BUILD_FOLDER = 'build/'
RES_FOLDER = 'res/'
JAVA_FOLDER = 'java/'

OUTPUT_APK = 'huk.apk'

'''
generate via command:

keytool -genkey -v \
  -keystore debug.keystore \
  -alias android \
  -storepass android \
  -keypass android \
  -keyalg RSA \
  -keysize 2048 \
  -validity 10000 \
  -dname "CN=Android Debug,O=Android,C=US"
'''
KEYSTORE = {
  'path': 'debug.keystore',
  'pwd': 'android',
  'alias': 'android',
  'alias_pwd': 'android',
}

JAVAC = '/usr/lib/jvm/java-8-openjdk/bin/javac'
JAVAC_FLAGS = '-source 1.8 -target 1.8'
D8 = '/home/dmy/.local/bin/d8'

AAPT = '/home/dmy/.local/bin/aapt'
AAPT_FLAGS = ''
AAPT_R_FLAGS = ''
AAPT_P_FLAGS = ''

APKSIGNER_FLAGS = '--min-sdk-version 30'
ZIPALIGN_FLAGS = ''

DEV_NULL_SHELL = '> /dev/null'

if Path('custom_conf.py').exists():
  from custom_conf import * # type: ignore

if '-source' not in JAVAC_FLAGS:
  JAVAC_FLAGS += '-source 1.8 '
  
if '-target' not in JAVAC_FLAGS:
  JAVAC_FLAGS += '-target 1.8 '

JAVAC_FLAGS = JAVAC_FLAGS.strip()