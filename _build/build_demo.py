"""Builds Yung Le's (Preply: Yung Le H.) DEMO page (index.html): what her page will look like after a real lesson.

Run: python -I "D:/Documents/Yung Le H/_build/build_demo.py"

The conversation is INVENTED and labelled as a sample ("Sample student", never her name).
Hover words show Chinese, simplified / traditional. Keep her test results, timezone and written learning
needs OFF this public page (teacher/ is local only). VOCAB also feeds the practice app (build_practice.py).
"""
import html as H, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TEMPLATE = ROOT.parent / "Tony b" / "template" / "index_template.html"
STUDENT = "Sample student"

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

# (time, speaker, text). {{right|wrong}} = a note-taker mistake we fixed
CHAPTERS = [
 ("Chapter I • A Terrible Film", [
  ("00:12","Lewis","So, what did you watch at the weekend?"),
  ("00:16",STUDENT,"A superhero film with my friend Maya. She said: “That was two hours of my life I'll never get back.” Then she said it was a masterpiece! I was confused."),
  ("00:34","Lewis","Ha! That's sarcasm. The praise and the details don't match, so she means the opposite. What did you think of it?"),
  ("00:46",STUDENT,"The story was all over the place, but I want to stick up for the {{soundtrack|sound truck}}.")]),
 ("Chapter II • Friendly Teasing", [
  ("04:10","Lewis","Now I'm your friend Tom. “You put {{ketchup|catch up}} on that? I'm not sure we can still be friends.”"),
  ("04:19",STUDENT,"Oh… sorry. Is he angry?"),
  ("04:23","Lewis","Not at all! He exaggerates about something tiny, so it's friendly. Tease him back."),
  ("04:35",STUDENT,"Okay. Don't knock it till you've tried it!"),
  ("04:39","Lewis","“I have standards, you know.”"),
  ("04:43",STUDENT,"Says the man who had cereal for dinner last night!")]),
 ("Chapter III • A Polite Hint", [
  ("09:05","Lewis","You're having dinner with a friend. She looks at her phone: “Oh wow, is that the time?” What do you say?"),
  ("09:14",STUDENT,"It's nine o'clock."),
  ("09:17","Lewis","True! But she isn't asking about the clock. It's a hint: she needs to go."),
  ("09:26",STUDENT,"Ah! “I should let you go. You've got an early start.”"),
  ("09:33","Lewis","Lovely. Then finish with something warm: “Same again next week?”")]),
 ("Chapter IV • Don't Just Agree", [
  ("14:20","Lewis","I let AI write all my messages now. It saves so much time."),
  ("14:27",STUDENT,"Hmm, I'm torn. It's handy for work, but I'd be gutted if a friend did that to me."),
  ("14:36","Lewis","Ouch! But that's a great way to push back. So, have you noticed it in my messages?"),
  ("14:44",STUDENT,"Let's just say your last one was suspiciously polite."),
  ("14:49","Lewis","Fair enough!")]),
 ("Chapter V • “It's Fine”", [
  ("19:40","Lewis","Last one. You ask Sam: “Did you ever hear back about the flat?” He says: “Yeah. They went with someone else. It's fine.”"),
  ("19:52",STUDENT,"I don't think it's fine. His {{voice is flat|boys is flat}}."),
  ("19:58","Lewis","Well noticed. So what could you say?"),
  ("20:03",STUDENT,"Maybe I say: “Do you want to talk about it, or shall I cheer you up with food?”"),
  ("20:11","Lewis","That's exactly what a good friend would say.")]),
]

