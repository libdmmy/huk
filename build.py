#!/usr/bin/python

import subprocess
import os
import shutil
import sys
import time

import colorama

def r(args, silent=False, title=''):
    if title == '':
        title = ''.join(args)
    
    print(colorama.Fore.LIGHTBLACK_EX + '> ' + title + colorama.Fore.RESET)
    try:
        fargs = {}

        if silent:
            fargs['stdout'] = open(os.devnull, 'w')

        subprocess.run(args, shell=True, check=True, **fargs)
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)
    
ANDROID_JAR = '/home/dmy/coding/!toolchains/android/android-13/android.jar'
JDK8_JAVAC = '/usr/lib/jvm/java-8-openjdk/bin/javac'

start_time = time.time()

shutil.rmtree('build/')
os.mkdir('build/')
os.mkdir('build/classes')
os.mkdir('build/generated')

r(f'aapt package -f -m -J build/generated -M AndroidManifest.xml -S res -I {ANDROID_JAR}',
   title='generating R.java...')

r(f'{JDK8_JAVAC} -source 1.8 -target 1.8 -cp {ANDROID_JAR} -d build/classes $(fd --extension java . java) $(fd --extension java . build/generated)',
   title='compiling java...')
r(f'd8 $(fd --extension class . build/classes) --lib {ANDROID_JAR} --output build/',
   title='converting them into classes.dex...')
r(f'aapt package -f -m -S res/ -I {ANDROID_JAR} -M AndroidManifest.xml -F build/app.unaligned.apk',
   title='making apk...')

os.chdir('build')
r(f'aapt add app.unaligned.apk classes.dex', 
   silent=True, title='adding classes.dex to apk...')
os.chdir('..')

r('zipalign -f 4 build/app.unaligned.apk build/app.unsigned.apk; apksigner sign --min-sdk-version 30 --ks debug.keystore --ks-pass pass:android --ks-key-alias android --key-pass pass:android --out build/app.apk build/app.unsigned.apk',
   title='zipaligning and signing...')

built_time = time.time()

if '--install' in sys.argv:
    r('adb install build/app.apk',
       title='sideloading...')

print(colorama.Fore.GREEN + f'\nbuilt in {round(built_time - start_time, 2)} seconds' + colorama.Fore.RESET)
