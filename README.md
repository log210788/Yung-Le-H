# Yung Le: English with Lewis

Live site: https://log210788.github.io/Yung-Le-H/

- `index.html`: DEMO of a lesson page (`python -I _build/build_demo.py`), from the shared Sanctuary template. The conversation is made up. Hover words show Chinese (simplified / traditional).
- `practice/`: DEMO of the daily app, on the same engine as the other practice apps. Answers are logged to Firebase `/practice/yungle/events`; see them with `D:\tutor\practice-dashboard\refresh-yungle.ps1`.
- After lesson 1: build the real lesson page as `index.html`. In the app, APPEND to `BUILD` / `CHOICE` (ids are positional), update `LESSON`, then run `python -I _build/build_practice.py` for new words.
- `transcripts/` and `teacher/` are local only and are not published.
