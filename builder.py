#!/usr/bin/python

import subprocess
import os
import shutil
import sys
import time
from pathlib import Path

# ===== DEFAULT CONFIGURATION =====
ANDROID_JAR = '/home/d/.opt/android-11/android.jar'

# will be converted to $PWD/./build/
# so /storage/huk/build will also be $PWD/storage/huk/build
BUILD_FOLDER = 'build/'
RES_FOLDER = 'res/'
JAVA_FOLDER = 'java/'
LIBS_FOLDER = 'libs/'

# will be placed in {BUILD_FOLDER}
OUTPUT_APK = 'huk.apk'

KEYSTORE = {
  'path': 'debug.keystore', # in the current directory
  'pwd': 'android',
  'alias': 'android',
  'alias_pwd': 'android',
}

JAVAC = 'javac'
JAVAC_FLAGS = '-source 1.8 -target 1.8 -Xlint:deprecation'
D8 = 'd8'

AAPT = 'aapt'
AAPT_FLAGS = ''
AAPT_R_FLAGS = '' # on R.java stage
AAPT_P_FLAGS = '' # on package stage

APKSIGNER_FLAGS = '--min-sdk-version 30'
ZIPALIGN_FLAGS = ''

# TODO: add support for windows
DEV_NULL_SHELL = '> /dev/null'

# import custom config, to not expose keystore pswd for example
if Path('custom_conf.py').exists():
  from custom_conf import * # type: ignore

# by default, the code will be compiled in a good old 1.8 level
if '-source' not in JAVAC_FLAGS:
  JAVAC_FLAGS += ' -source 1.8 '
if '-target' not in JAVAC_FLAGS:
  JAVAC_FLAGS += ' -target 1.8 '

JAVAC_FLAGS = JAVAC_FLAGS.strip().replace('  ', ' ')
BUILD_FOLDER = './' + BUILD_FOLDER


# ===== CLI =====
VERBOSE_FLAG = '-v' in sys.argv
R_FLAG = '-R' in sys.argv
INSTALL_FLAG = '-i' in sys.argv
CLEAN_FLAG = '-c' in sys.argv


# ===== COLORS =====
CRD   = '\033[31m' # red
CGRN   = '\033[32m' # green
CGRAY = '\033[90m' # gray
CRST  = '\033[0m' # reset
CBLD  = '\033[1m' # bold

er = CRD + '[E] ' + CRST


# ===== HELPERS =====
from typing import IO, Any, TypeAlias
null = open(os.devnull, 'w')
_FILE: TypeAlias = None | int | IO[Any]

# prints '> doing smth' to the terminal
def r(args, title='', censor: list[str]=[], stdin: _FILE=None, stdout: _FILE=None, stderr: _FILE=None):
    if title == '' or VERBOSE_FLAG:
        title = ''.join(args)
        for i in censor:
            title = title.replace(i, '<SECRET>')

    print(CGRAY + '> ' + title + CRST)
    try:
        subprocess.run(args, shell=True, check=True, stdin=stdin, stdout=stdout, stderr=stderr)
    except subprocess.CalledProcessError as e:
        exit(e.returncode)

    if VERBOSE_FLAG: print()

# 'fd --extension class . build/classes', but in python and the sh version
def fd(where, ext='', sh=True):
   if sh and shutil.which('fd') != None:
      return f'$(fd {"--extension " + ext if ext.strip() != "" else ""} . {where})'

   ar = list(set([str(x) for x in Path(where).rglob(f'*.{ext}' if ext.strip() != '' else '*')]))
   ar.sort()

   # a little hack to make sh happy
   ar = [x.replace('$', '\\$') for x in ar]

   return ' '.join(ar)


# ===== BUILD PROCESS =====
start_time = time.time()

# starting over
if CLEAN_FLAG:
   if Path(BUILD_FOLDER).exists():
      shutil.rmtree(BUILD_FOLDER)

   os.mkdir(f'{BUILD_FOLDER}/')
   os.mkdir(f'{BUILD_FOLDER}/classes')
   os.mkdir(f'{BUILD_FOLDER}/generated')

