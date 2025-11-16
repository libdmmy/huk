#!/usr/bin/python

import subprocess
import os
import shutil
import sys
import time
from pathlib import Path

import colorama

def r(args, silent=False, title=''):
    if title == '' or '-v' in sys.argv:
        title = ''.join(args)
    
    print(colorama.Fore.LIGHTBLACK_EX + '> ' + title + colorama.Fore.RESET)
    try:
        fargs = {}

        if silent:
            fargs['stdout'] = open(os.devnull, 'w')

        subprocess.run(args, shell=True, check=True, **fargs)
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)

def fd(where, ext=''):
   if shutil.which('fd') != None:
      return f'$(fd {"--extension " + ext if ext.strip() != "" else ""} . {where})'
   
   ar = list(set([str(x) for x in Path(where).rglob(f'*.{ext}' if ext.strip() != '' else '*')]))
   ar.sort()

   # a little hack to make sh happy
   ar = [x.replace('$', '\\$') for x in ar]

   return ' '.join(ar)

def rm(f):
    f = Path(f)
    if f.exists():
        f.unlink()
    
from config import *

start_time = time.time()

shutil.rmtree(f'{BUILD_FOLDER}/')
os.mkdir(f'{BUILD_FOLDER}/')
os.mkdir(f'{BUILD_FOLDER}/classes')
os.mkdir(f'{BUILD_FOLDER}/generated')

r(f'''{AAPT} package \\
   -f -m \\
   -J {BUILD_FOLDER}/generated \\
   -M AndroidManifest.xml \\
   -S res \\
   -I {ANDROID_JAR}''',
   title='generating R.java...')

r(f'''{JDK8_JAVAC} \\
   -source 1.8 -target 1.8 \\
   -cp {ANDROID_JAR} \\
   -d {BUILD_FOLDER}/classes \\
   {fd('java/', ext='java')} {fd(f'{BUILD_FOLDER}/generated', ext='java')}''',
   title='compiling java...')

r(f'''{D8} \\
   {fd(f'{BUILD_FOLDER}/classes', ext='class')} \\
   --lib {ANDROID_JAR} \\
   --output {BUILD_FOLDER}/''',
   title='converting them into classes.dex...')

r(f'''{AAPT} package \\
   -f -m \\
   -S res/ \\
   -I {ANDROID_JAR} \\
   -M AndroidManifest.xml \\
   -F {BUILD_FOLDER}/app.unaligned.apk''',
   title='making apk...')

os.chdir(f'{BUILD_FOLDER}')
r(f'{AAPT} add app.unaligned.apk classes.dex', 
   silent=True, title='adding classes.dex to apk...')
os.chdir('..')


r(f'''zipalign -f 4 {BUILD_FOLDER}/app.unaligned.apk {BUILD_FOLDER}/app.unsigned.apk
  apksigner sign --min-sdk-version 30 \\
   --ks {KEYSTORE['path']} \\
   --ks-pass pass:{KEYSTORE['pwd']} \\
   --ks-key-alias {KEYSTORE['alias']} \\
   --key-pass pass:{KEYSTORE['alias_pwd']} \\
   --out {BUILD_FOLDER}/{OUTPUT_APK} {BUILD_FOLDER}/app.unsigned.apk''',
   title='zipaligning and signing...')

built_time = time.time()

print(colorama.Fore.GREEN + f'\nbuilt in {round(built_time - start_time, 2)} seconds: {BUILD_FOLDER.rstrip('/')}/{OUTPUT_APK}' + colorama.Fore.RESET)

if '--install' in sys.argv:
    r(f'adb install {BUILD_FOLDER}/{OUTPUT_APK}',
       title='sideloading...')

