[app]
title = ULTRON
package.name = ultron
package.domain = com.salman
source.dir = .
source.include_exts = py,txt,json
version = 1.0
requirements = python3,kivy,requests,google-genai,python-dotenv
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

android.permissions = INTERNET,RECORD_AUDIO
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
