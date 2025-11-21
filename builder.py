#!/usr/bin/python

import subprocess
import os
import shutil
import sys
import time
from pathlib import Path

import colorama

VERBOSE_FLAG = '-v' in sys.argv
R_FLAG = '-R' in sys.argv
INSTALL_FLAG = '-i' in sys.argv

e = sys.exit

def strip_slashes(s):
    while True:
      o = s
      s = s.replace('//', '/')
      if o == s:
         return s

from typing import IO, Any, TypeAlias
null = open(os.devnull, 'w')
_FILE: TypeAlias = None | int | IO[Any]

def r(args, title='', censor: list[str]=[], stdin: _FILE=None, stdout: _FILE=None, stderr: _FILE=None):
    if title == '' or VERBOSE_FLAG:
        title = ''.join(args)
        for i in censor:
            title = title.replace(i, '<SECRET>')
        title = strip_slashes(title)
    
    print(colorama.Fore.LIGHTBLACK_EX + '> ' + title + colorama.Fore.RESET)
    try:
        subprocess.run(args, shell=True, check=True, stdin=stdin, stdout=stdout, stderr=stderr)
    except subprocess.CalledProcessError as e:
        e(e.returncode)

    if VERBOSE_FLAG: print()

def fd(where, ext='', sh=True):
   if sh and shutil.which('fd') != None:
      return f'$(fd {"--extension " + ext if ext.strip() != "" else ""} . {where})'
   
   ar = list(set([str(x) for x in Path(where).rglob(f'*.{ext}' if ext.strip() != '' else '*')]))
   ar.sort()

   # a little hack to make sh happy
   ar = [x.replace('$', '\\$') for x in ar]

   return ' '.join(ar)
    
from config import *

start_time = time.time()

if Path(BUILD_FOLDER).exists():
   shutil.rmtree(BUILD_FOLDER)

os.mkdir(f'{BUILD_FOLDER}/')
os.mkdir(f'{BUILD_FOLDER}/classes')
os.mkdir(f'{BUILD_FOLDER}/generated')

r(f'''{AAPT} package \\
   -f -m {AAPT_FLAGS} {AAPT_R_FLAGS} \\
   -J {BUILD_FOLDER}/generated \\
   -M AndroidManifest.xml \\
   -S res \\
   -I {ANDROID_JAR}''',
   title='analyzing resources...')

if R_FLAG:
   built_time = time.time()

   files = fd(f'{BUILD_FOLDER}/generated', ext='java', sh=False)
   files = ''.join(files) if len(files) == 1 else files

   print(colorama.Fore.GREEN + f'\nanalyzed resources in {round(built_time - start_time, 2)} seconds: {files}' + colorama.Fore.RESET)
   e(0)

r(f'''{JAVAC} \\
   {JAVAC_FLAGS} \\
   -cp {ANDROID_JAR} \\
   -d {BUILD_FOLDER}/classes \\
   {fd(JAVA_FOLDER, ext='java')} {fd(f'{BUILD_FOLDER}/generated', ext='java')}
   {D8} \\
   {fd(f'{BUILD_FOLDER}/classes', ext='class')} \\
   --lib {ANDROID_JAR} \\
   --output {BUILD_FOLDER}/''',
   title='compiling java...')

r(f'''{AAPT} package \\
   -f -m {AAPT_FLAGS} {AAPT_P_FLAGS} \\
   -S {RES_FOLDER} \\
   -I {ANDROID_JAR} \\
   -M AndroidManifest.xml \\
   -F {BUILD_FOLDER}/app.unaligned.apk
   cd {BUILD_FOLDER}; {AAPT} add app.unaligned.apk classes.dex {DEV_NULL_SHELL}; cd ..
   
   zipalign -f 4 {ZIPALIGN_FLAGS} {BUILD_FOLDER}/app.unaligned.apk {BUILD_FOLDER}/app.unsigned.apk
   apksigner sign {APKSIGNER_FLAGS} \\
   --ks {KEYSTORE['path']} \\
   --ks-pass pass:{KEYSTORE['pwd']} \\
   --ks-key-alias {KEYSTORE['alias']} \\
   --key-pass pass:{KEYSTORE['alias_pwd']} \\
   --out {BUILD_FOLDER}/{OUTPUT_APK} {BUILD_FOLDER}/app.unsigned.apk''',
   title='making apk...', censor=[KEYSTORE['pwd'], KEYSTORE['alias_pwd']])

built_time = round(time.time() - start_time, 2)

s = '' if VERBOSE_FLAG else '\n'
print(colorama.Fore.GREEN + f'{s}built in {built_time} seconds: {BUILD_FOLDER.rstrip('/')}/{OUTPUT_APK}' + colorama.Fore.RESET)

if INSTALL_FLAG:
    if 'ANDROID_ROOT' in os.environ:
       r(f'cat {BUILD_FOLDER}/{OUTPUT_APK} | su -c pm install -S $(wc -c {BUILD_FOLDER}/{OUTPUT_APK})', title='installing...')
    else:
       r(f'adb install {BUILD_FOLDER}/{OUTPUT_APK}',
       title='sideloading...')

