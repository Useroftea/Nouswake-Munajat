# Qur'anic duas. The Arabic is NOT written here: `ref`, first words and last words
# tell build.py which part of the verse to copy out of the Qur'an text.
# Q(id, ref, first words, last words, group, person, categories, title ta, title en, meaning ta, meaning en, note ta, note en)
R=[]
def Q(id,ref,a,b,who,person,cats,tt,te,ta,en,nt='',ne='',rep=0):
    R.append(dict(id=id,kind='quran',ref=ref,a=a,b=b,who=who.split(),person=person,cats=cats.split(),tt=tt,te=te,ta=ta,en=en,nt=nt,ne=ne,rep=rep))

Q('fatiha','1:1-7','بسم الله','ولا الضالين','quran','believers','prayer guidance sick all','அல்ஃபாத்திஹா','Al-Fatihah',
'அளவற்ற அருளாளனும் நிகரற்ற அன்புடையோனுமாகிய அல்லாஹ்வின் பெயரால். எல்லாப் புகழும் அகிலங்களின் இறைவனான அல்லாஹ்வுக்கே. அவன் அளவற்ற அருளாளன், நிகரற்ற அன்புடையோன். தீர்ப்பு நாளின் அதிபதி. உன்னையே நாங்கள் வணங்குகிறோம்; உன்னிடமே உதவி தேடுகிறோம். எங்களுக்கு நேரான வழியைக் காட்டுவாயாக! நீ அருள் புரிந்தவர்களின் வழியை; உன் கோபத்திற்கு ஆளானவர்களின் வழியையோ, வழி தவறியவர்களின் வழியையோ அல்ல.',
'In the name of Allah, the Most Merciful, the Giver of Mercy. All praise is for Allah, Lord of all worlds, the Most Merciful, the Giver of Mercy, Master of the Day of Judgement. You alone we worship and You alone we ask for help. Guide us along the straight path: the path of those You have blessed, not of those who earned anger, nor of those who went astray.',
'நோயாளிக்கு ஓதிப் பார்க்கவும் நபித்தோழர்கள் இதைப் பயன்படுத்தினார்கள் (புகாரீ 5736).','The Companions also recited it over a sick person (Bukhari 5736).')
Q('adam','7:23','ربنا ظلمنا','من الخاسرين','anbiya nisa','adam_hawwa','repent','ஆதம், ஹவ்வா (அலை) கேட்ட மன்னிப்பு','The plea of Adam and Hawwa',
'எங்கள் இறைவா! எங்களுக்கு நாங்களே அநீதி இழைத்துக்கொண்டோம். நீ எங்களை மன்னித்து எங்களுக்கு அருள் புரியாவிட்டால் நிச்சயமாக நாங்கள் நஷ்டமடைந்தவர்களாகி விடுவோம்.',
'Our Lord, we have wronged ourselves. If You do not forgive us and have mercy on us, we will surely be among the losers.',
'மனித குலத்தின் முதல் பாவமன்னிப்புப் பிரார்த்தனை.','The first repentance ever made by human beings.')
Q('nuh_forgive','71:28','رب اغفر لي ولوالدي','والمومنات','anbiya','nuh','parents repent home','பெற்றோருக்கும் முஃமின்களுக்கும் மன்னிப்பு','Forgiveness for parents and all believers',
'என் இறைவா! என்னையும், என் பெற்றோரையும், என் வீட்டில் முஃமினாக நுழைந்தவரையும், முஃமினான ஆண்களையும் பெண்களையும் மன்னிப்பாயாக!',
'My Lord, forgive me, my parents, whoever enters my home as a believer, and all believing men and women.')
Q('nuh_land','23:29','رب انزلني','المنزلين','anbiya','nuh','travel home','பரக்கத்தான இடத்தில் தங்க','For a blessed place to stay',
'என் இறைவா! பரக்கத் நிறைந்த இடத்தில் என்னை இறக்கி வைப்பாயாக! இறக்கி வைப்பவர்களில் நீயே மிகச் சிறந்தவன்.',
'My Lord, let me land at a blessed place. You are the best of those who bring people to rest.')
Q('nuh_over','54:10','اني مغلوب','فانتصر','anbiya','nuh','hardship oppression lonely','நான் தோற்றுப் போனேன், உதவி செய்','I am overpowered, so help',
'(இறைவா!) நிச்சயமாக நான் தோற்கடிக்கப்பட்டவன்; எனவே நீ உதவி செய்வாயாக!','(My Lord,) I am overpowered, so help me.')
Q('nuh_ship','11:41','بسم الله مجراها','رحيم','anbiya','nuh','travel','கப்பல், வாகனம் புறப்படும்போது','When a vessel sets off',
'இது ஓடுவதும் நிற்பதும் அல்லாஹ்வின் பெயராலேயே. நிச்சயமாக என் இறைவன் மிக்க மன்னிப்பவன், நிகரற்ற அன்புடையோன்.',
'In the name of Allah it sails and it anchors. My Lord is truly Most Forgiving, Most Merciful.')
Q('nuh_ask','11:47','رب اني اعوذ بك ان اسالك','من الخاسرين','anbiya','nuh','repent','அறியாமல் கேட்டதற்கு மன்னிப்பு','Forgiveness for asking without knowledge',
'என் இறைவா! எனக்கு அறிவில்லாத ஒன்றை உன்னிடம் கேட்பதை விட்டும் உன்னிடம் பாதுகாப்புத் தேடுகிறேன். நீ என்னை மன்னித்து எனக்கு அருள் புரியாவிட்டால் நான் நஷ்டமடைந்தவர்களில் ஆகிவிடுவேன்.',
'My Lord, I seek refuge in You from asking You for something I have no knowledge of. Unless You forgive me and have mercy on me, I will be among the losers.')
Q('ibr_accept','2:127','ربنا تقبل منا','العليم','anbiya','ibr_ismail','deeds hajj prayer','நற்செயல்கள் ஏற்கப்பட','For good deeds to be accepted',
'எங்கள் இறைவா! எங்களிடமிருந்து (இந்தப் பணியை) ஏற்றுக்கொள்வாயாக! நிச்சயமாக நீயே அனைத்தையும் கேட்பவன், நன்கறிந்தவன்.',
'Our Lord, accept this from us. You are the All-Hearing, the All-Knowing.',
'கஅபாவின் அடித்தளத்தை உயர்த்தியபோது இருவரும் கேட்ட துஆ.','They said this while raising the foundations of the Ka‘bah.')
Q('ibr_submit','2:128','ربنا واجعلنا','التواب الرحيم','anbiya','ibr_ismail','children guidance repent','நாமும் சந்ததியும் கீழ்ப்படிந்து வாழ','For us and our children to stay devoted',
'எங்கள் இறைவா! எங்கள் இருவரையும் உனக்குக் கீழ்ப்படிந்தவர்களாக ஆக்குவாயாக! எங்கள் சந்ததியிலிருந்தும் உனக்குக் கீழ்ப்படியும் ஒரு சமுதாயத்தை ஆக்குவாயாக! எங்கள் வணக்க வழிமுறைகளை எங்களுக்குக் காட்டுவாயாக! எங்கள் பாவமன்னிப்பை ஏற்பாயாக! நிச்சயமாக நீயே பாவமன்னிப்பை மிகவும் ஏற்பவன், நிகரற்ற அன்புடையோன்.',
'Our Lord, make us both devoted to You, and raise from our descendants a community devoted to You. Show us our rites and accept our repentance. You are the Ever-Accepting of repentance, the Most Merciful.')
Q('ibr_prayer','14:40','رب اجعلني مقيم','دعاء','anbiya','ibrahim','prayer children','தொழுகையை நிலைநாட்ட','To keep up the prayer',
'என் இறைவா! என்னையும் என் சந்ததியினரையும் தொழுகையை நிலைநிறுத்துபவர்களாக ஆக்குவாயாக! எங்கள் இறைவா! என் பிரார்த்தனையை ஏற்றுக்கொள்வாயாக!',
'My Lord, make me one who keeps up the prayer, and my descendants too. Our Lord, accept my prayer.')
Q('ibr_parents','14:41','ربنا اغفر لي','الحساب','anbiya','ibrahim','parents repent','பெற்றோருக்கு மன்னிப்பு','Forgiveness for me and my parents',
'எங்கள் இறைவா! கேள்வி கணக்கு நடைபெறும் நாளில் என்னையும், என் பெற்றோரையும், முஃமின்களையும் மன்னிப்பாயாக!',
'Our Lord, forgive me, my parents and the believers on the Day the reckoning takes place.')
Q('ibr_wisdom','26:83-85','رب هب لي حكما','جنه النعيم','anbiya','ibrahim','knowledge jannah goodend','ஞானமும் நற்பெயரும் சொர்க்கமும்','Wisdom, a good name and Paradise',
'என் இறைவா! எனக்கு ஞானத்தை வழங்குவாயாக! நல்லடியார்களுடன் என்னைச் சேர்ப்பாயாக! பின்வரும் மக்களிடம் எனக்கு நற்பெயரை ஏற்படுத்துவாயாக! பேரின்பம் நிறைந்த சொர்க்கத்தின் வாரிசுகளில் என்னையும் ஆக்குவாயாக!',
'My Lord, grant me wisdom and join me with the righteous. Give me a true and good name among later generations, and make me one of the heirs of the Garden of Bliss.')
Q('ibr_child','37:100','رب هب لي','الصالحين','anbiya','ibrahim','children','நல்ல குழந்தை கிடைக்க','For a righteous child',
'என் இறைவா! நல்லடியார்களில் ஒருவரை (குழந்தையாக) எனக்கு வழங்குவாயாக!','My Lord, grant me a child who will be among the righteous.')
Q('ibr_trust','60:4','ربنا عليك توكلنا','المصير','anbiya','ibrahim','trust','உன்னையே சார்ந்திருக்கிறோம்','We rely on You',
'எங்கள் இறைவா! உன்னையே நாங்கள் சார்ந்திருக்கிறோம்; உன் பக்கமே திரும்பினோம்; உன்னிடமே எங்கள் மீளுதலும் உள்ளது.',
'Our Lord, in You we trust, to You we turn, and to You is the final return.')
Q('ibr_test','60:5','ربنا لا تجعلنا فتنه','العزيز الحكيم','anbiya','ibrahim','oppression repent','சோதனையாக ஆக்கிவிடாதே','Do not make us a trial',
'எங்கள் இறைவா! நிராகரிப்போருக்கு எங்களை ஒரு சோதனையாக ஆக்கிவிடாதே! எங்கள் இறைவா! எங்களை மன்னிப்பாயாக! நிச்சயமாக நீயே யாவரையும் மிகைத்தவன், ஞானமிக்கவன்.',
'Our Lord, do not make us a trial for those who disbelieve, and forgive us, our Lord. You are the Almighty, the All-Wise.')
Q('hasbuna','3:173','حسبنا الله','الوكيل','anbiya nabi sahaba','ibr_muh','anxiety fear hardship trust oppression','அல்லாஹ்வே எங்களுக்குப் போதுமானவன்','Allah is enough for us',
'அல்லாஹ்வே எங்களுக்குப் போதுமானவன்; பொறுப்பேற்பவர்களில் அவனே மிகச் சிறந்தவன்.','Allah is enough for us, and He is the best One to rely on.',
'இப்ராஹீம் (அலை) நெருப்பில் எறியப்பட்டபோதும், எதிரிகள் திரண்டிருப்பதாகச் சொல்லப்பட்டபோது முஹம்மது (ஸல்) அவர்களும் இதைச் சொன்னார்கள் (புகாரீ 4563).',
'Ibrahim said it when he was thrown into the fire, and Muhammad (peace be upon them both) said it when told that an army had gathered (Bukhari 4563).')
Q('lut_family','26:169','رب نجني','يعملون','anbiya','lut','protection home','தீய சூழலிலிருந்து குடும்பத்தைக் காக்க','Save me and my family from evil around us',
'என் இறைவா! இவர்கள் செய்யும் (தீய) செயல்களிலிருந்து என்னையும் என் குடும்பத்தினரையும் காப்பாற்றுவாயாக!','My Lord, save me and my family from what they do.')
Q('yusuf','12:101','فاطر السماوات','بالصالحين','anbiya','yusuf','goodend gratitude','முஸ்லிமாக மரணிக்க','To die as a Muslim',
'வானங்களையும் பூமியையும் படைத்தவனே! இவ்வுலகிலும் மறுமையிலும் நீயே என் பாதுகாவலன். என்னை முஸ்லிமாக மரணிக்கச் செய்வாயாக! நல்லடியார்களுடன் என்னைச் சேர்ப்பாயாக!',
'Creator of the heavens and the earth, You are my Protector in this world and the next. Let me die as a Muslim and join me with the righteous.')
Q('yaqub_grief','12:86','انما اشكو','الي الله','anbiya','yaqub','sadness lonely loss','என் துக்கத்தை அல்லாஹ்விடமே முறையிடுகிறேன்','I take my grief only to Allah',
'என் வேதனையையும் என் துக்கத்தையும் அல்லாஹ்விடமே முறையிடுகிறேன்.','I complain of my anguish and my sorrow only to Allah.',
'மகன் யூசுஃபைப் பிரிந்து வாடியபோது யஃகூப் (அலை) சொன்ன வார்த்தைகள்.','Yaqub said this while grieving for his lost son Yusuf.')
Q('yaqub_guard','12:64','فالله خير','الراحمين','anbiya','yaqub','children protection travel','பிள்ளைகளை அல்லாஹ்விடம் ஒப்படைக்க','Trusting Allah to guard your children',
'அல்லாஹ்வே மிகச் சிறந்த பாதுகாவலன்; அவனே கருணையாளர்களில் எல்லாம் மிகப்பெரும் கருணையாளன்.','Allah is the best Guardian, and He is the Most Merciful of the merciful.')
Q('shuayb_judge','7:89','ربنا افتح','الفاتحين','anbiya','shuayb','oppression decision','நியாயமான தீர்ப்பு கிடைக்க','For a just decision between people',
'எங்கள் இறைவா! எங்களுக்கும் எங்கள் சமூகத்தாருக்கும் இடையில் உண்மையைக் கொண்டு தீர்ப்பளிப்பாயாக! தீர்ப்பளிப்பவர்களில் நீயே மிகச் சிறந்தவன்.',
'Our Lord, judge between us and our people with truth. You are the best of judges.')
Q('shuayb_success','11:88','وما توفيقي','انيب','anbiya','shuayb','work trust','என் வெற்றி அல்லாஹ்வைக் கொண்டே','My success is only through Allah',
'அல்லாஹ்வின் உதவியைக் கொண்டே தவிர எனக்கு எந்த வெற்றியும் இல்லை. அவனையே நான் சார்ந்திருக்கிறேன்; அவனிடமே நான் மீளுகிறேன்.',
'My success comes only through Allah. In Him I trust and to Him I turn.')
Q('ayyub','21:83','اني مسني','الراحمين','anbiya','ayyub','sick pain hardship oldage patience','நோயில் அய்யூப் (அலை) கேட்ட துஆ','Ayyub in his illness',
'(என் இறைவா!) நிச்சயமாக என்னைத் துன்பம் தீண்டிவிட்டது; நீயோ கருணையாளர்களில் எல்லாம் மிகப்பெரும் கருணையாளன்.',
'(My Lord,) hardship has touched me, and You are the Most Merciful of the merciful.')
Q('yunus','21:87','لا اله الا انت','الظالمين','anbiya','yunus','anxiety sadness hardship repent','யூனுஸ் (அலை) மீன் வயிற்றில் கேட்ட துஆ','Yunus inside the whale',
'உன்னைத் தவிர வணக்கத்திற்குரியவன் வேறு யாருமில்லை. நீ தூய்மையானவன். நிச்சயமாக நான் அநியாயம் செய்தவர்களில் ஆகிவிட்டேன்.',
'There is no god but You. Glory be to You! I have truly been one of the wrongdoers.',
'“ஒரு முஸ்லிம் எதற்காக இதைக் கொண்டு பிரார்த்தித்தாலும் அல்லாஹ் பதிலளிக்காமல் இருப்பதில்லை” என்று நபி (ஸல்) கூறினார்கள் (திர்மிதீ 3505).',
'The Prophet (peace be upon him) said that no Muslim ever prays with it for anything without Allah answering him (Tirmidhi 3505).')
Q('musa_chest','20:25-28','رب اشرح','قولي','anbiya','musa','anxiety work knowledge fear','நெஞ்சம் விரிவடைய, காரியம் எளிதாக','For courage, ease and clear speech',
'என் இறைவா! என் நெஞ்சத்தை எனக்கு விரிவாக்குவாயாக! என் காரியத்தை எனக்கு எளிதாக்குவாயாக! என் நாவிலுள்ள முடிச்சை அவிழ்ப்பாயாக! என் பேச்சை அவர்கள் புரிந்துகொள்வார்கள்.',
'My Lord, open up my heart, make my task easy, and untie the knot in my tongue so that they understand my words.')
Q('musa_forgive','28:16','رب اني ظلمت','فاغفر لي','anbiya','musa','repent','எனக்கு நானே அநீதி இழைத்தேன்','I have wronged myself, so forgive me',
'என் இறைவா! எனக்கு நானே அநீதி இழைத்துக்கொண்டேன்; எனவே என்னை மன்னிப்பாயாக!','My Lord, I have wronged myself, so forgive me.')
Q('musa_save','28:21','رب نجني','الظالمين','anbiya','musa','fear oppression travel','அநியாயக்காரர்களிடமிருந்து காக்க','Save me from wrongdoers',
'என் இறைவா! அநியாயக்கார மக்களிடமிருந்து என்னைக் காப்பாற்றுவாயாக!','My Lord, save me from the wrongdoing people.')
Q('musa_good','28:24','رب اني لما','فقير','anbiya','musa','rizq lonely marriage work','எந்த நன்மையானாலும் எனக்குத் தேவை','In need of any good You send',
'என் இறைவா! நீ எனக்கு இறக்கியருளும் எந்த நன்மையின் பக்கமும் நான் தேவையுடையவனாக இருக்கிறேன்.','My Lord, I am in need of whatever good You send down to me.',
'வீடு, வேலை, உறவு எதுவும் இல்லாத நிலையில் மூஸா (அலை) கேட்ட துஆ.','Musa said this with no home, no work and no one beside him.')
Q('musa_brother','7:151','رب اغفر لي ولاخي','الراحمين','anbiya','musa','anger home repent','சகோதரனுக்கும் எனக்கும் மன்னிப்பு','Forgive me and my brother',
'என் இறைவா! என்னையும் என் சகோதரரையும் மன்னிப்பாயாக! எங்களை உன் அருளில் நுழையச் செய்வாயாக! நீயே கருணையாளர்களில் எல்லாம் மிகப்பெரும் கருணையாளன்.',
'My Lord, forgive me and my brother, and take us into Your mercy. You are the Most Merciful of the merciful.')
Q('sulayman','27:19','رب اوزعني','الصالحين','anbiya','sulayman','gratitude parents deeds','அருட்கொடைகளுக்கு நன்றி செலுத்த','To be thankful for blessings',
'என் இறைவா! நீ என் மீதும் என் பெற்றோர் மீதும் புரிந்த அருட்கொடைகளுக்கு நான் நன்றி செலுத்தவும், நீ பொருந்திக்கொள்ளும் நற்செயல்களைச் செய்யவும் எனக்கு அருள் புரிவாயாக! உன் அருளால் உன் நல்லடியார்களில் என்னையும் சேர்ப்பாயாக!',
'My Lord, inspire me to be thankful for the favours You have given me and my parents, and to do good that pleases You. By Your mercy, include me among Your righteous servants.')
Q('zak_child','3:38','رب هب لي','الدعاء','anbiya','zakariyya','children','தூய குழந்தைச் செல்வம் வேண்டி','For good and pure offspring',
'என் இறைவா! உன்னிடமிருந்து எனக்குத் தூய்மையான சந்ததியை வழங்குவாயாக! நிச்சயமாக நீ பிரார்த்தனையைக் கேட்பவன்.','My Lord, grant me from Yourself pure offspring. You truly hear every prayer.')
Q('zak_alone','21:89','رب لا تذرني','الوارثين','anbiya','zakariyya','lonely children oldage','என்னைத் தனியாக விட்டுவிடாதே','Do not leave me alone',
'என் இறைவா! என்னைத் தனியாக விட்டுவிடாதே! நீயே வாரிசுகளில் மிகச் சிறந்தவன்.','My Lord, do not leave me alone, though You are the best of inheritors.',
'முதுமையில் ஸகரிய்யா (அலை) கேட்ட துஆ; அல்லாஹ் அவருக்கு யஹ்யாவை (அலை) வழங்கினான்.','Zakariyya asked this in old age, and Allah gave him Yahya.')
Q('isa_table','5:114','اللهم ربنا','الرازقين','anbiya','isa','rizq food','ஈஸா (அலை) உணவுக்காகக் கேட்ட துஆ','Isa asking for provision',
'அல்லாஹ்வே! எங்கள் இறைவா! வானத்திலிருந்து எங்களுக்கு ஓர் உணவுத் தட்டை இறக்குவாயாக! அது எங்களுக்கும், எங்களில் முன்னோருக்கும் பின்னோருக்கும் ஒரு பெருநாளாகவும், உன்னிடமிருந்து ஓர் அத்தாட்சியாகவும் இருக்கட்டும். எங்களுக்கு உணவளிப்பாயாக! உணவளிப்பவர்களில் நீயே மிகச் சிறந்தவன்.',
'O Allah, our Lord, send down to us a table of food from heaven, to be a feast for the first and the last of us and a sign from You. Provide for us, for You are the best of providers.')
Q('maryam','19:18','اني اعوذ','تقيا','nisa','maryam','fear protection','அந்நியரைக் கண்டு அஞ்சியபோது மர்யம் (அலை)','Maryam when a stranger frightened her',
'நிச்சயமாக நான் உன்னை விட்டும் அளவற்ற அருளாளனிடம் பாதுகாப்புத் தேடுகிறேன்; நீ இறையச்சம் உடையவனாக இருந்தால் (என்னை நெருங்காதே).','I seek refuge from you in the Most Merciful, if you fear Allah.')
Q('hannah_vow','3:35','رب اني نذرت','العليم','nisa','hannah','children deeds','வயிற்றிலுள்ள குழந்தையை அல்லாஹ்வுக்காக','Dedicating an unborn child to Allah',
'என் இறைவா! என் வயிற்றில் உள்ளதை உனக்காக முற்றிலும் அர்ப்பணிக்க நேர்ந்துகொண்டேன்; என்னிடமிருந்து ஏற்றுக்கொள்வாயாக! நிச்சயமாக நீயே அனைத்தையும் கேட்பவன், நன்கறிந்தவன்.',
'My Lord, I have dedicated what is in my womb entirely to You, so accept it from me. You are the All-Hearing, the All-Knowing.')
Q('hannah_protect','3:36','واني اعيذها','الرجيم','nisa','hannah','children protection','மகளுக்கும் அவள் சந்ததிக்கும் பாதுகாப்பு','Protection for a daughter and her children',
'விரட்டப்பட்ட ஷைத்தானிடமிருந்து இவளையும் இவளுடைய சந்ததியினரையும் காக்குமாறு உன்னிடம் ஒப்படைக்கிறேன்.','I place her and her descendants under Your protection from Satan, the outcast.')
Q('asiya','66:11','رب ابن لي','الظالمين','nisa','asiya','jannah oppression home hardship','சொர்க்கத்தில் ஒரு வீடு','A house near You in Paradise',
'என் இறைவா! சொர்க்கத்தில் உன்னிடம் எனக்கு ஒரு வீட்டைக் கட்டுவாயாக! ஃபிர்அவ்னிடமிருந்தும் அவனுடைய செயலிலிருந்தும் என்னைக் காப்பாற்றுவாயாக! அநியாயக்கார மக்களிடமிருந்தும் என்னைக் காப்பாற்றுவாயாக!',
'My Lord, build me a house near You in Paradise. Save me from Pharaoh and what he does, and save me from the wrongdoing people.')
Q('bilqis','27:44','رب اني ظلمت','العالمين','nisa','bilqis','repent guidance','ஸபா நாட்டு அரசி இஸ்லாத்தை ஏற்றபோது','The Queen of Sheba accepting Islam',
'என் இறைவா! எனக்கு நானே அநீதி இழைத்துக்கொண்டேன். சுலைமானுடன் சேர்ந்து அகிலங்களின் இறைவனான அல்லாஹ்வுக்கு நான் முற்றிலும் கீழ்ப்படிந்தேன்.',
'My Lord, I have wronged myself, and together with Sulayman I submit to Allah, Lord of all worlds.')
Q('zidni','20:114','رب زدني','علما','nabi','muhammad','knowledge','கல்வி அதிகரிக்க','Increase me in knowledge','என் இறைவா! எனக்குக் கல்வியை அதிகப்படுத்துவாயாக!','My Lord, increase me in knowledge.',
'நபி (ஸல்) அவர்களுக்கு அல்லாஹ்வே கற்றுக்கொடுத்த துஆ.','Allah Himself told the Prophet (peace be upon him) to ask this.')
Q('whispers','23:97-98','رب اعوذ بك','يحضرون','nabi','muhammad','protection anger fear','ஷைத்தானின் தூண்டுதல்களை விட்டு','From the whispers of devils',
'என் இறைவா! ஷைத்தான்களின் தூண்டுதல்களிலிருந்து உன்னிடம் பாதுகாப்புத் தேடுகிறேன். என் இறைவா! அவர்கள் என்னிடம் வருவதிலிருந்தும் உன்னிடம் பாதுகாப்புத் தேடுகிறேன்.',
'My Lord, I seek refuge in You from the promptings of devils, and I seek refuge in You, my Lord, from their coming near me.')
Q('entry','17:80','رب ادخلني','نصيرا','nabi','muhammad','decision work travel','புதிய இடம், புதிய தொடக்கம்','A new place or a new beginning',
'என் இறைவா! என்னை நல்ல முறையில் நுழையச் செய்வாயாக! நல்ல முறையில் வெளியேறவும் செய்வாயாக! உன்னிடமிருந்து எனக்கு உதவும் ஒரு சக்தியை ஏற்படுத்துவாயாக!',
'My Lord, let me enter truthfully and leave truthfully, and grant me from Yourself a power that helps me.')
Q('best_mercy','23:118','رب اغفر','الراحمين','nabi','muhammad','repent','மன்னித்து அருள் புரிவாயாக','Forgive and have mercy',
'என் இறைவா! மன்னித்து அருள் புரிவாயாக! கருணையாளர்களில் நீயே மிகச் சிறந்தவன்.','My Lord, forgive and have mercy. You are the best of the merciful.')
Q('parents','17:24','رب ارحمهما','صغيرا','nabi quran','muhammad','parents oldage','பெற்றோருக்காக','For my parents',
'என் இறைவா! நான் சிறியவனாக இருந்தபோது அவர்கள் இருவரும் என்னை வளர்த்ததைப் போன்று, அவர்கள் இருவர் மீதும் நீ கருணை புரிவாயாக!','My Lord, have mercy on them both, just as they raised me when I was small.',
'பெற்றோர் முதுமை அடையும்போது அவர்களிடம் கனிவாக நடந்து, இதைக் கேட்குமாறு அல்லாஹ் கட்டளையிடுகிறான்.','Allah commands this prayer right after telling us to be gentle with ageing parents.')
Q('sovereign','3:26','اللهم مالك','قدير','nabi','muhammad','rizq trust debt','ஆட்சிக்கெல்லாம் அதிபதியே','Owner of all sovereignty',
'அல்லாஹ்வே! ஆட்சிக்கெல்லாம் அதிபதியே! நீ நாடியவருக்கு ஆட்சியை வழங்குகிறாய்; நீ நாடியவரிடமிருந்து ஆட்சியைப் பறித்துவிடுகிறாய். நீ நாடியவரைக் கண்ணியப்படுத்துகிறாய்; நீ நாடியவரை இழிவுபடுத்துகிறாய். நன்மை யாவும் உன் கையிலேயே உள்ளது. நிச்சயமாக நீ எல்லாவற்றின் மீதும் ஆற்றலுடையவன்.',
'O Allah, Owner of all sovereignty! You give authority to whom You will and take it from whom You will. You honour whom You will and humble whom You will. All good is in Your hand. You have power over everything.')
Q('hasbi','9:129','حسبي الله','العظيم','nabi','muhammad','anxiety trust lonely fear','அல்லாஹ்வே எனக்குப் போதுமானவன்','Allah is enough for me',
'அல்லாஹ்வே எனக்குப் போதுமானவன். அவனைத் தவிர வணக்கத்திற்குரியவன் வேறு யாருமில்லை. அவனையே நான் சார்ந்திருக்கிறேன். அவனே மகத்தான அர்ஷின் இறைவன்.',
'Allah is enough for me. There is no god but Him. In Him I trust, and He is the Lord of the Mighty Throne.')
Q('kursi','2:255','الله لا اله','العظيم','nabi quran','muhammad','protection sleep afterprayer fear morning evening','ஆயத்துல் குர்ஸீ','Ayat al-Kursi',
'அல்லாஹ் — அவனைத் தவிர வணக்கத்திற்குரியவன் வேறு யாருமில்லை. அவன் என்றும் உயிருடன் இருப்பவன்; அனைத்தையும் நிலைநிறுத்துபவன். அவனைச் சிறு தூக்கமோ உறக்கமோ பிடிப்பதில்லை. வானங்களில் உள்ளவையும் பூமியில் உள்ளவையும் அவனுக்கே உரியவை. அவனுடைய அனுமதியின்றி அவனிடம் யார்தான் பரிந்துரை செய்ய முடியும்? அவர்களுக்கு முன்னால் உள்ளதையும் பின்னால் உள்ளதையும் அவன் அறிவான். அவன் நாடியதைத் தவிர அவனுடைய அறிவிலிருந்து எதையும் அவர்கள் அறிந்துகொள்ள முடியாது. அவனுடைய குர்ஸீ வானங்களையும் பூமியையும் வியாபித்துள்ளது. அவ்விரண்டையும் காப்பது அவனுக்குச் சிரமமல்ல. அவன் மிக உயர்ந்தவன், மகத்தானவன்.',
'Allah: there is no god but Him, the Ever-Living, the Sustainer of all. Neither drowsiness nor sleep overtakes Him. To Him belongs all that is in the heavens and the earth. Who could intercede with Him without His permission? He knows what is before them and what is behind them, and they grasp nothing of His knowledge except what He wills. His Kursi extends over the heavens and the earth, and guarding them does not tire Him. He is the Most High, the Most Great.',
'தூங்கும் முன் இதை ஓதினால் காலை வரை அல்லாஹ்விடமிருந்து ஒரு பாதுகாவலர் இருப்பார்; ஷைத்தான் நெருங்க மாட்டான் (புகாரீ 5010).','Whoever recites it at bedtime has a guard from Allah until morning and no devil comes near (Bukhari 5010).')
Q('ikhlas','112:1-4','بسم الله','كفوا احد','nabi quran','muhammad','protection sleep morning evening sick','ஸூரத்துல் இக்லாஸ்','Surah al-Ikhlas',
'(நபியே!) கூறுவீராக: அல்லாஹ் ஒருவனே. அல்லாஹ் (எவரிடமும்) தேவையற்றவன்; அனைவரும் அவனிடமே தேவையுடையவர்கள். அவன் (யாரையும்) பெறவில்லை; (யாராலும்) பெறப்படவும் இல்லை. அவனுக்கு நிகராக எவரும் இல்லை.',
'Say: He is Allah, the One. Allah, the One all depend on. He does not give birth, nor was He born. And there is none equal to Him.',
'காலையிலும் மாலையிலும் மூன்று முறை, ஃபலக் மற்றும் நாஸுடன் சேர்த்து ஓதவும் (அபூதாவூத் 5082).','Recite three times morning and evening, together with al-Falaq and an-Nas (Abu Dawud 5082).',3)
Q('falaq','113:1-5','بسم الله','حاسد اذا حسد','nabi quran','muhammad','protection envy sleep morning evening sick','ஸூரத்துல் ஃபலக்','Surah al-Falaq',
'கூறுவீராக: அதிகாலையின் இறைவனிடம் பாதுகாப்புத் தேடுகிறேன் — அவன் படைத்தவற்றின் தீங்கிலிருந்தும், இருள் பரவும்போது இரவின் தீங்கிலிருந்தும், முடிச்சுகளில் ஊதும் (சூனியக்காரிகளின்) தீங்கிலிருந்தும், பொறாமை கொள்ளும்போது பொறாமைக்காரனின் தீங்கிலிருந்தும்.',
'Say: I seek refuge in the Lord of the daybreak, from the evil of what He has created, from the evil of the night when it grows dark, from the evil of those who blow on knots, and from the evil of the envier when he envies.','','',3)
Q('nas','114:1-6','بسم الله','الجنه والناس','nabi quran','muhammad','protection fear anxiety sleep morning evening sick','ஸூரத்துன் நாஸ்','Surah an-Nas',
'கூறுவீராக: மனிதர்களின் இறைவனிடம், மனிதர்களின் அரசனிடம், மனிதர்களின் வணக்கத்திற்குரியவனிடம் பாதுகாப்புத் தேடுகிறேன் — பதுங்கியிருந்து வீண் எண்ணங்களை ஏற்படுத்துபவனின் தீங்கிலிருந்து. அவன் மனிதர்களின் உள்ளங்களில் வீண் எண்ணங்களைப் போடுகிறான். அவன் ஜின்களிலும் மனிதர்களிலும் இருக்கிறான்.',
'Say: I seek refuge in the Lord of people, the King of people, the God of people, from the evil of the slinking whisperer who whispers into the hearts of people, from among jinn and people.','','',3)
Q('both_worlds','2:201','ربنا اتنا','النار','nabi quran','believers','all hajj jannah','இம்மை மறுமை இரண்டின் நன்மை','Good in this world and the next',
'எங்கள் இறைவா! எங்களுக்கு இவ்வுலகிலும் நன்மையை வழங்குவாயாக! மறுமையிலும் நன்மையை வழங்குவாயாக! நரக வேதனையிலிருந்து எங்களைக் காப்பாயாக!',
'Our Lord, give us good in this world and good in the Hereafter, and protect us from the punishment of the Fire.',
'நபி (ஸல்) அவர்கள் மிக அதிகமாகக் கேட்ட துஆ இதுவே என்று அனஸ் (ரலி) கூறினார்கள் (புகாரீ 6389).','Anas said this was the prayer the Prophet (peace be upon him) made most often (Bukhari 6389).')
Q('talut','2:250','ربنا افرغ','الكافرين','quran','talut_army','patience fear hardship','பொறுமையும் உறுதியும் பெற','For patience and firm feet',
'எங்கள் இறைவா! எங்கள் மீது பொறுமையைப் பொழிவாயாக! எங்கள் பாதங்களை உறுதிப்படுத்துவாயாக! நிராகரிக்கும் மக்களுக்கு எதிராக எங்களுக்கு உதவி புரிவாயாக!',
'Our Lord, pour patience upon us, make our feet firm, and help us against the disbelieving people.')
Q('burden','2:286','ربنا لا تواخذنا','الكافرين','quran nabi','believers','hardship repent anxiety sleep','தாங்க முடியாத சுமையைச் சுமத்தாதே','Do not burden us beyond our strength',
'எங்கள் இறைவா! நாங்கள் மறந்துவிட்டாலோ தவறு செய்துவிட்டாலோ எங்களைப் பிடித்துவிடாதே! எங்கள் இறைவா! எங்களுக்கு முன்னிருந்தோர் மீது நீ சுமத்தியதைப் போன்ற சுமையை எங்கள் மீது சுமத்திவிடாதே! எங்கள் இறைவா! எங்களால் தாங்க முடியாததை எங்கள் மீது சுமத்தாதே! எங்கள் பிழைகளைப் பொறுத்து, எங்களை மன்னித்து, எங்கள் மீது கருணை புரிவாயாக! நீயே எங்கள் பாதுகாவலன்; நிராகரிக்கும் மக்களுக்கு எதிராக எங்களுக்கு உதவி செய்வாயாக!',
'Our Lord, do not hold us to account if we forget or make mistakes. Our Lord, do not place on us a burden like the one You placed on those before us. Our Lord, do not make us carry more than we have strength for. Pardon us, forgive us and have mercy on us. You are our Protector, so help us against the disbelieving people.',
'அல்பகராவின் கடைசி இரண்டு வசனங்களை இரவில் ஓதுபவருக்கு அவை போதுமானவை (புகாரீ 5009).','Whoever recites the last two verses of al-Baqarah at night, they are enough for him (Bukhari 5009).')
Q('hearts_firm','3:8','ربنا لا تزغ','الوهاب','quran','believers','heart guidance','நேர்வழிக்குப் பின் உள்ளம் தடுமாறாதிருக்க','Keep our hearts from straying',
'எங்கள் இறைவா! நீ எங்களுக்கு நேர்வழி காட்டிய பின் எங்கள் உள்ளங்களைத் தடுமாறச் செய்துவிடாதே! உன்னிடமிருந்து எங்களுக்கு அருளை வழங்குவாயாக! நிச்சயமாக நீயே பெருங்கொடையாளன்.',
'Our Lord, do not let our hearts stray after You have guided us, and grant us mercy from Yourself. You are the Ever-Giving.')
Q('we_believe','3:16','ربنا اننا','النار','quran','believers','repent heart','நம்பிக்கை கொண்டோம், மன்னிப்பாயாக','We believe, so forgive us',
'எங்கள் இறைவா! நிச்சயமாக நாங்கள் நம்பிக்கை கொண்டோம்; எனவே எங்கள் பாவங்களை மன்னிப்பாயாக! நரக வேதனையிலிருந்து எங்களைக் காப்பாயாக!',
'Our Lord, we believe, so forgive us our sins and protect us from the punishment of the Fire.')
Q('disciples','3:53','ربنا امنا','الشاهدين','quran','disciples','heart guidance','ஈஸா (அலை) அவர்களின் தோழர்கள்','The disciples of Isa',
'எங்கள் இறைவா! நீ இறக்கியதை நாங்கள் நம்பினோம்; இத்தூதரைப் பின்பற்றினோம். எனவே, சாட்சி கூறுபவர்களுடன் எங்களையும் பதிவு செய்வாயாக!',
'Our Lord, we believe in what You have sent down and we follow the Messenger, so record us among those who bear witness.')
Q('steadfast','3:147','ربنا اغفر لنا','الكافرين','quran','prophet_followers','repent patience hardship','வரம்பு மீறியதை மன்னித்து உறுதி தர','Forgive our excesses and keep us firm',
'எங்கள் இறைவா! எங்கள் பாவங்களையும், எங்கள் காரியத்தில் நாங்கள் வரம்பு மீறியதையும் மன்னிப்பாயாக! எங்கள் பாதங்களை உறுதிப்படுத்துவாயாக! நிராகரிக்கும் மக்களுக்கு எதிராக எங்களுக்கு உதவி புரிவாயாக!',
'Our Lord, forgive us our sins and our excesses, make our feet firm, and help us against the disbelieving people.')
Q('reflect','3:191','ربنا ما خلقت','النار','quran','believers','gratitude night heart','படைப்பைச் சிந்திக்கும்போது','When reflecting on creation',
'எங்கள் இறைவா! இவற்றை நீ வீணாகப் படைக்கவில்லை. நீ தூய்மையானவன்! நரக வேதனையிலிருந்து எங்களைக் காப்பாயாக!','Our Lord, You have not created all this in vain. Glory be to You! Protect us from the punishment of the Fire.')
Q('die_righteous','3:193','ربنا فاغفر','الابرار','quran','believers','goodend repent','நல்லோருடன் மரணிக்க','To die among the good',
'எங்கள் இறைவா! எங்கள் பாவங்களை மன்னிப்பாயாக! எங்கள் தீமைகளை எங்களை விட்டு அகற்றுவாயாக! நல்லோருடன் எங்களை மரணிக்கச் செய்வாயாக!',
'Our Lord, forgive us our sins, remove from us our bad deeds, and let us die among the truly good.')
Q('magicians','7:126','ربنا افرغ','مسلمين','quran','magicians','patience goodend oppression','கொடுமையின் முன் பொறுமை','Patience in the face of cruelty',
'எங்கள் இறைவா! எங்கள் மீது பொறுமையைப் பொழிவாயாக! எங்களை முஸ்லிம்களாகவே மரணிக்கச் செய்வாயாக!','Our Lord, pour patience upon us and let us die as Muslims.',
'ஃபிர்அவ்ன் கொல்வதாக மிரட்டியபோது, நம்பிக்கை கொண்ட மந்திரவாதிகள் கேட்டது.','The magicians who believed said this when Pharaoh threatened to kill them.')
Q('musa_people','10:85-86','ربنا لا تجعلنا','الكافرين','quran','musa_people','oppression trust','அநியாயக்காரர்களின் சோதனையிலிருந்து','Not to be tested by oppressors',
'எங்கள் இறைவா! அநியாயக்கார மக்களின் சோதனைக்கு எங்களை ஆளாக்கிவிடாதே! உன் அருளால் நிராகரிக்கும் மக்களிடமிருந்து எங்களைக் காப்பாற்றுவாயாக!',
'Our Lord, do not make us a trial for the wrongdoing people, and save us by Your mercy from the disbelieving people.')
Q('cave','18:10','ربنا اتنا','رشدا','quran','cave_youths','decision guidance fear hardship','குகைவாசிகள் கேட்ட துஆ','The young people of the Cave',
'எங்கள் இறைவா! உன்னிடமிருந்து எங்களுக்கு அருளை வழங்குவாயாக! எங்கள் காரியத்தில் எங்களுக்கு நேரான வழியை அமைத்துத் தருவாயாக!',
'Our Lord, grant us mercy from Yourself and guide us to the right way through our ordeal.')
Q('best_merciful','23:109','ربنا امنا','الراحمين','quran','believers','repent','நம்பினோம், அருள் புரிவாயாக','We believe, so have mercy',
'எங்கள் இறைவா! நாங்கள் நம்பிக்கை கொண்டோம்; எனவே எங்களை மன்னித்து எங்களுக்கு அருள் புரிவாயாக! கருணையாளர்களில் நீயே மிகச் சிறந்தவன்.',
'Our Lord, we believe, so forgive us and have mercy on us. You are the best of the merciful.')
Q('hell_away','25:65','ربنا اصرف','غراما','quran','ibad_rahman','jannah night','நரகத்தை விட்டுக் காக்க','Turn Hell away from us',
'எங்கள் இறைவா! நரக வேதனையை எங்களை விட்டுத் திருப்புவாயாக! நிச்சயமாக அதன் வேதனை நீங்காத ஒன்றாகும்.','Our Lord, turn the punishment of Hell away from us. Its punishment never lets go.')
Q('coolness','25:74','ربنا هب لنا','اماما','quran','ibad_rahman','marriage children home','கண்குளிர்ச்சியான குடும்பம்','A family that is the joy of our eyes',
'எங்கள் இறைவா! எங்கள் வாழ்க்கைத் துணைகளிடமிருந்தும் எங்கள் சந்ததியினரிடமிருந்தும் எங்களுக்குக் கண்குளிர்ச்சியை வழங்குவாயாக! இறையச்சமுடையோருக்கு எங்களை முன்மாதிரியாக ஆக்குவாயாக!',
'Our Lord, make our spouses and our children the joy of our eyes, and make us an example for those who are mindful of You.')
Q('forty','46:15','رب اوزعني','المسلمين','quran','believers','gratitude parents children oldage','நாற்பது வயதை அடைந்தவரின் துஆ','The prayer of one who reaches forty',
'என் இறைவா! நீ என் மீதும் என் பெற்றோர் மீதும் புரிந்த அருட்கொடைகளுக்கு நான் நன்றி செலுத்தவும், நீ பொருந்திக்கொள்ளும் நற்செயலைச் செய்யவும் எனக்கு அருள் புரிவாயாக! என் சந்ததியினரை எனக்காகச் சீர்படுத்துவாயாக! நிச்சயமாக நான் உன்னிடமே மீண்டுவிட்டேன்; நிச்சயமாக நான் முஸ்லிம்களில் ஒருவன்.',
'My Lord, inspire me to be thankful for the favours You have given me and my parents, and to do good that pleases You. Make my children righteous for me. I turn to You in repentance and I am one of the Muslims.')
Q('no_grudge','59:10','ربنا اغفر لنا','رحيم','quran','later_believers','envy anger loss','உள்ளத்தில் வெறுப்பு இல்லாதிருக்க','A heart free of resentment',
'எங்கள் இறைவா! எங்களையும், நம்பிக்கையில் எங்களை முந்திவிட்ட எங்கள் சகோதரர்களையும் மன்னிப்பாயாக! நம்பிக்கை கொண்டோர் மீது எங்கள் உள்ளங்களில் எந்த வெறுப்பையும் ஏற்படுத்திவிடாதே! எங்கள் இறைவா! நிச்சயமாக நீ மிக்க இரக்கமுடையவன், நிகரற்ற அன்புடையோன்.',
'Our Lord, forgive us and our brothers who came before us in faith, and leave no resentment in our hearts towards those who believe. Our Lord, You are Most Kind, Most Merciful.')
Q('light','66:8','ربنا اتمم','قدير','quran','believers','repent jannah heart','எங்கள் ஒளியை நிறைவாக்கு','Perfect our light',
'எங்கள் இறைவா! எங்கள் ஒளியை எங்களுக்கு நிறைவாக்குவாயாக! எங்களை மன்னிப்பாயாக! நிச்சயமாக நீ எல்லாவற்றின் மீதும் ஆற்றலுடையவன்.','Our Lord, perfect our light for us and forgive us. You have power over everything.')
Q('angels','40:7','ربنا وسعت','الجحيم','quran','angels','repent jannah','அர்ஷைச் சுமக்கும் வானவர்கள் நமக்காகக் கேட்பது','What the angels of the Throne ask for us',
'எங்கள் இறைவா! கருணையாலும் அறிவாலும் நீ எல்லாவற்றையும் சூழ்ந்திருக்கிறாய். எனவே, பாவமன்னிப்புக் கோரி உன் வழியைப் பின்பற்றுவோரை மன்னிப்பாயாக! நரக வேதனையிலிருந்து அவர்களைக் காப்பாயாக!',
'Our Lord, Your mercy and knowledge embrace everything, so forgive those who repent and follow Your path, and protect them from the punishment of the Blaze.')
Q('istirja','2:156','انا لله','راجعون','quran','patient','loss sadness patience hardship','துன்பம் நேரும்போது','When a calamity strikes',
'நிச்சயமாக நாங்கள் அல்லாஹ்வுக்கே உரியவர்கள்; நிச்சயமாக நாங்கள் அவனிடமே திரும்பிச் செல்பவர்கள்.','We belong to Allah, and to Him we shall return.')
Q('riding','43:13-14','سبحان الذي سخر','لمنقلبون','nabi quran','muhammad','travel','வாகனத்தில் ஏறும்போது','When getting into a vehicle',
'இதை எங்களுக்கு வசப்படுத்தித் தந்தவன் தூய்மையானவன்; நாங்கள் (சுயமாக) இதற்குச் சக்தி பெற்றவர்களாக இருக்கவில்லை. நிச்சயமாக நாங்கள் எங்கள் இறைவனிடமே திரும்பிச் செல்பவர்கள்.',
'Glory be to Him who has put this at our service; we could never have done it ourselves. And to our Lord we shall surely return.')

