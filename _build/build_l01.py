"""Builds Yung Le's lesson 1 page (index.html) from the shared Sanctuary template.

Run: python -I _build/build_l01.py
Parts of the conversation are left out on purpose; "[…]" marks them. This repo is public.
VOCAB uses the same layout as build_demo.py, so build_practice.py can read it.
"""
import html as H, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ME = "Yung Le"

# key, word, ipa, pos, level, definition, simplified, traditional, patterns
VOCAB = [
 ("vernacular","vernacular","/vəˈnæk.jə.lə/","noun","C2","The words people really use when they speak, not only the words they know.","日常用语","日常用語",["vernacular"]),
 ("obtainable","obtainable","/əbˈteɪ.nə.bəl/","adjective","C1","Possible to get or reach.","可以达到的","可以達到的",["obtainable"]),
 ("articulation","articulation","/ɑːˌtɪk.jəˈleɪ.ʃən/","noun","C1","How clearly you say your words.","口齿清晰度","口齒清晰度",["articulation"]),
 ("competent","competent","/ˈkɒm.pɪ.tənt/","adjective","B2","Able to do a job well, so people can trust you.","能干的，称职的","能幹的，稱職的",["competent"]),
 ("restoration","restoration","/ˌres.təˈreɪ.ʃən/","noun","C1","Repairing something old so it looks as it did before.","修复","修復",["restoration"]),
 ("adaptive-reuse","adaptive reuse","/əˌdæp.tɪv ˌriːˈjuːs/","noun (architecture)","C1","Giving an old building a new use instead of knocking it down.","建筑再利用","建築再利用",["adaptive reuse"]),
 ("tear-down","tear down","/ˌteə ˈdaʊn/","phrasal verb","B2","To destroy a building on purpose.","拆除","拆除",["tear down"]),
 ("dry-dock","dry dock","/ˈdraɪ dɒk/","noun","C1","A place where the water is taken out so ships can be built or repaired.","干船坞","乾船塢",["dry dock"]),
 ("wharf","wharf","/wɔːf/","noun","C1","A structure beside a river or the sea where boats load and unload.","码头","碼頭",["wharf"]),
 ("refurbish","refurbish","/ˌriːˈfɜː.bɪʃ/","verb","C1","To repair and improve a building.","翻新","翻新",["refurbishing"]),
 ("adjacent","adjacent to","/əˈdʒeɪ.sənt tuː/","adjective","C1","Right next to something. “The café is adjacent to the station.”","邻近的","鄰近的",["adjacent"]),
 ("facade","facade","/fəˈsɑːd/","noun","C1","The front or outside face of a building.","建筑外墙，立面","建築外牆，立面",["facade"]),
 ("blast-resistant","blast-resistant","/ˈblɑːst rɪˌzɪs.tənt/","adjective","C1","Strong enough to survive an explosion.","防爆的","防爆的",["blast-resistant"]),
 ("dominating-presence","a dominating presence","/ə ˈdɒm.ɪ.neɪ.tɪŋ ˌprez.əns/","phrase","C1","When someone or something feels powerful and takes over the space.","强大的气场","強大的氣場",["dominating presence"]),
 ("authoritative","authoritative","/ɔːˈθɒr.ɪ.tə.tɪv/","adjective","C1","Showing that you are in control and expect respect.","有权威的","有權威的",["authoritative"]),
 ("observant","observant","/əbˈzɜː.vənt/","adjective","C1","Good at noticing things.","观察力强的","觀察力強的",["observant"]),
 ("shortcomings","shortcomings","/ˈʃɔːtˌkʌm.ɪŋz/","noun (plural)","C1","Small faults or weak points.","缺点，不足","缺點，不足",["shortcomings"]),
 ("allegiance","allegiance","/əˈliː.dʒəns/","noun","C2","Loyalty to one group, party or country.","忠诚","忠誠",["allegiance"]),
 ("dissect","dissect","/daɪˈsekt/","verb","C1","To study an idea carefully, piece by piece.","仔细剖析","仔細剖析",["dissecting"]),
 ("wit","wit","/wɪt/","noun","C1","The skill of being funny in a clever, quick way. Adjective: witty.","机智，风趣","機智，風趣",["wit"]),
 ("highbrow","highbrow","/ˈhaɪ.braʊ/","adjective","C2","For people who like serious, intellectual things.","高雅的，知识分子的","高雅的，知識分子的",["highbrow"]),
 ("outrageous","outrageous","/ˌaʊtˈreɪ.dʒəs/","adjective","C1","Shocking, often in a funny way.","夸张离谱的","誇張離譜的",["outrageous"]),
 ("flesh-out","flesh out","/ˌfleʃ ˈaʊt/","phrasal verb","C1","To add more detail to an idea or a conversation.","充实，使更具体","充實，使更具體",["flesh out"]),
]

