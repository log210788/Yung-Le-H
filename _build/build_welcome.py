"""Builds Yung Le's (Preply: Yung Le H.) pre-lesson welcome page (index.html) from the shared Sanctuary template.

Run: python -I "D:/Documents/Yung Le H/_build/build_welcome.py"

Bends of the template rules: there is no transcript before lesson 1, so the "transcript" tab holds five
short invented scenes (sarcasm, teasing, hints, opinions, feelings). Hover words show Chinese, simplified / traditional.
Keep test results, timezone and her written learning needs OFF this public page (teacher/ is local only).
"""
import html as H, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TEMPLATE = ROOT.parent / "Tony b" / "template" / "index_template.html"
NOTE = "Between the lines"

# key, word, ipa, pos, level, definition, simplified, traditional, patterns
VOCAB = [
 ("never-get-back","hours of my life I'll never get back","/ˈaʊəz əv maɪ laɪf aɪl ˈnevə ɡet bæk/","idiom","C1","A joking way to say something was a complete waste of time.","完全浪费时间","完全浪費時間",["hours of my life I'll never get back"]),
 ("masterpiece","masterpiece","/ˈmɑː.stə.piːs/","noun","B2","An extremely good film, book or painting. Said about something bad, it is sarcastic.","杰作","傑作",["masterpiece"]),
 ("fair-enough","fair enough","/ˌfeər ɪˈnʌf/","phrase","B2","“I understand your point.” You can say it without fully agreeing.","有道理；行吧","有道理；行吧",["Fair enough"]),
 ("all-over-the-place","all over the place","/ɔːl ˌəʊ.və ðə ˈpleɪs/","idiom","C1","Messy and badly organised.","乱七八糟","亂七八糟",["all over the place"]),
 ("stick-up-for","stick up for","/ˌstɪk ˈʌp fɔː/","phrasal verb","C1","To defend someone or something that is being criticised.","为……说话","為……說話",["stick up for"]),
 ("dont-knock-it","don't knock it till you've tried it","/ˌdəʊnt ˈnɒk ɪt tɪl juːv ˈtraɪd ɪt/","saying","C1","Don't criticise something before you have experienced it.","没试过就别说不好","沒試過就別說不好",["Don't knock it till you've tried it"]),
 ("have-standards","have standards","/hæv ˈstæn.dədz/","phrase","B2","To accept only good things. Often used as a joke about small matters.","我可是有要求的","我可是有要求的",["have standards"]),
 ("says-the-man","says the man who…","/sez ðə mæn huː/","phrase","C1","A teasing reply: “you do the same, or worse!” Also: says the woman who…, says the person who…","你还好意思说","你還好意思說",["Says the man who"]),
 ("is-that-the-time","is that the time?","/ɪz ˈðæt ðə ˈtaɪm/","phrase","B2","Not a real question. It means “it's late, I should go.”","都这么晚了？（该走了）","都這麼晚了？（該走了）",["is that the time?"]),
 ("let-you-go","let you go","/ˌlet juː ˈɡəʊ/","phrase","B2","A kind way to end a conversation, as if the other person is the busy one.","不耽误你了","不耽誤你了",["let you go"]),
 ("early-start","an early start","/ən ˌɜː.li ˈstɑːt/","phrase","B2","When you have to get up or leave early.","得早起","得早起",["an early start"]),
 ("same-again","same again","/ˌseɪm əˈɡen/","phrase","B2","Let's repeat what we just did.","老样子，再来一次","老樣子，再來一次",["Same again"]),
 ("handy","handy","/ˈhæn.di/","adjective","B2","Useful and easy to use.","方便，好用","方便，好用",["handy"]),
 ("torn","torn","/tɔːn/","adjective","C1","Unable to choose between two opinions or options.","很纠结","很糾結",["torn"]),
 ("gutted","gutted","/ˈɡʌt.ɪd/","adjective (informal, UK)","C1","Very disappointed and sad.","非常失望、难过","非常失望、難過",["gutted"]),
 ("ouch","ouch","/aʊtʃ/","exclamation","B1","What you say when something hurts. After a joke, it means “that was a bit harsh, but funny.”","哎哟","哎喲",["Ouch"]),
 ("lets-just-say","let's just say…","/lets ˈdʒʌst seɪ/","phrase","C1","Introduces a polite or funny hint instead of the whole truth.","这么说吧……","這麼說吧……",["Let's just say"]),
 ("suspiciously","suspiciously","/səˈspɪʃ.əs.li/","adverb","C1","In a way that makes you think something is not quite right.","可疑地","可疑地",["suspiciously"]),
 ("hear-back","hear back","/ˌhɪə ˈbæk/","phrasal verb","B2","To get a reply or a decision.","收到回复","收到回覆",["hear back"]),
 ("went-with","go with","/ˈɡəʊ wɪð/","phrasal verb","B2","To choose something or someone.","选择","選擇",["went with"]),
 ("cheer-up","cheer someone up","/ˌtʃɪə sʌm.wʌn ˈʌp/","phrasal verb","B2","To make someone feel happier.","让……开心起来","讓……開心起來",["cheer you up"]),
 ("sarcasm","sarcasm","/ˈsɑː.kæz.əm/","noun","C1","Saying the opposite of what you mean, to be funny or to criticise.","讽刺；说反话","諷刺；說反話",["sarcasm"]),
 ("exaggerate","exaggerate","/ɪɡˈzædʒ.ə.reɪt/","verb","B2","To make something sound bigger or more serious than it is.","夸张","誇張",["exaggerates"]),
 ("tease","tease","/tiːz/","verb","B2","To joke with someone about themselves, in a friendly way.","逗；开玩笑","逗；開玩笑",["Tease"]),
 ("hint","hint","/hɪnt/","noun / verb","B2","Something you suggest without saying it directly.","暗示","暗示",["hint"]),
 ("push-back","push back","/ˌpʊʃ ˈbæk/","phrasal verb","C1","To disagree with an idea, usually politely.","提出不同意见","提出不同意見",["push back"]),
]

