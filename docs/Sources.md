# Where the duas come from

`tools/build.py` writes `app/src/main/assets/data.js`. The Arabic of Qur'an and hadith entries is copied by the script from the texts below, never typed. If a quote cannot be found in its source, the build stops.

Put these files in one folder and set `MUNAJAT_SOURCES` to it:

| File | From |
| --- | --- |
| `ara-quransimple.json`, and `chapters.json` made from `info.json` | github.com/fawazahmed0/quran-api (branch 1, `editions/`) |
| `ara-bukhari.json`, `ara-muslim.json`, `ara-abudawud.json`, `ara-tirmidhi.json`, `ara-nasai.json`, `ara-ibnmajah.json` | github.com/fawazahmed0/hadith-api (branch 1, `editions/ara-*.min.json`) |
| `books/*.txt` | github.com/OpenITI, the books named in `content/books.py` |

`chapters.json` is a list of `{"chapter": 1, "en": "Al-Faatiha"}`.

## Gradings

- Bukhari and Muslim: sahih by the agreement of hadith scholars.
- The four Sunan: the gradings in the hadith files, by al-Albani, Zubair Ali Zai, Shu‘ayb al-Arna’ut and Bashshar Awwad. If one grades a hadith authentic and another weak, the app says that scholars differ and lists each grading.
- Entries in `content/books.py`: the grading and its reference are written beside each entry by hand. These few were not checked by the script.
- Sayings of Companions and Imams are marked as early sayings, not hadith. Most have no published grading, and the app does not claim one.

## Written for this app

- The Tamil and English meanings, titles and notes.
- The vowel marks in `content/books.py`. Those books are printed without them. The letters are checked against the book; the marks are not.
- The pronunciation, made by `tools/translit.py` from the vowel marks. It follows the way the words join when recited, and drops the last vowel at a full stop.
- `FIXES` in `tools/build.py` lists misprints found in the downloaded texts.