L = "Lewis"
# (time, speaker, text). {{right|wrong}} = a note-taker mistake we fixed
CHAPTERS = [
 ("Chapter I • Hello from Philadelphia", [
  ("04:33",L,"Hey, hello. My name is {{Lewis|Bruce}}."),
  ("04:36",ME,"Hi, Lewis."),
  ("04:40",L,"I just want to make sure I'm saying your name correctly. Did you say Yung Le?"),
  ("04:46",ME,"Yeah, Yung Le. But usually my friends call me just Yung, so it's easier to understand. Thank you."),
  ("04:53",L,"Thank you. And how are you doing today?"),
  ("04:56",ME,"Great. Today I went to this DOT service for a driver license exchange in Philadelphia, to have my license exchanged."),
  ("05:26",L,"Wow. Well, amazing. And I'd love to know more, because you just said you're in Philadelphia. Is that correct?"),
  ("05:35",ME,"Yeah, I am currently studying at Penn, the University of Pennsylvania. […] I'm a non-native English speaker. I might be able to get into a lecture, or understand most of the content in class. However, whenever I'm trying to talk to someone, sometimes I feel like my vocab is really not enough. I can only use simple vocabulary, and sometimes my {{grammar|grandma}} went wrong. […] So I just wish that I could be able to understanding more of the vocabulary and make me more comfortable. […]"),
  ("07:17",L,"Fantastic to hear. Thank you very much for sharing. I think this is a great goal, and we can definitely achieve it. The most important thing first: I need to show you how we take notes, so you don't have to worry about notes. And what do you study?"),
  ("07:52",ME,"I started in architecture design."),
  ("07:57",L,"Absolutely amazing. I used to have a company in England, and my business was historic restoration."),
  ("08:17",ME,"I see."),
  ("08:18",L,"So I would rebuild historic buildings. Do you know {{wattle and daub|Waddle and D'Or}}?"),
  ("08:30",ME,"Wattle and daub?"),
  ("08:31",L,"It's okay, it's a very English material, with horsehair in it. About 600 years ago, buildings in England were made with it. We'll come to that later. I love architecture.")]),
 ("Chapter II • How Our Lessons Work", [
  ("08:31",L,"Let me show you the notes. At the end of every day that you have a lesson with me, you get the transcription. As we come down the page, you can see who says what, by the minute and by the second, so you can increase your vocabulary, or your vernacular. Vocabulary is the words you know. Vernacular is the words you actually use, and that's what we're interested in. When you look back at the lesson, you can hover your mouse or click on the words, and it tells you the level, the translation and so on. So when we're having our session, we can just talk."),
  ("10:20",L,"There are a few extra features, which I'm sure you'll discover. If you need daily reminders, I'll give you an app. And you have your own URL, so you always have the most up-to-date page. Do you have any questions about that at all?"),
  ("11:30",ME,"I think currently it looks fantastic, very efficient for me."),
  ("11:34",L,"Good. You want to increase your confidence, and this is a very obtainable goal. And I have to say, your articulation is fantastic. You speak very clearly. In about eight sessions, and I think much less for yourself, you will notice you start to speak even faster."),
  ("12:20",L,"We will talk about many things, because this is the practice room: hobbies, interests, work, studying. This is the place you can make mistakes and we can explore the conversation. Your native language is Mandarin, is that correct?"),
  ("13:04",ME,"Yes, I speak Mandarin."),
  ("13:13",L,"Lovely. Last Wednesday I was just in China. You have all these years of practising conversations in your own language, but you don't have that as much in English. That's what this is for.")]),
 ("Chapter III • One Sketch a Day", [
  ("13:30",L,"I would love to know: what is the most useful thing you bought this year that's under $30?"),
  ("13:46",ME,"Once, when I visited Boston with my friend, they had a street selling those kind of artist tools. I found this book called One Sketch Per Day. It has like a hundred pages that you are able to sketch on, and you just have to keep doing it every day. And then eventually you finish the book, and it's kind of meaningful. It's one of the moments when I restarted to work on sketching more, and I can really see myself improve every day, and I feel more confident. It's a hobby that I {{love|live}} to do, and I can show everyone: this is my sketchbook. So yeah, I think it has to be that one."),
  ("14:54",L,"You know what, I love architects, because architects are very competent. Competent means they are professional and trustworthy, because it takes a lot to become an architect. There's a lot of risk if you make a mistake with your client's work. The beautiful thing about architects is their artistic side. So I would love to know, what kind of architecture would you like to go into?")]),
 ("Chapter IV • New Life for Old Buildings", [
  ("16:04",ME,"There's one thing called {{adaptive reuse|adapt reuse}}. Basically, there are buildings that are about to be either tear down or rebuild. We take some of the old infrastructure and then rebuild it into another form, but keeping some of the contents of the past. For example, one of my last semester's projects is a ship building factory. I kind of forgot what's the name of it. {{Dry dock|Dry dog}}. I don't know if you know dry dock?"),
  ("16:52",L,"Yes."),
  ("16:54",ME,"It's like a weird shape building, and we are redesigning the form into a marine museum. So kind of shifting something into the other scene, but trying to make historical content."),
  ("17:17",L,"So you're designing it into a marine museum, is that correct?"),
  ("17:24",ME,"Yeah, a marine museum."),
  ("17:29",L,"Do you know what a {{wharf|ward}} is? A wharf is like a building or a structure on the side of a river, that used to be a factory. I thought you might want to know that word, because if you're refurbishing a dry dock, you might come across it."),
  ("18:17",ME,"Just like the one in London with Apple?"),
  ("18:31",L,"You're absolutely right. {{Battersea|to see}} Power Station."),
  ("18:35",ME,"Yeah, Battersea Power Station.")]),
 ("Chapter V • Three Days in London", [
  ("18:41",L,"That's where I used to live in London."),
  ("18:44",ME,"I just visited London this… sorry, October."),
  ("18:50",L,"Wow. Well, how did you find it?"),
  ("18:55",ME,"It was only a three day trip, kind of surrounding everywhere. […] We just go over the city. Actually, that's the first time I took the… whether it's like a ship or the boat, in the river of London, and we were viewing all the projects and the city. And I felt like everything is kind of fantastic, because the cleanliness of the streets and the buildings is very different. I don't know how to explain it, but it's very Europe style. I just came back from Barcelona recently too, so I feel like they're quite similar."),
  ("19:49",L,"Interesting. I lived for seven years just behind Battersea Power Station and watched the whole thing be built. An absolutely amazing experience. We love to take trips down the {{Thames|tent}}, just like you did. What were your favourite buildings?"),
  ("20:34",ME,"There are quite a lot that we saw. But probably the one that stays most in my mind is… there's one like a sky lounge."),
  ("20:56",L,"The {{Shard|Shod}}?"),
  ("21:00",ME,"Like a weird shape in London. Let me find it. It's next to the Shard, but it's more like a curvy shape building. I kind of forgot the name."),
  ("21:37",L,"Yeah, we call it the Walkie-Talkie."),
  ("21:48",ME,"Walkie-talkie, exactly. Just like a huge telephone. But I don't actually know what's the name of it."),
  ("22:07",L,"The {{Fenchurch|Then church}} Building. Did you get to see the American Embassy?"),
  ("22:22",ME,"Probably I saw it, but I don't remember the name."),
  ("22:27",L,"It's a little bit hidden, out of the way. It's near Battersea Power Station, in an area called Nine Elms."),
  ("22:40",ME,"Embassy. How do you spell embassy?"),
  ("22:42",L,"E-M-B-A-S-S-Y."),
  ("22:50",ME,"Is it the one designed by {{KieranTimberlake|Karen Timberlake}}? He's teaching us next semester, the designer of the US Embassy."),
  ("23:31",L,"Wow, amazing. What are you going to ask him about it? How did you feel about the building?"),
  ("23:39",ME,"Well, it definitely doesn't look like is when I saw it, because when I travelled past it, it was at night. And during the night there are quite a lot of different colors on the facade, so it's more like a {{rainbow|Rambo}}. So I never saw it clearly."),
  ("24:16",L,"[…] adjacent to the embassy. […] It was fantastic to look at the building at night, in Nine Elms. Absolutely lovely."),
  ("24:43",ME,"I'm {{seeing|selling}} pictures right now. It has a simple structure, but the thing that's doing the work is its facade, right? I'm wondering if the facade can be transformed over time, or not?"),
  ("25:10",L,"I believe the use of the facade is special. Let's check. So it's blast-resistant. Cool. It has solar control, thermal insulation and bird safety. I think it was the solar part of it that I remember the most.")]),
 ("Chapter VI • How Does a Building Make You Feel?", [
  ("26:23",L,"The Museum of Terror in central Berlin is a very interesting building too. The outside looks quite horrible, but the building allows air to travel through it. It's quite unique. Once you're inside, they're not trying to scare you. What does it remind you of when you look at this building?"),
  ("28:30",ME,"Well, I believe it's more like a ruin, or more like a jail or something. I know a lot of buildings in Berlin are from after the Nazi era. Sometimes they want to bring up those historical pain of what's before, and so some of them decided to keep what it used to be like. […] It's old, ruined, very straightforward. How do you explain that, when people are very serious?"),
  ("29:31",L,"When people are serious, in this regard, they're respectful."),
  ("29:45",ME,"Not more like respect, but more like when you see an angry police, they are very…"),
  ("29:51",L,"Strict, professional…"),
  ("29:56",ME,"Yes. Kind of scary."),
  ("29:58",L,"If you're talking about scary, we would say they have a dominating presence, a strong, authoritative presence."),
  ("30:20",ME,"They're very authoritative."),
  ("30:25",L,"But inside, it's quite open, and it's like a place of learning. I think it's quite smart to remove the fear. It's trying to say: let's learn about the past together. Yes, this is horrible, but let's learn from this mistake and build a new world. That's how I felt when I was in there."),
  ("30:55",L,"I do have to ask, it's Christmas time. Is your family in America?"),
  ("31:21",ME,"No, they are in Taiwan. […]"),
  ("34:15",L,"[…] If you don't understand something, embrace the situation. It's a natural thing. You learned English in Taiwan, you improved when you went to college, and it will be the same here. Just be observant. Be aware that it's happening. Even if it feels embarrassing, this is the way you actually learn, and every time it happens you get a little bit better. […]")]),
 ("Chapter VII • Films, Flights and New Year", [
  ("39:49",L,"I have to ask, because you brought up some movie references. Have you seen {{Dune 3|Doom 3}}?"),
  ("40:14",ME,"I haven't seen Dune 3, but Dune 1 and 2, I watched them and kind of understand what's the novel."),
  ("40:30",L,"Are you planning to go to the cinema to see it?"),
  ("40:37",ME,"I think I will go to cinema, maybe today or tomorrow."),
  ("40:40",L,"I went and saw Dune last week. The Dune movies have their shortcomings, but they're great, right? Again, the architecture in Dune, the set design, is amazing. But what's the best movie you've seen this year?"),
  ("41:05",ME,"This year I only saw like two movies. One is The Odyssey, and Spider-Man. And {{Project Hail Mary|Target Hail Mary}}, with Ryan Gosling. That's a really good one."),
  ("41:31",L,"Yeah, it was pretty fun and humorous. I think Ryan Gosling's doing well at the moment. What are you going to be doing for New Year's Eve?"),
  ("41:51",ME,"I might go back to Taiwan. […]"),
  ("42:27",L,"And so what are your plans for tomorrow?"),
  ("42:35",ME,"{{Tomorrow|Monro}}… Probably I will check out if they have a movie slot for me. But I started to organize some of the photos from Barcelona, and the receipts. But mostly housework. […]"),
  ("43:14",L,"It's a long flight to Taiwan."),
  ("43:15",ME,"Yeah, that's what international students do. They always travel quite a while."),
  ("43:22",L,"When I first came to Asia, I had to fly from JFK to Vietnam."),
  ("43:42",ME,"An {{18 or 19 hour|$18 or $19}} flight, right?"),
  ("43:47",L,"It was okay. I fly well. Do you fly well?"),
  ("43:53",ME,"Depends on which airline. If I want to save my budget, maybe United Airlines, but I never took like an airplane that's 18 hours with United. Usually I take the ones from Taiwan, since they have larger space and it's less crowded, so you can kind of walk around. And the {{service is|servers are}} a little bit nicer. […]")]),
 ("Chapter VIII • What to Watch and Listen To", [
  ("46:43",L,"I think this is going to work well for you, to build your confidence. Do you have any questions at all?"),
  ("46:51",ME,"Not that much of a question. Maybe, what do you suggest for after class practice, like a podcast channel?"),
  ("47:06",L,"Yes, let's do that. Number one, have you heard of the podcast {{Triggernometry|Trigonometry}}?"),
  ("47:18",ME,"No."),
  ("47:18",L,"Okay, so I'll send you the link now. It's a British podcast by two British comedians. They're not on the left or the right. They don't have an allegiance to any party. They interview politicians, and interesting people who've done amazing feats. In this new episode, the guest was in the SAS. He was in Africa, helping to train local soldiers, when a hotel was attacked by terrorists. He went in by himself, and he saved hundreds of people."),
  ("48:50",L,"I definitely recommend it. The words they use are very accurate, and it's great at dissecting and exploring an idea. And what kind of TV programmes are you into?"),
  ("49:46",ME,"Well, currently I'm watching HBO, since Harry Potter is on there. Well, Netflix mostly. But yeah, I rarely watch too much of like program show."),
  ("50:09",L,"Have you ever seen {{Curb Your Enthusiasm|curfew}}?"),
  ("50:16",ME,"No."),
  ("50:17",L,"It's huge in America. Have you ever heard of Seinfeld?"),
  ("50:29",ME,"No."),
  ("50:30",L,"Seinfeld is one of the most famous American TV shows. Curb Your Enthusiasm is a comedy about the man who created Seinfeld, Larry David. Americans love Larry David, because he has a wit. Do you know what wit is?"),
  ("51:07",ME,"I've heard it before, but I forgot."),
  ("51:11",L,"Wit is being funny, but smart. When someone's witty, they're not goofy, they're not like a clown. To be witty, you have to be observant and fast. Larry David is annoying, but he looks at things. It's a good place to understand American wit, and it's on HBO as well. Now, if you want to be British witty, there's no better place than Frasier. Frasier is a psychiatrist in Seattle, and it's very highbrow. Highbrow means for the intellects, even though it's for everybody, because it's a TV show. It's English humour packaged in American humour."),
  ("53:20",L,"It's always good to put them on in the background, just to hear what's happening. Curb Your Enthusiasm is more outrageous. Frasier is more about the problems at dinner, the social implications."),
  ("53:50",L,"I give a bit of structure to the lesson, but it's important that we see where the conversation goes, like we are now, and we {{flesh out|flush out}} the conversation. If we need to give you extra practice or some exercises, we'll discover that together as we go. It was lovely meeting you today. I hope you have a fantastic and lucky New Year. Enjoy the rest of your evening."),
  ("54:57",ME,"Yeah, you too. Happy New Year. Thank you. Take care.")]),
]