SCENES = [
 ("Scene 1 • After the film", [
  ("Maya","So that was two hours of my life I'll never get back."),
  ("You","So you're saying you loved it?"),
  ("Maya","Oh, a masterpiece. My favourite part was when I fell asleep."),
  ("You","Fair enough. The story was all over the place, but I'll stick up for the soundtrack."),
  (NOTE,"This is sarcasm. The clue is that the praise and the details don't match: nobody sleeps through a masterpiece. A good reply plays along with the joke first, then adds one real opinion.")]),
 ("Scene 2 • Ketchup on everything", [
  ("Tom","You put ketchup on that? I'm not sure we can still be friends."),
  ("You","Don't knock it till you've tried it."),
  ("Tom","I have standards, you know."),
  ("You","Says the man who had cereal for dinner last night!"),
  (NOTE,"Tom exaggerates about something tiny, so this is friendly. Tease him back about something just as small, and smile while you say it.")]),
 ("Scene 3 • Is that the time?", [
  ("Priya","Oh wow, is that the time?"),
  ("You","I should let you go. You've got an early start, haven't you?"),
  ("Priya","I do, sadly. But this was really lovely."),
  ("You","It really was. Same again next week?"),
  (NOTE,"Priya isn't asking about the clock. It's a polite hint: she needs to leave. Show that you understood, then end on something warm.")]),
 ("Scene 4 • The AI birthday message", [
  ("Leo","Honestly, I let AI write all my messages now. It saves so much time."),
  ("You","Really? I'm torn. It's handy for work, but I'd be gutted if a friend did that to me."),
  ("Leo","Ouch. Does that mean you've noticed?"),
  ("You","Let's just say your birthday message was suspiciously polite."),
  (NOTE,"You can like someone and still push back. Agree with one part, say what you really think, and finish lightly. Leo's “ouch” is playful: he isn't really hurt.")]),
 ("Scene 5 • “It's fine”", [
  ("You","Did you ever hear back about the flat?"),
  ("Sam","Yeah. They went with someone else. It's fine."),
  ("You","Hmm, that didn't sound very fine. Do you want to talk about it, or shall I cheer you up with food?"),
  ("Sam","…Food. Definitely food."),
  (NOTE,"A short, flat “it's fine” often means the opposite. You don't need perfect words. Say what you noticed, then offer a choice.")]),
]

