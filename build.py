#!/usr/bin/python

import subprocess
import os
import shutil
import sys

def r(args):
    s = subprocess.run(args, shell=True)

ANDROID_JAR = '/home/dmy/coding/!toolchains/android/android-13/android.jar'

shutil.rmtree('build/')
os.mkdir('build/')
os.mkdir('build/classes')
os.mkdir('build/generated')

r(f'aapt package -f -m -J build/generated -M AndroidManifest.xml -S res -I {ANDROID_JAR}')
r(f'javac -source 1.8 -target 1.8 -cp {ANDROID_JAR} -d build/classes $(fd --extension java . java) $(fd --extension java . build/generated)')
r(f'd8 $(fd --extension class . build/classes) --lib {ANDROID_JAR} --output build/')
r(f'aapt package -f -m -S res/ -I {ANDROID_JAR} -M AndroidManifest.xml -F build/app.unaligned.apk')

os.chdir('build')
r(f'aapt add app.unaligned.apk classes.dex')
os.chdir('..')

r('zipalign -f 4 build/app.unaligned.apk build/app.unsigned.apk')
r('apksigner sign --min-sdk-version 30 --ks debug.keystore --ks-pass pass:android --ks-key-alias android --key-pass pass:android --out build/app.apk build/app.unsigned.apk')

if '--install' in sys.argv:
    r('adb install build/app.apk')

print('\ndone')