STRENGTHS = [
 ("13:46","“I can really see myself improve every day.”","A small story with a clear ending. It made the sketchbook sound special."),
 ("16:04","“Keeping some of the contents of the past.”","You explained a difficult idea from your work in simple words."),
 ("18:55","“The cleanliness of the streets and the buildings is very different.”","“Cleanliness” is a precise and natural noun."),
 ("22:40","“Embassy. How do you spell embassy?”","You stopped and asked straight away. Do this in every conversation."),
 ("24:43","“The thing that's doing the work is its facade, right?”","A real opinion, and “right?” invites the other person to answer."),
 ("30:20","“They're very authoritative.”","You heard a new word and used it seconds later."),
]
POLISHES = [
 ("05:35","Could or be able to","I just wish that I could be able to understanding more of the vocabulary.","I just wish I could understand more vocabulary.","“Could” already means “be able to”, so you only need one."),
 ("16:54","Describing a shape","It's like a weird shape building.","It's an unusually shaped building.","Use “shaped” before a noun: a curved building, an L-shaped room."),
 ("18:44","Finished time","I just visited London this… October.","I visited London in October.","With a finished time such as “in October”, use the simple past without “just”."),
 ("18:55","Seeing a city","Kind of surrounding everywhere.","We went all over the city.","“Surround” means to be on every side of something."),
 ("18:55","The first time","That's the first time I took the boat.","That was the first time I'd taken a boat there.","The trip is finished, so start with “that was”."),
 ("23:39","Comparing then and now","It definitely doesn't look like is when I saw it.","It definitely didn't look like this when I saw it.","You are talking about that night, so use “didn't”."),
 ("29:45","A word for “kind of scary”","When you see an angry police, they are very… kind of scary.","An angry police officer can be quite intimidating.","“Intimidating” is the word you were looking for. One person is “a police officer”."),
 ("43:53","Your life until now","I never took like an airplane that's 18 hours.","I've never taken an 18-hour flight.","For experience up to now, use “I've never” + taken, seen, been."),
 ("49:46","Talking about TV","I rarely watch too much of like program show.","I don't watch many TV shows.","Say “TV shows” or “series”. “Many” works with things you can count."),
]
ASR_NOTES = {
 "Lewis":"Your teacher's name!","grammar":"The note-taker heard your grandmother!",
 "wattle and daub":"An old English way to build walls: woven sticks covered with mud, clay and straw or hair.",
 "love":"A short sound and a long difference.","Dry dock":"The place where ships are built and repaired.",
 "wharf":"It sounds like “worf”.","Battersea":"Say it “BAT-uh-see”.","Thames":"The river in London. Say it “temz”.",
 "adaptive reuse":"The name for giving old buildings a new use.",
 "Shard":"London's tallest building.","Fenchurch":"The Walkie-Talkie's real name is 20 Fenchurch Street.",
 "KieranTimberlake":"The Philadelphia firm that designed the US Embassy in London.","rainbow":"Many colours, no action hero.",
 "seeing":"You were looking at photos of the embassy.","Dune 3":"The film with the desert planet.",
 "Project Hail Mary":"The space film with Ryan Gosling.","Tomorrow":"You were starting to answer the question about tomorrow.",
 "18 or 19 hour":"Hours, not dollars. That would be a cheap flight!","service is":"The way the airline looks after you.",
 "Triggernometry":"A joke name: “trigger” + “trigonometry”.","Curb Your Enthusiasm":"The American comedy with Larry David.",
 "flesh out":"To add more detail to something.",
}
PLACES = [
 ("18:17 – 20:33","London","1. Battersea Power Station","An old power station, now shops, homes and Apple's London offices. It is a famous example of adaptive reuse. Which old building in Taiwan would you give a new life?","“If it were up to me, I'd turn it into…”"),
 ("20:34 – 22:21","London","2. The Walkie-Talkie","20 Fenchurch Street, the curvy tower with a sky garden at the top. Do you love it or hate it? Say why in three sentences.","“It's not to everyone's taste, but…”"),
 ("22:22 – 25:10","Nine Elms","3. The US Embassy","You saw its facade at night, and one of its designers may be your teacher next semester. What would you ask him?","“I was wondering why you decided to…”"),
 ("26:08 – 30:25","Berlin","4. The museum Lewis described","Its official name is the Topography of Terror. The outside feels heavy, the inside is open. Should a building like this make people uncomfortable?","“I see what they were going for, but…”"),
]
QUIZ = [
 ("1. “She has a dominating presence.” What is she like in a room?",["Shy and quiet","Powerful, and everyone notices her","Funny and relaxed"],1,"A dominating presence takes over the space."),
 ("2. What is the difference between funny and witty?",["Witty is funny in a clever, quick way","Witty means very loud","There is no difference"],0,"To be witty, you have to be observant and fast."),
 ("3. An old factory becomes a museum. What is this called?",["Tearing down","Adaptive reuse","A dry dock"],1,"The building stays and gets a new use."),
 ("4. Your friend says a film is “a bit highbrow”. What do they mean?",["It's for people who like serious, intellectual things","It's a cheap film","It's a horror film"],0,"It can also be a gentle way to say it was not much fun."),
 ("5. You don't catch a word. What sounds most natural?",["Smile and say yes","“Repeat.”","“Sorry, I didn't catch that. What was the last bit?”"],2,"You did this well with “How do you spell embassy?”"),
 ("6. “The film has its shortcomings, but I loved it.” Did they like it?",["No, not at all","Yes, even though it has some faults","They haven't seen it"],1,"This is a useful way to give a balanced opinion."),
]
FLASH = ["vernacular","competent","adaptive-reuse","wharf","facade","adjacent","dominating-presence","authoritative","observant","shortcomings","wit","highbrow","outrageous","flesh-out"]