STRENGTHS = [
 ("00:46","“I want to stick up for the soundtrack.”","A real opinion of your own, not just “it was good”."),
 ("04:43","“Says the man who had cereal for dinner!”","Quick, playful and about something small. Perfect teasing."),
 ("14:27","“Hmm, I'm torn.”","It buys you time and shows both sides."),
 ("14:44","“Suspiciously polite.”","One well-chosen word makes the joke."),
 ("19:52","“I don't think it's fine.”","You heard the feeling behind the words."),
 ("20:03","“…or shall I cheer you up with food?”","Kind and light at the same time."),
]
POLISHES = [
 ("04:19","When someone teases you","Oh… sorry. Is he angry?","Wow, okay. I see how it is!","You sound amused, not hurt. Smile and stretch the “wow”."),
 ("09:14","When you hear a hint","It's nine o'clock.","Oh, you're right. I should let you go!","Answer the meaning, not the words."),
 ("00:16","When you don't get it","I was confused.","Wait, are you being serious?","Native speakers ask this all the time. It keeps the chat moving."),
 ("20:03","Imagining a situation","Maybe I say…","I'd probably say…","Use “I'd” (I would) for something you imagine."),
]
ASR_NOTES = {"soundtrack":"The film's music. The note-taker heard two other words.","ketchup":"Same sounds, very different dinner!","voice is flat":"A flat voice has no energy or emotion."}
PLACES = [
 ("00:12 – 04:09","TV & films","1. Loved by everyone, except you","Recommend one film or series. Then name one that everybody loves but you don't.","“Everyone loves it, but honestly…”"),
 ("04:10 – 09:04","Food","2. The food you will defend","Which food do you love that other people find strange? Which popular food is overrated?","“Don't knock it till you've tried it.”"),
 ("14:20 – 19:39","Tech","3. Helpful or annoying?","Choose one app or gadget. What would you miss, and what drives you mad about it?","“I'm torn. On the one hand…”"),
 ("19:40 – 20:15","People","4. Lost in translation","Has a joke ever confused you, in any language? What happened next?","“That one went over my head.”"),
]
QUIZ = [
 ("1. Your friend looks at the rain: “Lovely beach weather!” What do they mean?",["The weather is awful","Let's go to the beach","They enjoy rain"],0,"The words are positive but the situation is not, so it is sarcasm."),
 ("2. After dinner, your host says: “Well, it's been a long day…”",["They want to hear about your day","It's a hint that it's time to go home","They want another drink"],1,"A polite hint. You could say: “I should let you go!”"),
 ("3. “You've read ONE book about wine and now you're an expert?”",["Real anger","Friendly teasing","A compliment"],1,"They exaggerate about something small. Try: “Says the man who…”"),
 ("4. You like half of your friend's idea. What sounds most natural?",["“I disagree with you.”","“Yes, yes, yes.”","“I'm torn. I love the idea, but not the price.”"],2,"“Torn” lets you share both sides."),
 ("5. “How was the date?” “It was… interesting.”",["It was probably strange or bad","It was wonderful","They learned a lot"],0,"The pause before “interesting” is the clue."),
 ("6. A friend says “I'm fine” in a flat voice. What is a kind reply?",["“Good!”","“You don't sound fine. Want to talk about it?”","“Why are you angry?”"],1,"Say what you noticed and leave the choice to them."),
]


APP_URL = "practice/"
STEPS = [
 ("📘","Your lesson page","After a lesson, this page holds our real conversation: tidy, with timestamps, new phrases and gentle corrections. The sample below shows you how it looks."),
 ("📱","Your daily app","Five to ten minutes a day on your phone. It turns your own sentences and new phrases into short exercises, and brings back the ones you miss."),
 ("🎭","Real scenes, lots of speaking","We act out short everyday moments, then try them again with more of your personality in them."),
]
ROADMAP = [
 ("Reading between the lines","Sarcasm, hints and what people really mean."),
 ("Teasing and quick comebacks","Join in the joke without overthinking it."),
 ("Disagree and stay friends","Share a strong opinion and keep it light."),
 ("Tell a story people enjoy","Set it up, build it, and land the ending."),
 ("Hearing the feeling","Notice tone and mood, and reply with care."),
 ("Film night","Use a scene you love to pull it all together."),
]


def whats_to_come():
    steps = "".join(f'<div class="sanctuary-subcard rounded-2xl p-5"><p class="text-2xl">{i}</p><p class="font-semibold text-sage-800 mt-1">{t}</p><p class="text-sm text-stone-600 leading-relaxed mt-1">{d}</p></div>' for i, t, d in STEPS)
    road = "".join(f'<li class="sanctuary-subcard rounded-2xl p-4 flex gap-3"><span class="font-serif text-2xl font-bold text-autumn-600">{n}</span><span><span class="block font-semibold text-slatewarm-900 text-sm">{t}</span><span class="block text-xs text-stone-600 mt-0.5">{d}</span></span></li>' for n, (t, d) in enumerate(ROADMAP, 1))
    return f"""<!-- WHAT'S TO COME -->
    <section id="whats-to-come" class="sanctuary-card rounded-3xl p-6 sm:p-8 space-y-6">
      <div class="flex flex-wrap items-end justify-between gap-4">
        <h2 class="font-serif text-2xl sm:text-3xl font-bold text-slatewarm-900">What's to Come</h2>
        <a href="{APP_URL}" class="px-5 py-3 rounded-2xl bg-sage-700 hover:bg-sage-800 text-white text-sm font-semibold transition">📱 Try the demo app (2 minutes)</a>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">{steps}</div>
      <div>
        <h3 class="font-serif text-xl font-bold text-slatewarm-900">Where our first six lessons could go</h3>
        <p class="text-sm text-stone-600 mt-1 mb-3">This is a first idea. We'll shape it together when we meet.</p>
        <ol class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">{road}</ol>
      </div>
    </section>

    """


