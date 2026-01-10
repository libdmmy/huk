# huk
one-file script written in python that builds android app from scratch without downloading tons of stuff for gradle<br>
please note that huk is in very early stage, not ready for serious projects, because...
- it doesn't support aar libs, only jar (the one with java classes)
- definitely won't work on windows (using sh in build script)
- I have no idea how to do xml layouts blindly
- not really documented
- the code can be painful to look at

though there are some advantages:
- only requires android.jar (preferably from sdk 30) zip, aapt2, apksigner, zipalign, javac (and maybe keytool) binaries for complete build
- pretty fast build (3-5 secs of clean build on i3-2100 machine)
- can do build in termux (though you have to do setenforce 0 to be able to autoinstall built app)