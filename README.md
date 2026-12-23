<img src="docs/Icon.svg" width="96" alt="">

# முனாஜாத் · Munajat

A Tamil-first dua app for Android, by NOUSWAKE. 285 duas with full tashkil, pronunciation, Tamil and English meanings, who said each one, and how authentic it is. It works offline. The only thing it goes online for is asking GitHub, once a day, whether a newer version is out.

## Install

Download the APK from [the newest release](https://github.com/Useroftea/Nouswake-Munajat/releases/latest) on the phone, open it and allow the install. Android 8 or newer. Favourites and settings stay on the phone.

The Android workflow here builds **unsigned** and debug copies for testing. The signing key is not in this repository.

## In the app

- **Categories** by feeling, daily life, worship, family, health, life and faith. Each list is grouped by who asked: the Prophet ﷺ, other prophets, women, Companions, Imams, and the righteous in the Qur'an.
- **Search** in Tamil, English, Arabic or by sound (`hasbunallah`, `kavalai`, `bukhari 6306`). Small typing mistakes are fine.
- **Grandma mode** (பாட்டி): bigger letters and buttons, a simpler home screen, slower reading.
- Favourites, a tap counter for repeated duas, sharing, four themes, text size, English on or off.
- **Listen** reads the Tamil meaning with the phone's own Tamil voice. The Arabic is not read by machine.

## Change something

| To change | Edit |
| --- | --- |
| Duas, meanings, notes | `content/*.py`, then run `python3 tools/build.py` (see [Sources](docs/Sources.md)) |
| Categories, people, search words | `content/meta.py`, then the same command |
| Screens | `app/src/main/assets/app.js` and `style.css` |
| Android parts | `app/src/main/java/io/nouswake/munajat/MainActivity.java` |

Check the screens with `python3 tools/ui_test.py pictures` (needs Playwright and Chrome). `python3 tools/fit_test.py` looks for text that is cut off, on small and large phones. Check a phone with `python3 tools/phone_test.py app.apk pictures`.

## Release

Raise `versionCode` and `versionName` in `app/build.gradle`. With JDK 17 and Android SDK 35, set `MUNAJAT_KEYSTORE` and `MUNAJAT_KEY_PASSWORD`, then run `bash gradlew assembleRelease`. Always use the same key, or phones will refuse the update.

Then make a GitHub release with the tag `v1.2.3` and attach the signed file as `Munajat-1.2.3.apk`. Both names matter: installed apps read the version from the tag and download the file by that name. Within a day they offer it to people, who tap to install.

Fonts: Arima, Anek Tamil, Noto Sans and Scheherazade New (SIL Open Font License). Icons: Lucide (ISC).