def build():
    tpl = TEMPLATE.read_text(encoding="utf-8")
    (HERE / "index_template.html").write_text(tpl, encoding="utf-8")
    db, turns, asr = {}, [], []
    for c, (title, lines) in enumerate(CHAPTERS, 1):
        for i, (time, spk, txt) in enumerate(lines):
            tid = f"turn-{len(turns) + 1}"
            plain = re.sub(r"\{\{(.+?)\|.+?\}\}", r"\1", txt)
            h = H.escape(txt, quote=False)
            for key, word, ipa, pos, lvl, d, sim, tra, pats in VOCAB:
                if key in db:
                    continue
                m = next((m for p in pats if (m := re.search(r"(?<!\w)" + re.escape(p), h))), None)
                if m:
                    h = h[:m.start()] + f'<span class="vocab-mark" data-vkey="{key}" onclick="inspectVocab(\'{key}\')">{m.group(0)}</span>' + h[m.end():]
                    db[key] = dict(word=word, ipa=ipa, pos=pos, level=lvl, time=time, turnId=tid, cat="between-the-lines",
                                   quote=f"{spk} ({time}): {plain}", l1=sim if sim == tra else f"{sim} / {tra}", **{"def": d})

            def pill(m):
                asr.append(dict(time=time, speaker=spk, wrong=m.group(2), right=m.group(1), note=ASR_NOTES[m.group(1)]))
                return f'{m.group(1)} <span class="asr-fix-pill">✨ Fixed <span class="text-stone-400">(note-taker wrote: "{m.group(2)}")</span></span>'
            h = re.sub(r"\{\{(.+?)\|(.+?)\}\}", pill, h)
            t = dict(id=tid, speaker=spk, time=time, html=h)
            if i == 0:
                t.update(chapterId=f"chap-{c}", chapterTitle=title)
            turns.append(t)
    missing = [v[0] for v in VOCAB if v[0] not in db]
    assert not missing, missing

    J = lambda o: json.dumps(o, ensure_ascii=False, indent=1).replace("</", "<\\/")
    pack = lambda names, rows: [dict(zip(names, r)) for r in rows]
    cfg = dict(studentName="Yung Le", lessonNumber="Demo", lessonDate="Demo", lessonSubtitle="A preview of your lessons with Lewis",
               l1FlagAndLabel="中文:",
               heroHeadingHtml='Welcome, Yung Le. Here\'s a Taste of <span class="text-autumn-700 italic font-semibold">What\'s to Come</span>',
               heroIntroText="This is a demo of the page you'll have after our lessons. The conversation below is a made-up sample; your own words will take its place. Hover over (or tap) a highlighted phrase to see its meaning, level and Chinese translation.",
               defaultSpotlightKey="says-the-man")
    data = "\n\n    ".join([
        f"const LESSON_CONFIG = {J(cfg)};", f"const VOCAB_DB = {J(db)};", f"const TRANSCRIPT_TURNS = {J(turns)};",
        f"const STUDENT_STRENGTHS = {J(pack(('time','phrase','note'), STRENGTHS))};",
        f"const GENTLE_POLISHES = {J(pack(('time','topic','said','natural','why'), POLISHES))};",
        f"const ASR_FIXES = {J(asr)};",
        f"const CULTURAL_PLACES = {J(pack(('meta','badge','title','desc','quote'), PLACES))};",
        "const FLASHCARD_KEYS = " + J([k for k in ("says-the-man","fair-enough","torn","stick-up-for","all-over-the-place","dont-knock-it","is-that-the-time","let-you-go","lets-just-say","gutted","cheer-up","push-back")]) + ";",
        f"const QUIZ_QUESTIONS = {J(pack(('q','options','correct','explain'), QUIZ))};", ""])
    a = tpl.index("const LESSON_CONFIG = {")
    b = tpl.index("// =========================================================================\n    // CORE APPLICATION ENGINE")
    out = tpl[:a] + data + "\n    " + tpl[b:]

    def sub(old, new):
        nonlocal out
        assert old in out, old
        out = out.replace(old, new)

    sub("<!-- 5-TAB NAVIGATION BAR -->", whats_to_come() + "<!-- 5-TAB NAVIGATION BAR -->")
    sub("Louie", "Lewis")
    sub("Interactive Conversation Transcript", "Sample transcript (made up for this demo)")
    sub(">Full Audio Log<", ">Sample lesson<")
    sub("LESSON_CONFIG.studentName;\n      document.getElementById('opt-student-speaker').textContent = `${LESSON_CONFIG.studentName}'s Turns Only`", f"'{STUDENT}';\n      document.getElementById('opt-student-speaker').textContent = 'Student only'")
    sub("Expressions You Used Naturally & Accurately Today", "What the Sample Student Did Well")
    sub("B2–C2 words, UK audio & translations", "Natural phrases, UK audio & Chinese")
    sub("All Levels (B2–C2)", "All Levels"); sub('              <option value="C2">C2 Mastery</option>\n', "")
    sub("Match the Word to Our Conversation", "What Do They Really Mean?")
    # survive a blocked CDN
    out = out.replace("if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();", "lucide.createIcons();")
    out = out.replace("lucide.createIcons();", "if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();")
    out = out.replace("      initVocabTooltips();\n", "      if (typeof tippy === 'function') initVocabTooltips();\n")

    low = out.lower()
    for private in ("placement test", "new york", "simply agreeing", "louie"):
        assert private not in low, private
    assert "{{" not in data and "â€" not in out and "</html>" in out
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print(f"OK: {len(turns)} turns, {len(db)} phrases, {len(asr)} fixes, {len(out)} bytes")


if __name__ == "__main__":
    build()