# ensure we have a keystore
if not Path(KEYSTORE['path']).exists():
   if KEYSTORE['path'] == 'debug.keystore':
      r(f'''keytool -genkey -v \
  -keystore debug.keystore \
  -alias android \
  -storepass android \
  -keypass android \
  -keyalg RSA \
  -keysize 2048 \
  -validity 10000 \
  -dname "CN=Android Debug,O=Android,C=US"''', title='creating debug.keystore')
   else:
      print(er + f'custom keystore ({KEYSTORE['path']}) was not found!')
      exit(1)

# create R.java with all the resources' ids
r(f'''{AAPT} package \\
   -f -m {AAPT_FLAGS} {AAPT_R_FLAGS} \\
   -J {BUILD_FOLDER}/generated \\
   -M AndroidManifest.xml \\
   -S res \\
   -I {ANDROID_JAR}''',
   title='analyzing resources...')

# if we only asked to create R.java
# './builder.py -R'
if R_FLAG:
   built_time = time.time()

   files = fd(f'{BUILD_FOLDER}/generated', ext='java', sh=False)
   files = ''.join(files) if len(files) == 1 else files

   print(CGRN + f'\nanalyzed resources in {round(built_time - start_time, 2)} seconds: {files}' + CRST)
   exit(0)

libs = fd(LIBS_FOLDER, ext='jar', sh=False).split()

r(f'''{JAVAC} \\
   {JAVAC_FLAGS} \\
   -cp {":".join(libs + [ANDROID_JAR])} \\
   -d {BUILD_FOLDER}/classes \\
   {fd(JAVA_FOLDER, ext='java')} {fd(f'{BUILD_FOLDER}/generated', ext='java')} &&
   {D8} \\
   {fd(f'{BUILD_FOLDER}/classes', ext='class')} \\
   {' '.join(libs)} \\
   --lib {ANDROID_JAR} \\
   --output {BUILD_FOLDER}/''',
   title='compiling java...')

# create apk, add classes.dex to it, zipalign and sign it
r(f'''{AAPT} package \\
   -f -m {AAPT_FLAGS} {AAPT_P_FLAGS} \\
   -S {RES_FOLDER} \\
   -I {ANDROID_JAR} \\
   -M AndroidManifest.xml \\
   -F {BUILD_FOLDER}/app.unaligned.apk
   cd {BUILD_FOLDER}; {AAPT} add app.unaligned.apk classes.dex {DEV_NULL_SHELL} && cd ..

   zipalign -f 4 {ZIPALIGN_FLAGS} {BUILD_FOLDER}/app.unaligned.apk {BUILD_FOLDER}/app.unsigned.apk &&
   JAVA_HOME=/usr/lib/jvm/java-11-openjdk apksigner sign {APKSIGNER_FLAGS} \\
   --ks {KEYSTORE['path']} \\
   --ks-pass pass:{KEYSTORE['pwd']} \\
   --ks-key-alias {KEYSTORE['alias']} \\
   --key-pass pass:{KEYSTORE['alias_pwd']} \\
   --out {BUILD_FOLDER}/{OUTPUT_APK} {BUILD_FOLDER}/app.unsigned.apk''',
   title='making apk...', censor=[KEYSTORE['pwd'], KEYSTORE['alias_pwd']])

# that's it
built_time = round(time.time() - start_time, 2)

s = '' if VERBOSE_FLAG else '\n'
print(CGRN + f'{s}built in {built_time} seconds: {BUILD_FOLDER.rstrip('/')}/{OUTPUT_APK}' + CRST)

if INSTALL_FLAG:
    if 'ANDROID_ROOT' in os.environ:
       # happens if building on android device (like in termux)
       r(f'cat {BUILD_FOLDER}/{OUTPUT_APK} | su -c pm install -S $(wc -c {BUILD_FOLDER}/{OUTPUT_APK})', title='installing...')
    else:
       # otherwise install it via adb
       r(f'adb install {BUILD_FOLDER}/{OUTPUT_APK}',
       title='sideloading...', stdout=null)