# ---- added in 1.2
Q('ibr_city','2:126','رب اجعل هذا','من الثمرات','anbiya','ibrahim','home rizq protection','ஊரின் அமைதிக்கும் உணவுக்கும்','For a safe town and enough food','என் இறைவா! இதை அமைதியான ஊராக ஆக்குவாயாக! இதில் வசிப்போருக்குக் கனிகளிலிருந்து உணவளிப்பாயாக!','My Lord, make this a safe land and provide its people with fruits.','மக்காவுக்காக இப்ராஹீம் (அலை) கேட்டது.','Ibrahim asked this for Makkah.')
Q('ibr_idols','14:35','رب اجعل هذا','الاصنام','anbiya','ibrahim','children guidance home heart','என்னையும் பிள்ளைகளையும் ஷிர்க்கிலிருந்து காப்பாய்','Keep me and my children away from idols','என் இறைவா! இவ்வூரை அமைதியானதாக ஆக்குவாயாக! என்னையும் என் பிள்ளைகளையும் சிலைகளை வணங்குவதிலிருந்து தூரமாக்குவாயாக!','My Lord, make this town safe, and keep me and my children away from worshipping idols.')
Q('ibr_hidden','14:38','ربنا انك تعلم','ولا في السماء','anbiya','ibrahim','trust lonely sadness','மனதில் மறைத்திருப்பதை நீ அறிவாய்','You know what we hide','எங்கள் இறைவா! நாங்கள் மறைப்பதையும் வெளிப்படுத்துவதையும் நிச்சயமாக நீ அறிகிறாய். பூமியிலோ வானத்திலோ எதுவும் அல்லாஹ்வுக்கு மறைவாக இல்லை.','Our Lord, You know what we hide and what we show. Nothing on earth or in heaven is hidden from Allah.')
Q('zak_old','19:4','رب اني وهن','رب شقيا','anbiya','zakariyya','oldage trust lonely','எலும்புகள் பலவீனமாகி, தலை நரைத்தபோது','When bones grow weak and hair turns grey','என் இறைவா! என் எலும்புகள் பலவீனமாகிவிட்டன; என் தலை நரையால் ஒளிர்கிறது. என் இறைவா! உன்னிடம் பிரார்த்தித்து நான் ஒருபோதும் பாக்கியமற்றவனாக இருந்ததில்லை.','My Lord, my bones have weakened and my head shines with grey hair, yet never, my Lord, have I been left unblessed when I prayed to You.','முதுமையில் ஸகரிய்யா (அலை) இரகசியமாக அழைத்தது.','Zakariyya called out these words quietly in his old age.')
Q('yusuf_prison','12:33','رب السجن','من الجاهلين','anbiya','yusuf','protection patience guidance','பாவத்தின் பக்கம் இழுக்கப்படும்போது','When pulled towards sin','என் இறைவா! அவர்கள் என்னை அழைக்கும் செயலைவிடச் சிறையே எனக்கு மிக விருப்பமானது. அவர்களின் சூழ்ச்சியை நீ என்னைவிட்டுத் திருப்பாவிட்டால் நான் அவர்கள்பால் சாய்ந்து அறியாதவர்களில் ஒருவனாகிவிடுவேன்.','My Lord, prison is dearer to me than what they call me to. If You do not turn their scheming away from me, I may lean towards them and become one of the ignorant.')
Q('yusuf_brothers','12:92','لا تثريب','ارحم الراحمين','anbiya','yusuf','anger people envy','உங்களைக் காயப்படுத்தியவரை மன்னிக்கும்போது','Forgiving those who hurt you','இன்று உங்கள்மீது எந்தக் குற்றச்சாட்டும் இல்லை. அல்லாஹ் உங்களை மன்னிப்பானாக! அவன் கருணையாளர்களில் எல்லாம் மிகப் பெரும் கருணையாளன்.','No blame will there be upon you today. May Allah forgive you; He is the Most Merciful of the merciful.','தமக்குத் தீங்கு செய்த சகோதரர்களிடம் யூசுஃப் (அலை) சொன்னது.','Yusuf said this to the brothers who had wronged him.')
Q('nuh_help','23:26','رب انصرني','بما كذبون','anbiya','nuh','oppression hardship lonely','யாரும் நம்பாதபோது','When nobody believes you','என் இறைவா! அவர்கள் என்னைப் பொய்யன் என்று சொல்வதால் நீ எனக்கு உதவுவாயாக!','My Lord, help me, for they have called me a liar.')
Q('nuh_decide','26:117-118','رب ان قومي','من المومنين','anbiya','nuh','oppression protection','எனக்கும் அவர்களுக்கும் இடையே தீர்ப்பு','Decide between me and them','என் இறைவா! நிச்சயமாக என் சமூகத்தார் என்னைப் பொய்யாக்கிவிட்டனர். எனவே எனக்கும் அவர்களுக்கும் இடையே ஒரு தீர்ப்பை வழங்குவாயாக! என்னையும் என்னுடன் இருக்கும் முஃமின்களையும் காப்பாற்றுவாயாக!','My Lord, my people have rejected me, so make a clear decision between me and them, and save me and the believers with me.')
Q('lut_help','29:30','رب انصرني','المفسدين','anbiya','lut','oppression protection','தீமை செய்வோருக்கு எதிராக','Against people who spread corruption','என் இறைவா! குழப்பம் செய்யும் இந்த மக்களுக்கு எதிராக எனக்கு உதவுவாயாக!','My Lord, help me against these people who spread corruption.')
Q('musa_seventy','7:155-156','انت ولينا','هدنا اليك','anbiya','musa','repent all jannah','நீயே எங்கள் பாதுகாவலன்','You are our Protector','நீயே எங்கள் பாதுகாவலன்; எனவே எங்களை மன்னித்து எங்கள்மீது கருணை காட்டுவாயாக! மன்னிப்போரில் நீயே மிகச் சிறந்தவன். இவ்வுலகிலும் மறுமையிலும் எங்களுக்கு நன்மையை எழுதுவாயாக! நிச்சயமாக நாங்கள் உன் பக்கம் திரும்பிவிட்டோம்.','You are our Protector, so forgive us and have mercy on us; You are the best of those who forgive. Write good for us in this world and in the Hereafter. We have turned back to You.')
Q('musa_never','28:17','رب بما','للمجرمين','anbiya','musa','gratitude repent guidance','இனி தீமைக்குத் துணை போகமாட்டேன்','I will never support wrongdoers','என் இறைவா! நீ எனக்கு அருள் புரிந்ததால், இனி நான் குற்றவாளிகளுக்கு ஒருபோதும் துணை நிற்கமாட்டேன்.','My Lord, because You have blessed me, I will never be a supporter of those who do wrong.')
Q('musa_way','28:22','عسي ربي','سواء السبيل','anbiya','musa','travel decision guidance','வழி தெரியாதபோது','When you do not know the way','என் இறைவன் எனக்கு நேரான பாதையைக் காட்டுவான் என்று நம்புகிறேன்.','I trust that my Lord will guide me to the right way.','மத்யனை நோக்கித் தனியாகப் புறப்பட்டபோது மூஸா (அலை) சொன்னது.','Musa said it as he set out alone towards Madyan.')
Q('sulayman_king','38:35','رب اغفر لي','انت الوهاب','anbiya','sulayman','repent rizq','மன்னிப்பும் மாபெரும் ஆட்சியும்','Forgiveness and a kingdom like no other','என் இறைவா! என்னை மன்னிப்பாயாக! எனக்குப் பின் வேறு எவருக்கும் கிடைக்காத ஓர் ஆட்சியை எனக்கு வழங்குவாயாக! நிச்சயமாக நீயே மாபெரும் கொடையாளன்.','My Lord, forgive me and grant me a kingdom that no one after me will have. You are the Ever-Giving.')
Q('muh_judge','21:112','رب احكم','ما تصفون','nabi','muhammad','oppression trust','உண்மையைக் கொண்டு தீர்ப்பளிப்பாய்','Judge with the truth','என் இறைவா! உண்மையைக் கொண்டு தீர்ப்பளிப்பாயாக! எங்கள் இறைவன் அளவற்ற அருளாளன்; நீங்கள் கூறுபவற்றுக்கு எதிராக அவனிடமே உதவி தேடப்படுகிறது.','My Lord, judge with the truth. Our Lord is the Most Merciful, the One whose help is sought against what you say.')
Q('not_among','23:94','رب فلا','الظالمين','nabi','muhammad','protection oppression','அநியாயக்காரர்களுடன் என்னைச் சேர்த்துவிடாதே','Do not place me among wrongdoers','என் இறைவா! அநியாயம் செய்யும் மக்களுடன் என்னைச் சேர்த்துவிடாதே!','My Lord, do not place me among the people who do wrong.')
Q('differ_judge','39:46','اللهم فاطر','فيه يختلفون','nabi','muhammad','decision people trust','கருத்து வேறுபாடு ஏற்படும்போது','When people disagree','அல்லாஹ்வே! வானங்களையும் பூமியையும் படைத்தவனே! மறைவானதையும் வெளிப்படையானதையும் அறிந்தவனே! உன் அடியார்கள் கருத்து வேறுபட்டவற்றில் அவர்களுக்கிடையே நீயே தீர்ப்பளிப்பாய்.','O Allah, Creator of the heavens and the earth, Knower of the unseen and the seen, You will judge between Your servants in what they differed over.')
Q('my_lord_trust','13:30','هو ربي','واليه متاب','nabi','muhammad','trust anxiety','அவனையே நான் சார்ந்திருக்கிறேன்','In Him I put my trust','அவனே என் இறைவன்; அவனைத் தவிர வணக்கத்திற்குரியவன் யாருமில்லை. அவனையே நான் சார்ந்திருக்கிறேன்; என் மீளுதலும் அவனிடமே.','He is my Lord; there is no god but Him. In Him I put my trust, and to Him I return.')
Q('promise','3:194','ربنا واتنا','الميعاد','quran','believers','jannah goodend trust','நீ வாக்களித்ததைத் தருவாய்','Give us what You promised','எங்கள் இறைவா! உன் தூதர்கள் மூலம் நீ எங்களுக்கு வாக்களித்ததைத் தருவாயாக! மறுமை நாளில் எங்களை இழிவுபடுத்திவிடாதே! நிச்சயமாக நீ வாக்குறுதி மீறுவதில்லை.','Our Lord, give us what You promised us through Your messengers, and do not disgrace us on the Day of Resurrection. You never break a promise.')
Q('oppressed','4:75','ربنا اخرجنا','من لدنك نصيرا','quran nisa','oppressed','oppression hardship lonely home','ஒடுக்கப்பட்டோரின் குரல்','The cry of the oppressed','எங்கள் இறைவா! அநியாயக்காரர்கள் வசிக்கும் இவ்வூரிலிருந்து எங்களை வெளியேற்றுவாயாக! உன்னிடமிருந்து எங்களுக்கு ஒரு பாதுகாவலரை ஏற்படுத்துவாயாக! உன்னிடமிருந்து எங்களுக்கு ஓர் உதவியாளரை ஏற்படுத்துவாயாக!','Our Lord, take us out of this town whose people are oppressors, and give us from Yourself a protector, and give us from Yourself a helper.','மக்காவில் துன்புறுத்தப்பட்ட ஆண்கள், பெண்கள், குழந்தைகள் கேட்டது.','Asked by the men, women and children who were persecuted in Makkah.')
Q('witnesses','5:83','ربنا امنا','الشاهدين','quran','truth_hearers','heart guidance','குர்ஆனைக் கேட்டு கண்கள் கலங்கியபோது','When the Qur’an brings tears','எங்கள் இறைவா! நாங்கள் ஈமான் கொண்டோம்; எனவே சாட்சி சொல்வோருடன் எங்களைப் பதிவு செய்வாயாக!','Our Lord, we believe, so write us down among those who bear witness.')
Q('not_with','7:47','ربنا لا تجعلنا','الظالمين','quran','heights','jannah protection','அநியாயக்காரர்களுடன் எங்களை ஆக்கிவிடாதே','Do not put us with the wrongdoers','எங்கள் இறைவா! அநியாயம் செய்த மக்களுடன் எங்களை ஆக்கிவிடாதே!','Our Lord, do not put us with the wrongdoing people.')
Q('guided_us','7:43','الحمد لله الذي','هدانا الله','quran','paradise','gratitude guidance jannah','நேர்வழிக்கு நன்றி','Thanks for being guided','எங்களுக்கு இதற்கான வழியைக் காட்டிய அல்லாஹ்வுக்கே எல்லாப் புகழும். அல்லாஹ் எங்களுக்கு வழிகாட்டியிருக்காவிட்டால் நாங்கள் நேர்வழி பெற்றிருக்கமாட்டோம்.','All praise is for Allah who guided us to this. We would never have been guided if Allah had not guided us.')
Q('grief_gone','35:34','الحمد لله الذي','شكور','quran','paradise','sadness gratitude jannah','கவலை நீங்கியபோது','When sorrow has gone','எங்களைவிட்டுக் கவலையை நீக்கிய அல்லாஹ்வுக்கே எல்லாப் புகழும். நிச்சயமாக எங்கள் இறைவன் மிகவும் மன்னிப்பவன்; நன்றியை ஏற்பவன்.','All praise is for Allah who has taken all sorrow away from us. Our Lord is Most Forgiving, Most Appreciative.','சொர்க்கவாசிகள் சொல்லும் வார்த்தைகள்.','The people of Paradise will say these words.')
Q('family_jannah','40:8','ربنا وادخلهم','العزيز الحكيم','quran','angels','jannah parents marriage children loss','குடும்பம் முழுவதும் சொர்க்கத்தில் சேர','For the whole family to meet in Paradise','எங்கள் இறைவா! நீ அவர்களுக்கு வாக்களித்த நிலையான சொர்க்கங்களில் அவர்களை நுழையச் செய்வாயாக! அவர்களின் பெற்றோர், துணைகள், சந்ததியினர் ஆகியோரில் நல்லோரையும் நுழையச் செய்வாயாக! நிச்சயமாக நீயே மிகைத்தவன், ஞானமிக்கவன்.','Our Lord, admit them to the lasting Gardens You promised them, along with the righteous among their parents, spouses and children. You are the Almighty, the All-Wise.')
Q('entrust','40:44','وافوض امري','بالعباد','quran','pharaoh_man','trust anxiety oppression fear','என் காரியத்தை அல்லாஹ்விடம் ஒப்படைக்கிறேன்','I hand my affairs over to Allah','என் காரியத்தை அல்லாஹ்விடமே ஒப்படைக்கிறேன். நிச்சயமாக அல்லாஹ் அடியார்களைப் பார்த்துக்கொண்டிருக்கிறான்.','I hand my affairs over to Allah. Allah sees all His servants.')
Q('better_garden','68:32','عسي ربنا','راغبون','quran','garden_owners','loss rizq repent work','சொத்தோ வருமானமோ இழந்தபோது','After losing property or income','எங்கள் இறைவன் இதைவிடச் சிறந்ததை எங்களுக்கு மாற்றாகத் தரக்கூடும். நிச்சயமாக நாங்கள் எங்கள் இறைவனிடமே ஆவலுடன் திரும்புகிறோம்.','Perhaps our Lord will give us something better in its place. We turn to our Lord in hope.','தோட்டத்தை இழந்த பின் தவறை உணர்ந்தவர்கள் சொன்னது.','Said by the garden owners who saw their mistake after losing everything.')