STRENGTHS = [
 ("Buy a second","“Hmm, let me think…”","A natural pause. Nobody expects an instant answer."),
 ("Half agree","“Yes and no.”","Then give one reason for each side."),
 ("Check the joke","“Wait, are you being serious?”","Native speakers say this all the time."),
 ("Show interest","“Go on…”","Two words that make people tell you more."),
 ("Give your view","“I might be wrong, but…”","A soft start for a strong opinion."),
 ("Pass it back","“What about you?”","Add it after your answer to keep things moving."),
]
POLISHES = [
 ("After a film","Yes, it was good.","I liked it, but that ending made no sense to me.","One good point plus one complaint gives the other person something to answer."),
 ("Someone teases you","Oh… sorry.","Wow, okay. I see how it is!","You sound amused, not hurt. Smile and stretch the “wow”."),
 ("You don't agree","Yes, maybe you are right.","I see what you mean, but I'd say the opposite.","You respect their idea and still give your own."),
 ("You missed the joke","Ha ha, yes.","Okay, that one went over my head. Explain?","Being honest about it is charming, and you learn the joke."),
]
DECODER = [
 ("Sarcasm","Great. More rain.","I'm tired of this rain."),
 ("Polite hint","It's getting a bit cold in here.","Could you close the window?"),
 ("Polite no","I'll think about it.","Probably not. (Listen to the voice!)"),
 ("Friendly teasing","Oh, look who finally arrived!","You're late, but I'm happy to see you."),
 ("Careful criticism","That's an interesting choice.","I wouldn't choose that."),
 ("Playful surprise","Shut up! Really?","Wow, tell me more!"),
]
PLACES = [
 ("TV & films","Pick one","1. What should Lewis watch?","Recommend one film or series, then warn him about one that everybody loves but you don't.","“Everyone loves it, but honestly…”"),
 ("Food","Pick a side","2. The food you will defend","Which food do you love that other people find strange? Which popular food is overrated?","“Don't knock it till you've tried it.”"),
 ("Tech","Yes and no","3. Helpful or annoying?","Choose one app or gadget. What would you miss, and what drives you mad about it?","“I'm torn. On the one hand…”"),
 ("People","A small story","4. Lost in translation","Has a joke ever confused you, in any language? What happened next?","“That one went over my head.”"),
]
QUIZ = [
 ("1. Your friend looks at the rain: “Lovely beach weather!” What do they mean?",["The weather is awful","Let's go to the beach","They enjoy rain"],0,"The words are positive but the situation is not, so it is sarcasm."),
 ("2. After dinner, your host says: “Well, it's been a long day…”",["They want to hear about your day","It's a hint that it's time to go home","They want another drink"],1,"A polite hint. You could say: “I should let you go!”"),
 ("3. “You've read ONE book about wine and now you're an expert?”",["Real anger","Friendly teasing","A compliment"],1,"They exaggerate about something small. Try: “Says the man who…”"),
 ("4. You like half of your friend's idea. What sounds most natural?",["“I disagree with you.”","“Yes, yes, yes.”","“I'm torn. I love the idea, but not the price.”"],2,"“Torn” lets you share both sides."),
 ("5. “How was the date?” “It was… interesting.”",["It was probably strange or bad","It was wonderful","They learned a lot"],0,"The pause before “interesting” is the clue."),
 ("6. A friend says “I'm fine” in a flat voice. What is a kind reply?",["“Good!”","“You don't sound fine. Want to talk about it?”","“Why are you angry?”"],1,"Say what you noticed and leave the choice to them."),
]