def build():
    tpl = (HERE / "index_template.html").read_text(encoding="utf-8")
    db, turns, asr = {}, [], []
    for c, (title, lines) in enumerate(CHAPTERS, 1):
        for i, (time, spk, txt) in enumerate(lines):
            tid = f"turn-{len(turns) + 1}"
            plain = re.sub(r"\{\{(.+?)\|.+?\}\}", r"\1", txt)
            h = H.escape(txt, quote=False)
            for key, word, ipa, pos, lvl, d, sim, tra, pats in VOCAB:
                if key in db:
                    continue
                m = next((m for p in pats if (m := re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", h))), None)
                if m:
                    h = h[:m.start()] + f'<span class="vocab-mark" data-vkey="{key}" onclick="inspectVocab(\'{key}\')">{m.group(0)}</span>' + h[m.end():]
                    q = next(s for s in re.split(r"(?<=[.?!]) ", plain) if m.group(0) in s)
                    db[key] = dict(word=word, ipa=ipa, pos=pos, level=lvl, time=time, turnId=tid, cat="lesson-1",
                                   quote=f"{spk} ({time}): {q}", l1=tra, **{"def": d})

            def pill(m):
                right = re.sub(r"<[^>]+>", "", m.group(1))
                asr.append(dict(time=time, speaker=spk, wrong=m.group(2), right=right, note=ASR_NOTES[right]))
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
    cfg = dict(studentName=ME, lessonNumber="01", lessonDate="30 December 2026", lessonSubtitle="Architecture, London & Wit",
               l1FlagAndLabel="中文:",
               heroHeadingHtml='Your First Lesson: <span class="text-autumn-700 italic font-semibold">Buildings, Films and Wit</span>',
               heroIntroText="This is our real conversation, tidied up, with timestamps. Hover over (or tap) a highlighted word to see its meaning, level and Chinese translation. Tab 3 shows how to make nine of your own sentences sound more natural. “[…]” means a part of our chat is left out.",
               defaultSpotlightKey="wit")
    data = "\n\n    ".join([
        f"const LESSON_CONFIG = {J(cfg)};", f"const VOCAB_DB = {J(db)};", f"const TRANSCRIPT_TURNS = {J(turns)};",
        f"const STUDENT_STRENGTHS = {J(pack(('time','phrase','note'), STRENGTHS))};",
        f"const GENTLE_POLISHES = {J(pack(('time','topic','said','natural','why'), POLISHES))};",
        f"const ASR_FIXES = {J(asr)};",
        f"const CULTURAL_PLACES = {J(pack(('meta','badge','title','desc','quote'), PLACES))};",
        f"const FLASHCARD_KEYS = {J(FLASH)};",
        f"const QUIZ_QUESTIONS = {J(pack(('q','options','correct','explain'), QUIZ))};", ""])
    a = tpl.index("const LESSON_CONFIG = {")
    b = tpl.index("// =========================================================================\n    // CORE APPLICATION ENGINE")
    out = tpl[:a] + data + "\n    " + tpl[b:]

    def sub(old, new):
        nonlocal out
        assert old in out, old
        out = out.replace(old, new)

    sub("Louie", "Lewis")
    sub(">Full Audio Log<", ">Lesson 1<")
    sub("B2–C2 words, UK audio & translations", "B2–C2 words, UK audio & Chinese")
    sub("Expressions You Used Naturally & Accurately Today", "What You Did Well Today")
    out = out.replace("lucide.createIcons();", "if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();")
    out = out.replace("if (typeof lucide !== 'undefined' && lucide.createIcons) if (typeof lucide !== 'undefined' && lucide.createIcons)", "if (typeof lucide !== 'undefined' && lucide.createIcons)")
    out = out.replace("      initVocabTooltips();\n", "      if (typeof tippy === 'function') initVocabTooltips();\n")

    assert "{{" not in data and "â€" not in out and "</html>" in out
    (ROOT / "index.html").write_text(out, encoding="utf-8", newline="\n")
    print(f"OK: {len(turns)} turns, {len(db)} phrases, {len(asr)} fixes, {len(out)} bytes")


if __name__ == "__main__":
    build()
