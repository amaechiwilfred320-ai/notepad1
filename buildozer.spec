
[app]

title = NoteLock
package.name = notelock
package.domain = org.notelock

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,txt,json,mp3,wav,m4a,pdf

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

icon.filename = icon.png

android.permissions = INTERNET

android.api = 34
android.minapi = 23
android.ndk = 25b

android.archs = arm64-v8a

android.accept_sdk_license = True

p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