def build():
    tpl = TEMPLATE.read_text(encoding="utf-8")
    (HERE / "index_template.html").write_text(tpl, encoding="utf-8")
    db, turns, n = {}, [], 0
    for s, (title, lines) in enumerate(SCENES, 1):
        for i, (spk, txt) in enumerate(lines):
            n += 1
            h = H.escape(txt, quote=False)
            for key, word, ipa, pos, lvl, d, sim, tra, pats in VOCAB:
                if key in db:
                    continue
                for p in pats:
                    m = re.search(r"(?<!\w)" + re.escape(p), h)
                    if m:
                        h = h[:m.start()] + f'<span class="vocab-mark" data-vkey="{key}" onclick="inspectVocab(\'{key}\')">{m.group(0)}</span>' + h[m.end():]
                        zh = sim if sim == tra else f"{sim} / {tra}"
                        db[key] = dict(word=word, ipa=ipa, pos=pos, level=lvl, time=f"Scene {s}", turnId=f"turn-{n}",
                                       cat="between-the-lines", quote=f"{spk}: “{txt}”", l1=zh, **{"def": d})
                        break
            t = dict(id=f"turn-{n}", speaker=spk, time=f"Scene {s}", html=h)
            if i == 0:
                t.update(chapterId=f"chap-{s}", chapterTitle=title)
            turns.append(t)
    missing = [v[0] for v in VOCAB if v[0] not in db]
    assert not missing, missing

    J = lambda o: json.dumps(o, ensure_ascii=False, indent=1).replace("</", "<\\/")
    cfg = dict(studentName="Yung Le", lessonNumber="Lesson 01", lessonDate="Before our first lesson", lessonSubtitle="Reading Between the Lines",
               l1FlagAndLabel="中文:",
               heroHeadingHtml='Welcome, Yung Le. Let\'s <span class="text-autumn-700 italic font-semibold">Read Between the Lines</span>',
               heroIntroText="Sometimes the words are easy but the meaning is hidden: a joke, a tease, a hint. Here are five tiny scenes to enjoy before we meet. Hover over (or tap) a highlighted word for its meaning, level and Chinese translation. There is no homework, so just look around. After our lesson, this page will hold your notes and new words.",
               defaultSpotlightKey="says-the-man")
    pack = lambda names, rows: [dict(zip(names, r)) for r in rows]
    data = "\n\n    ".join([
        f"const LESSON_CONFIG = {J(cfg)};", f"const VOCAB_DB = {J(db)};", f"const TRANSCRIPT_TURNS = {J(turns)};",
        f"const STUDENT_STRENGTHS = {J(pack(('time','phrase','note'), STRENGTHS))};",
        f"const GENTLE_POLISHES = {J([dict(time='Try it', topic=a, said=b, natural=c, why=d) for a, b, c, d in POLISHES])};",
        f"const ASR_FIXES = {J([dict(time='', speaker=a, wrong=b, right=c, note='') for a, b, c in DECODER])};",
        f"const CULTURAL_PLACES = {J([dict(meta=a, badge=b, title=c, desc=d, quote=e, tags=[]) for a, b, c, d, e in PLACES])};",
        "const FLASHCARD_KEYS = " + J([k for k in ("says-the-man","fair-enough","torn","stick-up-for","all-over-the-place","dont-knock-it","is-that-the-time","let-you-go","lets-just-say","gutted","cheer-up","push-back")]) + ";",
        f"const QUIZ_QUESTIONS = {J(pack(('q','options','correct','explain'), QUIZ))};", ""])
    a = tpl.index("const LESSON_CONFIG = {")
    b = tpl.index("// =========================================================================\n    // CORE APPLICATION ENGINE")
    out = tpl[:a] + data + "\n    " + tpl[b:]

    def sub(old, new, count=None):
        nonlocal out
        found = out.count(old)
        assert found and (count is None or found == count), (old, found)
        out = out.replace(old, new)

    # wording: scenes instead of a transcript
    sub("${LESSON_CONFIG.lessonNumber} • Conversation & Vocabulary", "${LESSON_CONFIG.lessonNumber} • Between the Lines", 1)
    sub("A calm, tidy space with your corrected lesson transcript, timestamps, and flagged vocabulary", "A calm place for real conversation: jokes, hints and your own opinions")
    sub(">Full Audio Log<", ">5 short scenes<"); sub(">Full Transcript<", ">Mini Scenes<")
    sub("Every turn tidied with inline vocab & timestamps", "What people say, and what they really mean")
    sub("B2–C2 words, UK audio & translations", "Natural phrases, UK audio & Chinese")
    sub("`${ASR_FIXES.length} Fixes`", "`${ASR_FIXES.length} Decoded`"); sub(">Note-Taker Fixes<", ">Say It Your Way<")
    sub("Sorted spelling errors & gentle phrasing tips", "Hidden meanings & livelier replies")
    sub(">Topics & Review<", ">Chat & Play<"); sub(">Places & Practice<", ">Topics & Quiz<")
    sub("Cultural notes, flashcards & gentle quiz", "Four topics, flashcards & a small quiz")
    sub("1. Lesson Transcript & Inline Vocab", "1. Mini Scenes"); sub("2. Vocabulary Dictionary", "2. Phrases")
    sub("3. Note-Taker Fixes & Gentle Notes", "3. Say It Your Way"); sub("4. Cultural Places & Prompts", "4. Let's Talk About…")
    sub("5. Peaceful Practice", "5. Practice")
    sub("Interactive Conversation Transcript", "Five Mini Scenes")
    sub("Our Conversation — With Vocabulary Explained Right Where We Said It", "What Do They Really Mean?")
    sub("Search transcript or time...", "Search the scenes..."); sub("Search word, meaning, time...", "Search word or meaning...")
    sub("How It Was Used in Our Lesson", "In the Scene"); sub("Timestamped Lexicon", "Your First Phrases")
    sub("All Levels (B2–C2)", "All Levels"); sub('              <option value="C2">C2 Mastery</option>\n', "")
    sub("See in Transcript →", "See it in the scene →"); sub("Match the Word to Our Conversation", "What Do They Really Mean?")
    sub("Click card to reveal meaning & lesson context", "Tap the card for the meaning")
    sub("Your Natural Strengths & Gentle Phrasing Polishes", "From a Safe Answer to Your Own Voice")
    sub("Expressions You Used Naturally & Accurately Today", "Six Small Phrases That Keep a Chat Alive")
    sub("How We Sorted Out the Automated Note-Taker's Spelling Mistakes", "The Hidden Meaning Decoder")
    sub("Places, Topics & Visual Prompts from Our Conversation", "Choose What We Talk About First")
    sub("In the moment:", "Safe answer:"); sub("Natural Polish:", "With personality:")
    sub("text-xs line-through text-stone-400", "text-sm text-stone-700")
    sub('Note-taker wrote: "${f.wrong}"', 'They say: “${f.wrong}”'); sub('Actually said: "${f.right}"', 'They mean: ${f.right}')
    sub("<span>${f.speaker}</span><span>🕒 ${f.time}</span>", "<span>${f.speaker}</span>")
    sub("LESSON_CONFIG.studentName;\n      document.getElementById('opt-student-speaker').textContent = `${LESSON_CONFIG.studentName}'s Turns Only`", "'You';\n      document.getElementById('opt-student-speaker').textContent = 'Your lines only'")
    sub('<option value="all">Both Speakers</option>', '<option value="all">Everyone</option>')
    sub('              <option value="Louie">Louie Only</option>\n', f'              <option value="{NOTE}">Explanations only</option>\n')
    sub("turn.speaker !== 'Louie'", "turn.speaker === 'You'"); sub("'🍂 Louie'", f"(turn.speaker === '{NOTE}' ? '💡 ' : '🍂 ') + turn.speaker")
    out = out.replace("🕒 ${turn.time}", "${turn.time}").replace("🕒 ${item.time}", "${item.time}").replace("🕒 ${p.time}", "${p.time}").replace("🕒 00:00", "")
    # the note-taker toggle has nothing to toggle before lesson 1
    out, k = re.subn(r'\s*<button onclick="toggleAsrBadges\(\)".*?</button>', "", out, flags=re.S)
    assert k == 1
    # survive a blocked CDN
    out = out.replace("if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();", "lucide.createIcons();")
    out = out.replace("lucide.createIcons();", "if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();")
    out = out.replace("      initVocabTooltips();\n", "      if (typeof tippy === 'function') initVocabTooltips();\n")

    low = out.lower()
    for private in ("placement test", "overthinking", "new york", "simply agreeing", "louie"):
        assert private not in low.replace("getelementbyid", ""), private
    assert "â€" not in out and "</html>" in out
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print(f"OK: {len(turns)} lines, {len(db)} phrases, {len(out)} bytes")


if __name__ == "__main__":
    build()
