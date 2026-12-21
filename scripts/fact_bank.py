"""Geography facts for FactorTutor.

Every fact is a tuple (English, Thai, Burmese). Two kinds:

- PROVINCE_FACTS: one well-known, safe fact per province — a famous
  landmark, food, festival or natural feature. Written from general
  knowledge of Thai geography; where a province has no single famous
  landmark, the fact uses its well-known character (e.g. newest
  province, largest lake). If a fact is ever wrong, the honest fix is
  to edit this file and rebuild — the README says so.
- DISTRICT_FACTS: specific facts for famous districts (amphoe/khet).
  Only used when that district is a playable stage.

Districts without a specific entry fall back to their province fact,
plus a generated geographic fact (district count + region) built from
the real data in build_data.py, so every fact shown is accurate.
"""

from __future__ import annotations

# (English, Thai, Burmese)
PROVINCE_FACTS: dict[str, tuple[str, str, str]] = {
    "Amnat Charoen": (
        "Amnat Charoen is known for Phu Sa Dok Bua National Park, a forest full of wild lotus flowers.",
        "อำนาจเจริญมีชื่อเสียงจากอุทยานแห่งชาติภูสระดอกบัว ป่าที่เต็มไปด้วยดอกบัวป่า",
        "အမ်နတ် ချာရိုအင်ဟာ တောရိုင်းကြာပန်းတွေ ပြည့်နေတဲ့ ဖူ ဆာ ဒေါ့ ဘွာ အမျိုးသား ဥယျာဉ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Ang Thong": (
        "Ang Thong is home to the Great Buddha of Thailand at Wat Muang, one of the tallest Buddha images in the world.",
        "อ่างทองเป็นที่ตั้งของพระพุทธรูปองค์ใหญ่ที่สุดของไทยที่วัดม่วง",
        "အန်ထောင်းမှာ ကမ္ဘာ့အမြင့်ဆုံး ဗုဒ္ဓရုပ်ပွားတော်တွေထဲက တစ်ဆူဖြစ်တဲ့ ဝပ်မွမ်း ဘုရားကြီး ရှိပါတယ်။",
    ),
    "Bangkok": (
        "Bangkok is home to the Grand Palace and Wat Pho, the Temple of the Reclining Buddha.",
        "กรุงเทพมหานครเป็นที่ตั้งของพระบรมมหาราชวังและวัดโพธิ์ วัดพระเชตุพนวิมลมังคลาราม",
        "ဘန်ကောက်မှာ ဂရင်းပဲလေ့စ်နန်းတော်နဲ့ လျောင်းတော်မူ ဗုဒ္ဓရုပ်ပွားတော်ရှိတဲ့ ဝပ်ဖို ဘုရားကျောင်း ရှိပါတယ်။",
    ),
    "Bueng Kan": (
        "Bueng Kan is famous for Phu Thok, a mountain temple reached by wooden walkways winding around a sandstone peak.",
        "บึงกาฬมีชื่อเสียงจากภูทอก วัดบนภูเขาหินทรายที่มีทางเดินไม้เวียนรอบยอดเขา",
        "ဘွန်းကန်ဟာ သဲကျောက်တောင်ထိပ်ကို ပတ်ပြီး သစ်သားလမ်းလျှောက်လမ်းနဲ့ တက်ရတဲ့ ဖူ ထော့ တောင်ဘုရားကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Buri Ram": (
        "Buri Ram is famous for Phanom Rung, an ancient Khmer temple built on top of an extinct volcano.",
        "บุรีรัมย์มีชื่อเสียงจากปราสาทพนมรุ้ง ปราสาทหินขอมโบราณบนยอดภูเขาไฟที่ดับแล้ว",
        "ဘူရီရမ်ဟာ မီးတောင်အသေထိပ်ပေါ်မှာ တည်ဆောက်ထားတဲ့ ရှေးဟောင်း ခမာ ဘုရားကျောင်း ဖနွမ်ရွန်းကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Chachoengsao": (
        "Chachoengsao is famous for Wat Sothon Wararam on the Bang Pakong River, home of the revered Luang Pho Sothon Buddha image.",
        "ฉะเชิงเทรามีชื่อเสียงจากวัดโสธรวรารามริมแม่น้ำบางปะกง ที่ประดิษฐานหลวงพ่อโสธร",
        "ချာချောင်းဆောင်းဟာ ဘန်ပကောင်း မြစ်ကမ်းက ဝပ်ဆိုထွန်း ဘုရားကျောင်းနဲ့ လေးစားကြည်ညိုခံရတဲ့ လွမ်ဖော် ဆိုထွန်း ဗုဒ္ဓရုပ်ပွားတော်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Chai Nat": (
        "Chai Nat is known for its Bird Park, a large aviary, and the Chao Phraya Dam across Thailand's great river.",
        "ชัยนาทมีชื่อเสียงจากสวนนกชัยนาทและเขื่อนเจ้าพระยา",
        "ချိုင်နတ်ဟာ ငှက်ဥယျာဉ်ကြီးနဲ့ ထိုင်းရဲ့ မြစ်ကြီးကို ဖြတ်ထားတဲ့ ချောင်ဖရားယား တမံကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Chaiyaphum": (
        "Chaiyaphum is famous for Pa Hin Ngam National Park, where pink Siam tulips bloom in the rainy season.",
        "ชัยภูมิมีชื่อเสียงจากอุทยานแห่งชาติป่าหินงาม ที่ดอกกระเจียวสีชมพูบานในฤดูฝน",
        "ချိုင်းယာဖုမ်ဟာ မိုးရာသီမှာ ပန်းရောင် စီယမ် ကျူးလစ် ပန်းတွေ ပွင့်တဲ့ ပါ ဟင် ငါမ် အမျိုးသား ဥယျာဉ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Chanthaburi": (
        "Chanthaburi is famous for its gem markets — rubies and sapphires — and its sweet tropical fruit.",
        "จันทบุรีมีชื่อเสียงจากตลาดพลอย ทับทิมและไพลิน และผลไม้เมืองร้อนรสหวาน",
        "ချန်ထဘူရီဟာ ပတ္တမြား နီလာတို့ ရောင်းတဲ့ ကျောက်မျက်ဈေးနဲ့ ချိုမြိန်တဲ့ အပူပိုင်း သစ်သီးတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Chiang Mai": (
        "Chiang Mai is famous for Wat Phra That Doi Suthep, a golden temple on a mountain above the city, and its Sunday Walking Street.",
        "เชียงใหม่มีชื่อเสียงจากวัดพระธาตุดอยสุเทพ วัดทองบนภูเขาเหนือเมือง และถนนคนเดินวันอาทิตย์",
        "ချင်းမိုင်ဟာ မြို့အပေါ်က တောင်ပေါ်က ရွှေဘုရား ဒေါ်ဆူထက်နဲ့ တနင်္ဂနွေ လမ်းလျှောက်ဈေးကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Chiang Rai": (
        "Chiang Rai is famous for the White Temple, Wat Rong Khun, and the Golden Triangle where Thailand, Laos and Myanmar meet.",
        "เชียงรายมีชื่อเสียงจากวัดร่องขุ่น วัดสีขาว และสามเหลี่ยมทองคำที่ไทย ลาว และเมียนมาพบกัน",
        "ချင်းရိုင်ဟာ ဝပ်ရောင်ခွန် ဘုရားဖြူနဲ့ ထိုင်း၊ လာအို၊ မြန်မာ သုံးနိုင်ငံ ဆုံရာ ရွှေတြိဂံကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Chon Buri": (
        "Chon Buri is home to Pattaya, Thailand's famous beach city, and the quieter sands of Bang Saen.",
        "ชลบุรีเป็นที่ตั้งของพัทยา เมืองชายหาดชื่อดังของไทย และหาดบางแสน",
        "ချွန်ဘူရီမှာ ထိုင်းရဲ့ နာမည်ကျော် ကမ်းခြေမြို့ ပတ္တရားနဲ့ ဘမ်းဆင် ကမ်းခြေ ရှိပါတယ်။",
    ),
    "Chumphon": (
        "Chumphon is the gateway to Koh Tao, one of the world's most popular islands for scuba diving.",
        "ชุมพรเป็นประตูสู่เกาะเต่า หนึ่งในเกาะดำน้ำยอดนิยมของโลก",
        "ချွန်ဖွန်ဟာ ကမ္ဘာမှာ ရေငုပ်ဖို့ လူကြိုက်အများဆုံး ကျွန်းတွေထဲက တစ်ခု ဖြစ်တဲ့ ကိုတောင် ကျွန်းဆီ သွားတဲ့ တံခါးဝ ဖြစ်ပါတယ်။",
    ),
    "Kalasin": (
        "Kalasin is famous for dinosaur fossils found at Phu Kum Khao, now shown in the Sirindhorn Dinosaur Museum.",
        "กาฬสินธุ์มีชื่อเสียงจากฟอสซิลไดโนเสาร์ที่ภูคุ้มข้าว จัดแสดงที่พิพิธภัณฑ์ไดโนเสาร์สิรินธร",
        "ကာလစင်ဟာ ဖူ ကွမ်ခေါင်မှာ တွေ့ရတဲ့ ဒိုင်နိုဆော ရုပ်ကြွင်းတွေကြောင့် နာမည်ကြီးပြီး အခု စီရိဓွန် ဒိုင်နိုဆော ပြတိုက်မှာ ပြသထားပါတယ်။",
    ),
    "Kamphaeng Phet": (
        "Kamphaeng Phet Historical Park protects the walls and temples of a 700-year-old city, a UNESCO World Heritage site.",
        "อุทยานประวัติศาสตร์กำแพงเพชรอนุรักษ์กำแพงและวัดของเมืองเก่าอายุ 700 ปี มรดกโลกของยูเนสโก",
        "ကမ်ဖန်ဖတ်မှာ နှစ် ၇၀၀ သက်တမ်းရှိ မြို့ဟောင်းရဲ့ မြို့ရိုးနဲ့ ဘုရားကျောင်းတွေကို ထိန်းသိမ်းထားတဲ့ သမိုင်းဝင် ဥယျာဉ်ရှိပြီး ယူနက်စကို ကမ္ဘာ့အမွေအနှစ် ဖြစ်ပါတယ်။",
    ),
    "Kanchanaburi": (
        "Kanchanaburi is famous for the Bridge over the River Kwai and the turquoise pools of Erawan Waterfall.",
        "กาญจนบุรีมีชื่อเสียงจากสะพานข้ามแม่น้ำแควและน้ำตกเอราวัณสีเขียวมรกต",
        "ကန်ချနဘူရီဟာ ကွိုင်မြစ်ပေါ်က တံတားနဲ့ အီရာဝဏ် ရေတံခွန်ရဲ့ စိမ်းပြာရောင် ရေကန်တွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Khon Kaen": (
        "Khon Kaen is famous for its silk weaving and for the dinosaur fossils of Phu Wiang.",
        "ขอนแก่นมีชื่อเสียงจากผ้าไหมทอมือและฟอสซิลไดโนเสาร์ที่ภูเวียง",
        "ခွန်ကန်ဟာ ပိုးထည် ယက်လုပ်မှုနဲ့ ဖူ ဝိယန်း ဒိုင်နိုဆော ရုပ်ကြွင်းတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Krabi": (
        "Krabi is famous for Railay Beach, where tall limestone cliffs rise straight out of the turquoise sea.",
        "กระบี่มีชื่อเสียงจากหาดไร่เลย์ ที่หน้าผาหินปูนสูงชันโผล่ขึ้นจากทะเลสีเขียวมรกต",
        "ကရာဘီဟာ ပင်လယ်စိမ်းပြာထဲကနေ ထုံးကျောက်တောင် မတ်မတ် ထွက်နေတဲ့ ရိုင်လေး ကမ်းခြေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Lampang": (
        "Lampang is the only city in Thailand where horse-drawn carriages still carry passengers, and home to Wat Phra That Lampang Luang.",
        "ลำปางเป็นเมืองเดียวในไทยที่ยังมีรถม้าให้บริการ และเป็นที่ตั้งของวัดพระธาตุลำปางหลวง",
        "လမ်ပန်းဟာ ထိုင်းမှာ မြင်းလှည်းတွေ ခရီးသည်တင်နေဆဲ တစ်ခုတည်းသော မြို့ဖြစ်ပြီး ဝပ်ဖရားသတ် လမ်ပန်လွမ် ဘုရားကျောင်း ရှိပါတယ်။",
    ),
    "Lamphun": (
        "Lamphun is one of Thailand's oldest cities, home to Wat Phra That Hariphunchai, a golden temple over 1,000 years old.",
        "ลำพูนเป็นหนึ่งในเมืองเก่าแก่ที่สุดของไทย มีวัดพระธาตุหริภุญชัย วัดทองอายุกว่าพันปี",
        "လမ်ဖွန်းဟာ ထိုင်းရဲ့ အဟောင်းဆုံး မြို့တွေထဲက တစ်ခုဖြစ်ပြီး နှစ် ၁၀၀၀ ကျော် သက်တမ်းရှိ ရွှေဘုရား ဝပ်ဖရားသတ် ဟရိဘုဉ္ဇယ ရှိပါတယ်။",
    ),
    "Loei": (
        "Loei is famous for Phu Kradueng, a flat-topped mountain, and for its cool misty mornings.",
        "เลยมีชื่อเสียงจากภูกระดึง ภูเขาหัวตัด และหมอกยามเช้าที่เย็นสบาย",
        "လွေ ဟာ ထိပ်ပြားတဲ့ ဖူ ကရာဒိန်း တောင်နဲ့ အေးမြတဲ့ မနက်ခင်း မြူတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Lop Buri": (
        "Lop Buri is famous for Phra Prang Sam Yot, a Khmer temple where hundreds of monkeys live, and for its sunflower fields.",
        "ลพบุรีมีชื่อเสียงจากพระปรางค์สามยอด วัดขอมที่มีลิงอาศัยอยู่หลายร้อยตัว และทุ่งทานตะวัน",
        "လုပ်ဘူရီဟာ မျောက်တွေ ရာနဲ့ချီ နေထိုင်တဲ့ ခမာ ဘုရားကျောင်း ဖရား ပရာန်း ဆမ် ယော့နဲ့ နေကြာခင်းတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Mae Hong Son": (
        "Mae Hong Son is famous for Pai, a mountain valley town, and for mornings when a sea of mist fills the valleys.",
        "แม่ฮ่องสอนมีชื่อเสียงจากปาย เมืองในหุบเขา และทะเลหมอกยามเช้า",
        "မယ်ဟောင်ဆွန်ဟာ တောင်ကြားမြို့ ပိုင်နဲ့ မနက်ခင်းမှာ တောင်ကြားတွေ ပြည့်နေတဲ့ မြူပင်လယ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Maha Sarakham": (
        "Maha Sarakham is known for Wat Phra That Na Dun, an ancient stupa said to hold relics of the Buddha.",
        "มหาสารคามมีชื่อเสียงจากพระธาตุนาดูน เจดีย์โบราณที่เชื่อว่าบรรจุพระบรมสารีริกธาตุ",
        "မဟာ စရခမ်ဟာ ဗုဒ္ဓရဲ့ ဓာတ်တော်တွေ ရှိတယ်လို့ ယုံကြည်ရတဲ့ ရှေးဟောင်း စေတီ ဖရားသတ် နာဒွန်းကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Mukdahan": (
        "Mukdahan sits on the Mekong River, with views across to Laos and the strange mushroom-shaped rocks of Phu Pha Thoep.",
        "มุกดาหารตั้งอยู่ริมแม่น้ำโขง มองเห็นฝั่งลาว และหินรูปเห็ดแปลกตาที่ภูผาเทิบ",
        "မုဒ်ဒဟန်ဟာ မဲခေါင်မြစ်ကမ်းမှာ တည်ရှိပြီး လာအိုဘက်ကို မြင်ရကာ ဖူ ဖာ ထိပ် ရဲ့ ထူးဆန်းတဲ့ မှိုပုံ ကျောက်တုံးတွေ ရှိပါတယ်။",
    ),
    "Nakhon Nayok": (
        "Nakhon Nayok is famous for its waterfalls, such as Sarika and Nang Rong, close to Bangkok.",
        "นครนายกมีชื่อเสียงจากน้ำตก เช่น น้ำตกสาริกาและน้ำตกนางรอง ใกล้กรุงเทพฯ",
        "နခွန် နယုတ်ဟာ ဘန်ကောက်နဲ့ နီးတဲ့ ဆာရိကာနဲ့ နန်ရောင် ရေတံခွန်တွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Nakhon Pathom": (
        "Nakhon Pathom is home to Phra Pathom Chedi, the tallest stupa in the world.",
        "นครปฐมเป็นที่ตั้งของพระปฐมเจดีย์ เจดีย์ที่สูงที่สุดในโลก",
        "နခွန် ပထုံမှာ ကမ္ဘာ့အမြင့်ဆုံး စေတီ ဖရား ပထုံ စေတီ ရှိပါတယ်။",
    ),
    "Nakhon Phanom": (
        "Nakhon Phanom is famous for Phra That Phanom, a tall golden stupa on the Mekong River facing Laos.",
        "นครพนมมีชื่อเสียงจากพระธาตุพนม เจดีย์ทองสูงริมแม่น้ำโขง ตรงข้ามฝั่งลาว",
        "နခွန် ဖနွမ်ဟာ မဲခေါင်မြစ်ကမ်း လာအိုဘက်ကို မျက်နှာမူထားတဲ့ ရွှေစေတီမြင့် ဖရားသတ် ဖနွမ် ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Nakhon Ratchasima": (
        "Nakhon Ratchasima is home to Khao Yai National Park and Phimai Historical Park, Thailand's largest Khmer temple.",
        "นครราชสีมาเป็นที่ตั้งของอุทยานแห่งชาติเขาใหญ่และปราสาทหินพิมาย ปราสาทขอมใหญ่ที่สุดในไทย",
        "နခွန် ရာ့ချာစီမာမှာ ခေါင်ရိုင်း အမျိုးသား ဥယျာဉ်နဲ့ ထိုင်းရဲ့ အကြီးဆုံး ခမာ ဘုရားကျောင်း ဖိမိုင်း သမိုင်းဝင် ဥယျာဉ် ရှိပါတယ်။",
    ),
    "Nakhon Sawan": (
        "Nakhon Sawan is home to Bueng Boraphet, the largest freshwater lake in Thailand.",
        "นครสวรรค์เป็นที่ตั้งของบึงบอระเพ็ด ทะเลสาบน้ำจืดที่ใหญ่ที่สุดในไทย",
        "နခွန် စဝမ်မှာ ထိုင်းရဲ့ အကြီးဆုံး ရေချိုအိုင် ဘွန်းဘော်ရာဖတ် ရှိပါတယ်။",
    ),
    "Nakhon Si Thammarat": (
        "Nakhon Si Thammarat is famous for Wat Phra Mahathat, a giant ancient stupa, and for shadow puppet plays.",
        "นครศรีธรรมราชมีชื่อเสียงจากวัดพระมหาธาตุ เจดีย์โบราณขนาดใหญ่ และหนังตะลุง",
        "နခွန် စီထမ်မရတ်ဟာ ရှေးဟောင်း စေတီကြီး ဝပ် ဖရား မဟာသတ်နဲ့ အရိပ်ရုပ်သေး ပွဲတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Nan": (
        "Nan is famous for Wat Phumin, a temple with beautiful murals of the 'whispering' lovers, and its quiet old city.",
        "น่านมีชื่อเสียงจากวัดภูมินทร์ ที่มีจิตรกรรมฝาผนัง 'ปู่ม่านย่าม่าน' กระซิบรัก และเมืองเก่าที่สงบ",
        "နန်းဟာ 'တိုးတိုးပြောနေတဲ့ ချစ်သူ' ပန်းချီတွေရှိတဲ့ ဝပ်ဖူမင်း ဘုရားကျောင်းနဲ့ တိတ်ဆိတ်တဲ့ မြို့ဟောင်းကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Narathiwat": (
        "Narathiwat is Thailand's southernmost province, known for Ao Manao beach and the Budo-Su-ngai Padi mountains.",
        "นราธิวาสเป็นจังหวัดใต้สุดของไทย มีหาดอ่าวมะนาวและเทือกเขาบูโด-สุไหงปาดี",
        "နရာထီဝပ်ဟာ ထိုင်းရဲ့ တောင်ဘက်အစွန်ဆုံး ပြည်နယ်ဖြစ်ပြီး အော် မာနောင် ကမ်းခြေနဲ့ ဘူဒို-ဆူไหง ပါဒီ တောင်တွေ ရှိပါတယ်။",
    ),
    "Nong Bua Lam Phu": (
        "Nong Bua Lam Phu is one of Thailand's newest provinces, created in 1993, in the northeast.",
        "หนองบัวลำภูเป็นหนึ่งในจังหวัดใหม่ที่สุดของไทย ตั้งขึ้นในปี พ.ศ. 2536 ในภาคตะวันออกเฉียงเหนือ",
        "နှောင်း ဘွာ လမ်ဖူဟာ ထိုင်းရဲ့ အသစ်ဆုံး ပြည်နယ်တွေထဲက တစ်ခုဖြစ်ပြီး ၁၉၉၃ ခုနှစ်မှာ ဖွဲ့စည်းခဲ့ပြီး အရှေ့မြောက်ပိုင်းမှာ ရှိပါတယ်။",
    ),
    "Nong Khai": (
        "Nong Khai is famous for the Thai-Lao Friendship Bridge and the Naga fireballs that rise from the Mekong River.",
        "หนองคายมีชื่อเสียงจากสะพานมิตรภาพไทย-ลาว และบั้งไฟพญานาคที่ลอยขึ้นจากแม่น้ำโขง",
        "နှောင်းခိုင်ဟာ ထိုင်း-လာအို ချစ်ကြည်ရေး တံတားနဲ့ မဲခေါင်မြစ်ထဲကနေ တက်လာတဲ့ နဂါး မီးလုံးတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Nonthaburi": (
        "Nonthaburi is famous for Koh Kret, a river island where Mon potters still make clay pots by hand.",
        "นนทบุรีมีชื่อเสียงจากเกาะเกร็ด เกาะกลางแม่น้ำที่ชาวมอญยังปั้นหม้อดินด้วยมือ",
        "နွန်းထဘူရီဟာ မွန် အိုးလုပ်သမားတွေ ရွှံ့အိုးကို လက်နဲ့ ပြုလုပ်နေဆဲ မြစ်ကျွန်း ကိုခရက်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Pathum Thani": (
        "Pathum Thani is famous for its lotus ponds — the lotus is the province flower.",
        "ปทุมธานีมีชื่อเสียงจากบึงบัว ดอกบัวเป็นดอกไม้ประจำจังหวัด",
        "ပထုန်ထာနီဟာ ကြာကန်တွေကြောင့် နာမည်ကြီးပါတယ် — ကြာပန်းဟာ ပြည်နယ်ရဲ့ ပန်းဖြစ်ပါတယ်။",
    ),
    "Pattani": (
        "Pattani is home to Krue Se Mosque, one of the oldest mosques in Thailand, over 400 years old.",
        "ปัตตานีเป็นที่ตั้งของมัสยิดกรือเซะ หนึ่งในมัสยิดเก่าแก่ที่สุดของไทย อายุกว่า 400 ปี",
        "ပတ္တာနီမှာ ထိုင်းရဲ့ အဟောင်းဆုံး ဗလီတွေထဲက တစ်ခု ဖြစ်တဲ့ နှစ် ၄၀၀ ကျော် သက်တမ်းရှိ ခရူးဆဲ ဗလီ ရှိပါတယ်။",
    ),
    "Phang Nga": (
        "Phang Nga Bay is famous for its tall limestone islands rising from green water, including James Bond Island.",
        "อ่าวพังงามีชื่อเสียงจากเกาะหินปูนสูงที่โผล่ขึ้นจากน้ำสีเขียว รวมถึงเกาะเจมส์บอนด์",
        "ဖမ်းငါ ပင်လယ်အော်ဟာ စိမ်းရောင် ရေထဲကနေ ထွက်နေတဲ့ ထုံးကျောက် ကျွန်းမြင့်တွေနဲ့ ဂျိမ်းစ်ဘွန်း ကျွန်းကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phatthalung": (
        "Phatthalung is famous for Thale Noi, a lake covered in pink lotus flowers and full of waterbirds.",
        "พัทลุงมีชื่อเสียงจากทะเลน้อย ทะเลสาบที่เต็มไปด้วยดอกบัวสีชมพูและนกน้ำ",
        "ဖတ်ထလွမ်ဟာ ပန်းရောင် ကြာပန်းတွေ ဖုံးလွှမ်းနေပြီး ရေငှက်တွေ ပြည့်နေတဲ့ သလဲနွိုင်း အိုင်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phayao": (
        "Phayao is famous for Kwan Phayao, a large lake in the middle of the city, and the lakeside Wat Si Khom Kham.",
        "พะเยามีชื่อเสียงจากกว๊านพะเยา ทะเลสาบใหญ่กลางเมือง และวัดศรีโคมคำริมกว๊าน",
        "ဖရားရောင်ဟာ မြို့လယ်က အိုင်ကြီး ကွမ်ဖရားရောင်နဲ့ အိုင်ကမ်းက ဝပ်စီခုန်ခမ်း ဘုရားကျောင်းကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phetchabun": (
        "Phetchabun is famous for Phu Thap Boek, a mountain of cabbage fields, and the sea of mist at Khao Kho.",
        "เพชรบูรณ์มีชื่อเสียงจากภูทับเบิก ภูเขาแห่งไร่กะหล่ำปลี และทะเลหมอกที่เขาค้อ",
        "ဖက်ချာဘွန်းဟာ ဂေါ်ဖီခင်းတွေ ပြည့်နေတဲ့ ဖူ သပ်ဘိုက် တောင်နဲ့ ခေါင်ခေါ် ရဲ့ မြူပင်လယ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phetchaburi": (
        "Phetchaburi is famous for Kaeng Krachan, Thailand's largest national park, and Khao Wang, a hilltop palace.",
        "เพชรบุรีมีชื่อเสียงจากแก่งกระจาน อุทยานแห่งชาติที่ใหญ่ที่สุดของไทย และเขาวัง พระราชวังบนยอดเขา",
        "ဖက်ချာဘူရီဟာ ထိုင်းရဲ့ အကြီးဆုံး အမျိုးသား ဥယျာဉ် ကဲန်ခရာချန်နဲ့ တောင်ထိပ်နန်းတော် ခေါင်ဝမ်း ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phichit": (
        "Phichit is home of the legend of Chalawan, a giant crocodile, and the lakes of Bueng Si Fai.",
        "พิจิตรเป็นบ้านของตำนานชาละวัน จระเข้ยักษ์ และบึงสีไฟ",
        "ဖီချစ်ဟာ ဧရာမ မိကျောင်း ချာလဝဏ် ဒဏ္ဍာရီနဲ့ ဘွန်းစီဖိုင် အိုင်တွေရဲ့ နေရာ ဖြစ်ပါတယ်။",
    ),
    "Phitsanulok": (
        "Phitsanulok is famous for Wat Phra Si Rattana Mahathat, home of the beautiful Phra Buddha Chinnarat image.",
        "พิษณุโลกมีชื่อเสียงจากวัดพระศรีรัตนมหาธาตุ ที่ประดิษฐานพระพุทธชินราชอันงดงาม",
        "ဖစ်ဆာနုလုပ်ဟာ လှပတဲ့ ဖရား ဗုဒ္ဓ ချိနရာတ် ရုပ်ပွားတော်ရှိတဲ့ ဝပ် ဖရား စီ ရတနာ မဟာသတ် ဘုရားကျောင်းကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phra Nakhon Si Ayutthaya": (
        "Ayutthaya was the capital of Siam for 400 years, and its temple ruins are a UNESCO World Heritage site.",
        "อยุธยาเคยเป็นราชธานีของสยามนาน 400 ปี ซากวัดโบราณเป็นมรดกโลกของยูเนสโก",
        "အယုဒ္ဓယဟာ နှစ် ၄၀၀ ကြာ စီယမ်ရဲ့ မြို့တော် ဖြစ်ခဲ့ပြီး ဘုရားကျောင်း အပျက်အစီးတွေဟာ ယူနက်စကို ကမ္ဘာ့အမွေအနှစ် ဖြစ်ပါတယ်။",
    ),
    "Phrae": (
        "Phrae is famous for its old teak houses and Phae Mueang Phi, a forest of strange mushroom-shaped earth pillars.",
        "แพร่มีชื่อเสียงจากบ้านไม้สักเก่าและแพะเมืองผี ป่าดินรูปเห็ดแปลกตา",
        "ဖရေးဟာ ကျွန်းသစ်အိမ်ဟောင်းတွေနဲ့ မှိုပုံ မြေတိုင်တွေ ထူးဆန်းစွာ ရှိတဲ့ ဖေး မွေ့ဖိ တောကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phuket": (
        "Phuket is Thailand's largest island, famous for Patong Beach and the Big Buddha on Nakkerd Hill.",
        "ภูเก็ตเป็นเกาะที่ใหญ่ที่สุดของไทย มีชื่อเสียงจากหาดป่าตองและพระใหญ่บนเขานาคเกิด",
        "ဖူးခက်ဟာ ထိုင်းရဲ့ အကြီးဆုံး ကျွန်းဖြစ်ပြီး ပတောင်း ကမ်းခြေနဲ့ နက်ကတ် တောင်ပေါ်က ဗုဒ္ဓရုပ်ပွားတော်ကြီးကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Prachin Buri": (
        "Prachin Buri is famous for traditional Thai herbal medicine at the Abhaibhubejhr Hospital.",
        "ปราจีนบุรีมีชื่อเสียงจากสมุนไพรไทยที่โรงพยาบาลเจ้าพระยาอภัยภูเบศร",
        "ပရာကျင်း ဘူရီဟာ အဘာသီဘူဘက် ဆေးရုံရဲ့ ရိုးရာ ထိုင်း ဆေးဖက်ဝင် အပင်တွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Prachuap Khiri Khan": (
        "Prachuap Khiri Khan is home to Hua Hin, Thailand's oldest beach resort, once the summer palace of kings.",
        "ประจวบคีรีขันธ์เป็นที่ตั้งของหัวหิน รีสอร์ทชายทะเลเก่าแก่ที่สุดของไทย เคยเป็นที่ประทับฤดูร้อนของพระมหากษัตริย์",
        "ပရာချွပ် ခီရီခမ်မှာ ထိုင်းရဲ့ အဟောင်းဆုံး ကမ်းခြေ အပန်းဖြေမြို့ ဟွာဟင် ရှိပြီး တစ်ချိန်က ဘုရင်တွေရဲ့ နွေရာသီ နန်းတော် ဖြစ်ခဲ့ပါတယ်။",
    ),
    "Ranong": (
        "Ranong is famous for its natural hot springs, and it is the narrowest part of Thailand on the Kra Isthmus.",
        "ระนองมีชื่อเสียงจากบ่อน้ำพุร้อนธรรมชาติ และเป็นจังหวัดที่แคบที่สุดของไทยบนคอคอดกระ",
        "ရနောင်းဟာ သဘာဝ ရေပူစမ်းတွေကြောင့် နာမည်ကြီးပြီး ခရား ရေလက်ကြားမှာ ထိုင်းရဲ့ အကျဉ်းဆုံး အစိတ်အပိုင်း ဖြစ်ပါတယ်။",
    ),
    "Ratchaburi": (
        "Ratchaburi is famous for the Damnoen Saduak floating market, where vendors sell from boats on the canals.",
        "ราชบุรีมีชื่อเสียงจากตลาดน้ำดำเนินสะดวก ที่พ่อค้าแม่ค้าพายเรือขายของตามคลอง",
        "ရာ့ချာဘူရီဟာ လှေပေါ်ကနေ ရောင်းချတဲ့ ဒမ်နန်း ဆာဒွပ် ရေပေါ်ဈေးကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Rayong": (
        "Rayong is the gateway to Koh Samet, a small island of white sand beaches.",
        "ระยองเป็นประตูสู่เกาะเสม็ด เกาะเล็กที่มีหาดทรายขาว",
        "ရယောင်းဟာ သဲဖြူ ကမ်းခြေတွေ ရှိတဲ့ ကျွန်းငယ် ကိုစမက်ဆီ သွားတဲ့ တံခါးဝ ဖြစ်ပါတယ်။",
    ),
    "Roi Et": (
        "Roi Et is home to the towering Phra Maha Chedi Chai Mongkhon, one of the tallest stupas in Thailand.",
        "ร้อยเอ็ดเป็นที่ตั้งของพระมหาเจดีย์ชัยมงคล เจดีย์สูงใหญ่ที่สุดแห่งหนึ่งของไทย",
        "ရွိုင်အက်မှာ ထိုင်းရဲ့ အမြင့်ဆုံး စေတီတွေထဲက တစ်ခု ဖြစ်တဲ့ ဖရား မဟာ စေတီ ချိုင်မွန်ခွန်း ရှိပါတယ်။",
    ),
    "Sa Kaeo": (
        "Sa Kaeo is famous for Pang Sida National Park, where hundreds of butterflies gather in the rainy season.",
        "สระแก้วมีชื่อเสียงจากอุทยานแห่งชาติปางสีดา ที่มีผีเสื้อหลายร้อยตัวในฤดูฝน",
        "ဆာကယ်ဟာ မိုးရာသီမှာ လိပ်ပြာတွေ ရာနဲ့ချီ စုဝေးတဲ့ ပန်ဆီဒါ အမျိုးသား ဥယျာဉ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Sakon Nakhon": (
        "Sakon Nakhon is famous for its Wax Castle Festival, when giant castles made of beeswax are paraded at the end of Buddhist Lent.",
        "สกลนครมีชื่อเสียงจากประเพณีแห่ปราสาทผึ้ง เมื่อปราสาทขี้ผึ้งยักษ์ถูกแห่ในวันออกพรรษา",
        "ဆာကွန် နခွန်ဟာ ဝါတွင်း ပြီးဆုံးချိန်မှာ ပျားဖယောင်းနဲ့ လုပ်ထားတဲ့ ဧရာမ ရဲတိုက်တွေ လှည့်လည်တဲ့ ဖယောင်းရဲတိုက် ပွဲတော်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Samut Prakan": (
        "Samut Prakan is home to the Ancient City, a huge open-air museum shaped like the map of Thailand.",
        "สมุทรปราการเป็นที่ตั้งของเมืองโบราณ พิพิธภัณฑ์กลางแจ้งขนาดใหญ่รูปแผนที่ประเทศไทย",
        "စမွတ် ပရာကန်မှာ ထိုင်းမြေပုံပုံစံ ရှိတဲ့ ကြီးမားတဲ့ ပြင်ပ ပြတိုက် ရှေးဟောင်းမြို့ ရှိပါတယ်။",
    ),
    "Samut Sakhon": (
        "Samut Sakhon is home to Mahachai, Thailand's largest seafood market.",
        "สมุทรสาครเป็นที่ตั้งของมหาชัย ตลาดอาหารทะเลที่ใหญ่ที่สุดของไทย",
        "စမွတ် စခွန်မှာ ထိုင်းရဲ့ အကြီးဆုံး ပင်လယ်စာ ဈေး မဟာချိုင်း ရှိပါတယ်။",
    ),
    "Samut Songkhram": (
        "Samut Songkhram is famous for the Maeklong Railway Market, where stalls fold away when the train passes, and Amphawa floating market.",
        "สมุทรสงครามมีชื่อเสียงจากตลาดร่มหุบ ที่แผงขายของหุบลงเมื่อรถไฟผ่าน และตลาดน้ำอัมพวา",
        "စမွတ် စွန်ခရမ်ဟာ ရထားဖြတ်သွားရင် ဆိုင်တွေ ခေါက်သိမ်းရတဲ့ မဲကလောင်း ရထားဈေးနဲ့ အမ်ဖဝါ ရေပေါ်ဈေးကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Saraburi": (
        "Saraburi is famous for Wat Phra Phutthabat, the Temple of the Buddha's Footprint, and its sunflower fields.",
        "สระบุรีมีชื่อเสียงจากวัดพระพุทธบาท วัดรอยพระพุทธบาท และทุ่งทานตะวัน",
        "စရာဘူရီဟာ ဗုဒ္ဓခြေတော်ရာ ဘုရားကျောင်း ဝပ်ဖရားဖွတ်ထဘတ်နဲ့ နေကြာခင်းတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Satun": (
        "Satun is famous for Koh Lipe, a tiny island with clear blue water, and Tarutao National Park.",
        "สตูลมีชื่อเสียงจากเกาะหลีเป๊ะ เกาะเล็กที่มีน้ำทะเลใส และอุทยานแห่งชาติตะรุเตา",
        "စတူးန်ဟာ ကြည်လင်တဲ့ အပြာရောင် ရေရှိတဲ့ ကျွန်းငယ် ကိုလီပေ့နဲ့ တရူတောင် အမျိုးသား ဥယျာဉ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Si Sa Ket": (
        "Si Sa Ket is home to Khao Phra Wihan, an ancient Khmer temple on a cliff on the Cambodian border.",
        "ศรีสะเกษเป็นที่ตั้งของเขาพระวิหาร ปราสาทขอมโบราณบนหน้าผาชายแดนกัมพูชา",
        "စီစကက်မှာ ကမ္ဘောဒီးယား နယ်စပ်က ချောက်ကမ်းပါးပေါ်က ရှေးဟောင်း ခမာ ဘုရားကျောင်း ခေါင် ဖရား ဝိဟန် ရှိပါတယ်။",
    ),
    "Sing Buri": (
        "Sing Buri is famous for Khai Bang Rachan, a village whose people bravely fought the Burmese army in 1765.",
        "สิงห์บุรีมีชื่อเสียงจากค่ายบางระจัน หมู่บ้านที่ชาวบ้านต่อสู้กับพม่าอย่างกล้าหาญในปี พ.ศ. 2308",
        "စင်ဘူရီဟာ ၁၇၆၅ ခုနှစ်မှာ မြန်မာတပ်ကို ရဲရင့်စွာ တိုက်ခိုက်ခဲ့တဲ့ ခါင်ဘန်ရာချန် ရွာကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Songkhla": (
        "Songkhla is home to Songkhla Lake, the largest lake in Thailand, and the busy city of Hat Yai.",
        "สงขลาเป็นที่ตั้งของทะเลสาบสงขลา ทะเลสาบที่ใหญ่ที่สุดในไทย และเมืองหาดใหญ่",
        "စွန်ခလာမှာ ထိုင်းရဲ့ အကြီးဆုံး အိုင် စွန်ခလာ အိုင်နဲ့ လူစည်ကားတဲ့ ဟတ်ရိုင်း မြို့ ရှိပါတယ်။",
    ),
    "Sukhothai": (
        "Sukhothai was the first capital of Thailand, and its Historical Park is a UNESCO World Heritage site.",
        "สุโขทัยเคยเป็นราชธานีแห่งแรกของไทย อุทยานประวัติศาสตร์เป็นมรดกโลกของยูเนสโก",
        "စူခိုထိုင်းဟာ ထိုင်းရဲ့ ပထမဆုံး မြို့တော် ဖြစ်ခဲ့ပြီး သမိုင်းဝင် ဥယျာဉ်ဟာ ယူနက်စကို ကမ္ဘာ့အမွေအနှစ် ဖြစ်ပါတယ်။",
    ),
    "Suphan Buri": (
        "Suphan Buri is famous for the Don Chedi monument, marking King Naresuan's great elephant battle.",
        "สุพรรณบุรีมีชื่อเสียงจากอนุสรณ์ดอนเจดีย์ ที่ระลึกถึงการชนช้างของสมเด็จพระนเรศวร",
        "စူဖန်ဘူရီဟာ ဘုရင် နရေဆွမ် ရဲ့ ဆင်တိုက်ပွဲကြီးကို အမှတ်ရစေတဲ့ ဒွန်စိတီ အထိမ်းအမှတ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Surat Thani": (
        "Surat Thani is the gateway to Koh Samui and Koh Phangan, famous islands in the Gulf of Thailand.",
        "สุราษฎร์ธานีเป็นประตูสู่เกาะสมุยและเกาะพะงัน เกาะชื่อดังในอ่าวไทย",
        "စူရတ် ထာနီဟာ ထိုင်းပင်လယ်ကွေ့ထဲက နာမည်ကျော် ကျွန်းတွေ ဖြစ်တဲ့ ကိုစမွေ့နဲ့ ကိုဖငန်း ဆီ သွားတဲ့ တံခါးဝ ဖြစ်ပါတယ်။",
    ),
    "Surin": (
        "Surin is famous for its annual Elephant Round-up, when hundreds of elephants perform in the stadium.",
        "สุรินทร์มีชื่อเสียงจากงานช้างประจำปี ที่ช้างหลายร้อยเชือกแสดงในสนาม",
        "စူရင်းဟာ ဆင်တွေ ရာနဲ့ချီ ကွင်းထဲမှာ ဖျော်ဖြေတဲ့ နှစ်စဉ် ဆင်ပွဲကြီးကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Tak": (
        "Tak is home to Thi Lo Su, the largest waterfall in Thailand, hidden in the forests of Umphang.",
        "ตากเป็นที่ตั้งของน้ำตกทีลอซู น้ำตกที่ใหญ่ที่สุดในไทย ซ่อนอยู่ในป่าอุ้มผาง",
        "တက်မှာ ထိုင်းရဲ့ အကြီးဆုံး ရေတံခွန် တီလိုဆူး ရှိပြီး အွမ်ဖန်း တောထဲမှာ ပုန်းနေပါတယ်။",
    ),
    "Trang": (
        "Trang is famous for the Emerald Cave on Koh Mook, a sea cave with a hidden white-sand beach inside.",
        "ตรังมีชื่อเสียงจากถ้ำมรกตบนเกาะมุก ถ้ำทะเลที่มีหาดทรายขาวซ่อนอยู่ข้างใน",
        "ထရင်္ဂါဟာ အထဲမှာ သဲဖြူ ကမ်းခြေ ပုန်းနေတဲ့ ကိုမုတ် ကျွန်းက မြစိမ်းရောင် လှိုဏ်ဂူကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Trat": (
        "Trat is home to Koh Chang, Thailand's second-largest island, with waterfalls and jungle-covered mountains.",
        "ตราดเป็นที่ตั้งของเกาะช้าง เกาะที่ใหญ่เป็นอันดับสองของไทย มีน้ำตกและภูเขาป่า",
        "ထရတ်မှာ ထိုင်းရဲ့ ဒုတိယအကြီးဆုံး ကျွန်း ကိုချန်း ရှိပြီး ရေတံခွန်နဲ့ တောဖုံးနေတဲ့ တောင်တွေ ရှိပါတယ်။",
    ),
    "Ubon Ratchathani": (
        "Ubon Ratchathani is famous for Pha Taem, cliffs with 3,000-year-old rock paintings, and its giant candle festival.",
        "อุบลราชธานีมีชื่อเสียงจากผาแต้ม หน้าผาที่มีภาพเขียนสีอายุ 3,000 ปี และงานแห่เทียนพรรษายักษ์",
        "အူဘွန် ရာ့ချာထာနီဟာ နှစ် ၃၀၀၀ သက်တမ်းရှိ ကျောက်ဂူ ပန်းချီတွေရှိတဲ့ ဖာတဲန်း ချောက်ကမ်းပါးနဲ့ ဖယောင်းတိုင်ကြီး ပွဲတော်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Udon Thani": (
        "Udon Thani is famous for the Red Lotus Lake, where thousands of pink lotus flowers bloom, and Ban Chiang, a UNESCO site.",
        "อุดรธานีมีชื่อเสียงจากทะเลบัวแดง ที่ดอกบัวสีชมพูบานนับหมื่นดอก และบ้านเชียง มรดกโลก",
        "အူဒွန် ထာနီဟာ ပန်းရောင် ကြာပန်း ထောင်နဲ့ချီ ပွင့်တဲ့ ရေကန်နီနဲ့ ယူနက်စကို နေရာ ဘန်ချန်းကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Uthai Thani": (
        "Uthai Thani is home to Huai Kha Khaeng Wildlife Sanctuary, a UNESCO World Heritage forest full of wild animals.",
        "อุทัยธานีเป็นที่ตั้งของเขตรักษาพันธุ์สัตว์ป่าห้วยขาแข้ง มรดกโลก ป่าที่เต็มไปด้วยสัตว์ป่า",
        "အူထိုင်းထာနီမှာ ယူနက်စကို ကမ္ဘာ့အမွေအနှစ် တောရိုင်းတိရစ္ဆာန်တွေ ပြည့်နေတဲ့ ဟွေခါးခင် တောရိုင်း ထိန်းသိမ်းရေးနယ် ရှိပါတယ်။",
    ),
    "Uttaradit": (
        "Uttaradit is home to the largest teak tree in the world, over 1,500 years old.",
        "อุตรดิตถ์เป็นที่ตั้งของต้นสักที่ใหญ่ที่สุดในโลก อายุกว่า 1,500 ปี",
        "အွတ်တရာဒစ်မှာ နှစ် ၁၅၀၀ ကျော် သက်တမ်းရှိ ကမ္ဘာ့အကြီးဆုံး ကျွန်းသစ်ပင် ရှိပါတယ်။",
    ),
    "Yala": (
        "Yala is famous for Betong town and the Ai Yerweng sea of mist, where a glass skywalk hangs over the clouds.",
        "ยะลามีชื่อเสียงจากอำเภอเบตงและทะเลหมอกอัยเยอร์เวง ที่มีสกายวอล์กกระจกเหนือเมฆ",
        "ယလာဟာ ဘီတောင်းမြို့နဲ့ တိမ်တွေအပေါ်မှာ မှန်တံတားရှိတဲ့ အိုင်ယာဝင်း မြူပင်လယ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Yasothon": (
        "Yasothon is famous for its Rocket Festival, when giant homemade rockets are fired into the sky to ask for rain.",
        "ยโสธรมีชื่อเสียงจากงานบุญบั้งไฟ ที่จรวดทำมือยักษ์ถูกยิงขึ้นฟ้าเพื่อขอฝน",
        "ယစိုးထွန်ဟာ မိုးရွာဖို့ တောင်းပြီး ကြီးမားတဲ့ လက်လုပ် ဒုံးပျံတွေ ကောင်းကင်ကို ပစ်လွှတ်တဲ့ ဘွန်းဘင်ဖိုင် ဒုံးပျံ ပွဲတော်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
}


# Specific facts for famous districts, keyed by English district name.
# Only used when that district is a playable stage.
DISTRICT_FACTS: dict[str, tuple[str, str, str]] = {
    "Mueang Chiang Mai": (
        "The old city of Chiang Mai is ringed by a moat and walls, and Tha Phae Gate is its famous main gate.",
        "เมืองเก่าเชียงใหม่ล้อมรอบด้วยคูเมืองและกำแพง ประตูท่าแพเป็นประตูหลักที่มีชื่อเสียง",
        "ချင်းမိုင် မြို့ဟောင်းကို မြောင်းနဲ့ မြို့ရိုးတွေ ဝိုင်းထားပြီး သဖေး တံခါးဟာ နာမည်ကျော် အဓိက တံခါး ဖြစ်ပါတယ်။",
    ),
    "Mueang Chiang Rai": (
        "Wat Rong Khun, the White Temple, is covered in white glass that sparkles in the sun.",
        "วัดร่องขุ่น วัดสีขาว ประดับด้วยกระจกสีขาวระยิบระยับในแสงแดด",
        "ဝပ်ရောင်ခွန်း ဘုရားဖြူဟာ နေရောင်ထဲမှာ တောက်ပတဲ့ မှန်ဖြူတွေနဲ့ ဖုံးထားပါတယ်။",
    ),
    "Mueang Phuket": (
        "Phuket Old Town is famous for its colourful Sino-Portuguese shophouses.",
        "เมืองเก่าภูเก็ตมีชื่อเสียงจากอาคารชิโนโปรตุกีสสีสันสดใส",
        "ဖူးခက် မြို့ဟောင်းဟာ ရောင်စုံတဲ့ တရုတ်-ပေါ်တူဂီ ဆိုင်အိမ်တွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Kathu": (
        "Patong Beach in Kathu is the busiest beach in Phuket, famous for its nightlife.",
        "หาดป่าตองในกะทู้เป็นหาดที่คึกคักที่สุดในภูเก็ต มีชื่อเสียงด้านชีวิตยามค่ำคืน",
        "ကထုမြို့နယ်က ပတောင်း ကမ်းခြေဟာ ဖူးခက်ရဲ့ အစည်ကားဆုံး ကမ်းခြေဖြစ်ပြီး ညဘဝကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Mueang Krabi": (
        "Railay Beach can only be reached by boat, because tall cliffs cut it off from the land.",
        "หาดไร่เลย์ไปถึงได้ทางเรือเท่านั้น เพราะหน้าผาสูงกั้นจากแผ่นดิน",
        "ရိုင်လေး ကမ်းခြေကို လှေနဲ့ပဲ သွားလို့ရပါတယ် — တောင်မတ်မတ်တွေက ကုန်းမြေနဲ့ ပိတ်ထားလို့ပါ။",
    ),
    "Ko Samui": (
        "Koh Samui is famous for its palm-lined beaches and the Big Buddha statue at Wat Phra Yai.",
        "เกาะสมุยมีชื่อเสียงจากหาดทรายเรียงรายด้วยต้นมะพร้าวและพระใหญ่ที่วัดพระใหญ่",
        "ကိုစမွေ့ဟာ အုန်းပင်တွေ စီတန်းနေတဲ့ ကမ်းခြေတွေနဲ့ ဝပ်ဖရားရိုင်းက ဗုဒ္ဓရုပ်ပွားတော်ကြီးကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Ko Pha Ngan": (
        "Koh Phangan is famous for its Full Moon Party, when thousands of people dance on Haad Rin beach, and nearby Koh Tao is one of the best places in the world to learn scuba diving.",
        "เกาะพะงันมีชื่อเสียงจากฟูลมูนปาร์ตี้ ที่ผู้คนนับพันเต้นรำบนหาดริ้น และเกาะเต่าใกล้ๆ เป็นหนึ่งในสถานที่เรียนดำน้ำที่ดีที่สุดในโลก",
        "ကိုဖငန်းဟာ လပြည့်ညမှာ လူထောင်နဲ့ချီ ဟတ်ရင်း ကမ်းခြေမှာ ကခုန်တဲ့ လပြည့်ပွဲကြောင့် နာမည်ကြီးပြီး အနီးက ကိုတောင်ဟာ ကမ္ဘာမှာ စကူဘာ ငုပ်သင်ဖို့ အကောင်းဆုံး နေရာတွေထဲက တစ်ခု ဖြစ်ပါတယ်။",
    ),
    "Bang Lamung": (
        "Pattaya in Bang Lamung is famous for its long beach road and its busy nightlife.",
        "พัทยาในบางละมุงมีชื่อเสียงจากถนนเลียบหาดยาวและชีวิตยามค่ำคืนที่คึกคัก",
        "ဘန်လမွန်းမြို့နယ်က ပတ္တရားဟာ ရှည်လျားတဲ့ ကမ်းခြေလမ်းနဲ့ စည်ကားတဲ့ ညဘဝကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Hua Hin": (
        "Hua Hin was Thailand's first beach resort, and kings built a summer palace here.",
        "หัวหินเป็นรีสอร์ทชายทะเลแห่งแรกของไทย พระมหากษัตริย์สร้างพระราชวังฤดูร้อนที่นี่",
        "ဟွာဟင်ဟာ ထိုင်းရဲ့ ပထမဆုံး ကမ်းခြေ အပန်းဖြေမြို့ ဖြစ်ပြီး ဘုရင်တွေ နွေရာသီ နန်းတော် ဆောက်ခဲ့ပါတယ်။",
    ),
    "Mueang Kanchanaburi": (
        "The Bridge over the River Kwai was built during World War II and is now a famous landmark.",
        "สะพานข้ามแม่น้ำแควสร้างขึ้นในสมัยสงครามโลกครั้งที่สอง และเป็นแลนด์มาร์กชื่อดัง",
        "ကွိုင်မြစ်ပေါ်က တံတားကို ဒုတိယ ကမ္ဘာစစ်အတွင်းမှာ ဆောက်ခဲ့ပြီး အခု နာမည်ကျော် အထင်ကရ နေရာ ဖြစ်ပါတယ်။",
    ),
    "Sangkhla Buri": (
        "Sangkhla Buri has the Mon Bridge, the longest wooden bridge in Thailand, crossing the lake to a Mon village.",
        "สังขละบุรีมีสะพานมอญ สะพานไม้ที่ยาวที่สุดในไทย ข้ามทะเลสาบไปยังหมู่บ้านมอญ",
        "ဆံခလာ ဘူရီမှာ ထိုင်းရဲ့ အရှည်ဆုံး သစ်သားတံတား မွန် တံတား ရှိပြီး အိုင်ကို ဖြတ်ပြီး မွန် ရွာဆီ သွားပါတယ်။",
    ),
    "Phra Nakhon Si Ayutthaya": (
        "Wat Chaiwatthanaram is one of the most beautiful temples in Ayutthaya, built in Khmer style on the river bank.",
        "วัดไชยวัฒนารามเป็นหนึ่งในวัดที่สวยที่สุดในอยุธยา สร้างแบบขอมริมแม่น้ำ",
        "ဝပ်ချိုင်း ဝတ်ထနာရမ်ဟာ အယုဒ္ဓယရဲ့ အလှဆုံး ဘုရားကျောင်းတွေထဲက တစ်ခုဖြစ်ပြီး မြစ်ကမ်းမှာ ခမာ ပုံစံနဲ့ ဆောက်ထားပါတယ်။",
    ),
    "Mueang Sukhothai": (
        "Wat Mahathat in Sukhothai Historical Park has a famous Buddha head wrapped in the roots of a tree.",
        "วัดมหาธาตุในอุทยานประวัติศาสตร์สุโขทัยมีเศียรพระพุทธรูปที่รากไม้พันรอบอย่างมีชื่อเสียง",
        "စူခိုထိုင်း သမိုင်းဝင် ဥယျာဉ်က ဝပ်မဟာသတ်မှာ သစ်မြစ်တွေ ပတ်ထားတဲ့ ဗုဒ္ဓ ဦးခေါင်းတော် နာမည်ကြီး ရှိပါတယ်။",
    ),
    "Mueang Phitsanulok": (
        "Phra Buddha Chinnarat is said to be the most beautiful Buddha image in Thailand.",
        "พระพุทธชินราชได้รับการยกย่องว่าเป็นพระพุทธรูปที่งดงามที่สุดในไทย",
        "ဖရား ဗုဒ္ဓ ချိနရာတ်ဟာ ထိုင်းရဲ့ အလှဆုံး ဗုဒ္ဓရုပ်ပွားတော် ဖြစ်တယ်လို့ ဆိုကြပါတယ်။",
    ),
    "Mueang Lampang": (
        "Wat Phra That Lampang Luang is a beautiful wooden temple over 500 years old, with a famous upside-down reflection of the stupa.",
        "วัดพระธาตุลำปางหลวงเป็นวัดไม้เก่าแก่กว่า 500 ปี มีภาพสะท้อนกลับหัวของพระธาตุที่มีชื่อเสียง",
        "ဝပ်ဖရားသတ် လမ်ပန်လွမ်းဟာ နှစ် ၅၀၀ ကျော် သက်တမ်းရှိ လှပတဲ့ သစ်သား ဘုရားကျောင်းဖြစ်ပြီး စေတီရဲ့ ပြောင်းပြန် အရိပ်ပုံ နာမည်ကြီး ရှိပါတယ်။",
    ),
    "Pai": (
        "Pai is a small mountain town famous for its hot springs, waterfalls and relaxed cafés.",
        "ปายเป็นเมืองเล็กบนภูเขา มีชื่อเสียงจากน้ำพุร้อน น้ำตก และคาเฟ่บรรยากาศสบาย",
        "ပိုင်ဟာ ရေပူစမ်း၊ ရေတံခွန်နဲ့ သက်တောင့်သက်သာ ကော်ဖီဆိုင်တွေကြောင့် နာမည်ကြီးတဲ့ တောင်ပေါ်မြို့ငယ် ဖြစ်ပါတယ်။",
    ),
    "Mueang Mae Hong Son": (
        "Wat Phra That Doi Kong Mu sits on a hill above Mae Hong Son, with a view over the whole town and the misty mountains.",
        "วัดพระธาตุดอยกองมูตั้งอยู่บนเนินเหนือแม่ฮ่องสอน มองเห็นทั้งเมืองและภูเขาหมอก",
        "ဝပ်ဖရားသတ် ဒေါ်ကုန်မူ ဟာ မယ်ဟောင်ဆွန် အပေါ်က တောင်ကုန်းပေါ်မှာ တည်ရှိပြီး မြို့တစ်ခုလုံးနဲ့ မြူဆိုင်းနေတဲ့ တောင်တွေကို မြင်ရပါတယ်။",
    ),
    "Mueang Nan": (
        "Wat Phumin is famous for its murals, including the 'whispering lovers' who seem to whisper secrets to each other.",
        "วัดภูมินทร์มีชื่อเสียงจากจิตรกรรมฝาผนัง รวมถึง 'ปู่ม่านย่าม่าน' ที่กระซิบรักกัน",
        "ဝပ်ဖူမင်းဟာ ပန်းချီတွေကြောင့် နာမည်ကြီးပြီး 'တိုးတိုးပြောနေတဲ့ ချစ်သူ' တွေ အချင်းချင်း လျှို့ဝှက်ချက် ပြောနေပုံရပါတယ်။",
    ),
    "Mueang Phrae": (
        "Phrae old town is full of teak mansions built by traders long ago, like the Wongburi House.",
        "เมืองเก่าแพร่เต็มไปด้วยคฤหาสน์ไม้สักของพ่อค้าในอดีต เช่น บ้านวงศ์บุรี",
        "ဖရေး မြို့ဟောင်းမှာ ရှေးကုန်သည်တွေ ဆောက်ခဲ့တဲ့ ကျွန်းသစ် အိမ်ကြီးတွေ ပြည့်နေပြီး ဝမ်ဘူရီ အိမ် အပါအဝင် ဖြစ်ပါတယ်။",
    ),
    "Mueang Uttaradit": (
        "The largest teak tree in the world grows here — it is more than 1,500 years old and 47 metres tall.",
        "ต้นสักที่ใหญ่ที่สุดในโลกอยู่ที่นี่ อายุกว่า 1,500 ปี สูง 47 เมตร",
        "ကမ္ဘာ့အကြီးဆုံး ကျွန်းသစ်ပင်ဟာ ဒီမှာ ပေါက်နေပြီး နှစ် ၁၅၀၀ ကျော် သက်တမ်းရှိကာ ၄၇ မီတာ မြင့်ပါတယ်။",
    ),
    "Um Phang": (
        "Thi Lo Su is the largest waterfall in Thailand — water falls in steps down a jungle cliff.",
        "น้ำตกทีลอซูเป็นน้ำตกที่ใหญ่ที่สุดในไทย น้ำไหลเป็นขั้นลงหน้าผาในป่า",
        "တီလိုဆူး ဟာ ထိုင်းရဲ့ အကြီးဆုံး ရေတံခွန်ဖြစ်ပြီး တောထဲက ချောက်ကမ်းပါးပေါ်မှာ အဆင့်ဆင့် ကျဆင်းပါတယ်။",
    ),
    "Phimai": (
        "Phimai Historical Park is the largest Khmer temple in Thailand, built 1,000 years ago.",
        "ปราสาทหินพิมายเป็นปราสาทขอมใหญ่ที่สุดในไทย สร้างเมื่อ 1,000 ปีก่อน",
        "ဖိမိုင်း သမိုင်းဝင် ဥယျာဉ်ဟာ ထိုင်းရဲ့ အကြီးဆုံး ခမာ ဘုရားကျောင်းဖြစ်ပြီး နှစ် ၁၀၀၀ အကြာက ဆောက်ခဲ့ပါတယ်။",
    ),
    "Pak Chong": (
        "Khao Yai National Park, near Pak Chong, is Thailand's first national park and home to wild elephants.",
        "อุทยานแห่งชาติเขาใหญ่ใกล้ปากช่อง เป็นอุทยานแห่งชาติแห่งแรกของไทย และเป็นที่อยู่ของช้างป่า",
        "ပတ်ချောင်း အနီးက ခေါင်ရိုင်း အမျိုးသား ဥယျာဉ်ဟာ ထိုင်းရဲ့ ပထမဆုံး အမျိုးသား ဥယျာဉ်ဖြစ်ပြီး တောဆင်တွေ နေထိုင်ပါတယ်။",
    ),
    "Phu Wiang": (
        "Dinosaur bones were found at Phu Wiang, and a museum there shows the giant creatures that lived here.",
        "พบกระดูกไดโนเสาร์ที่ภูเวียง และพิพิธภัณฑ์ที่นั่นจัดแสดงสัตว์ยักษ์ที่เคยอาศัยอยู่",
        "ဖူ ဝိယန်းမှာ ဒိုင်နိုဆော အရိုးတွေ တွေ့ခဲ့ပြီး ပြတိုက်မှာ ဒီမှာ နေထိုင်ခဲ့တဲ့ ဧရာမ သတ္တဝါတွေကို ပြသထားပါတယ်။",
    ),
    "Kumphawapi": (
        "The Red Lotus Lake in Kumphawapi is covered in pink lotus flowers every winter morning.",
        "ทะเลบัวแดงที่กุมภวาปีเต็มไปด้วยดอกบัวสีชมพูทุกเช้าฤดูหนาว",
        "ကွမ်ဖဝါပီရဲ့ ရေကန်နီမှာ ဆောင်းရာသီ မနက်တိုင်း ပန်းရောင် ကြာပန်းတွေ ပြည့်နေပါတယ်။",
    ),
    "Mueang Sakon Nakhon": (
        "During the Wax Castle Festival, people parade giant castles made of beeswax through the town.",
        "ในงานแห่ปราสาทผึ้ง ผู้คนแห่ปราสาทขี้ผึ้งยักษ์ไปทั่วเมือง",
        "ဖယောင်းရဲတိုက် ပွဲတော်အတွင်းမှာ လူတွေက ပျားဖယောင်းနဲ့ လုပ်ထားတဲ့ ဧရာမ ရဲတိုက်တွေကို မြို့ထဲမှာ လှည့်လည်ပါတယ်။",
    ),
    "Mueang Nong Khai": (
        "On some nights, glowing fireballs rise from the Mekong River — people call them Naga fireballs.",
        "บางคืนมีลูกไฟลอยขึ้นจากแม่น้ำโขง ผู้คนเรียกว่าบั้งไฟพญานาค",
        "အချို့ညတွေမှာ တောက်ပတဲ့ မီးလုံးတွေ မဲခေါင်မြစ်ထဲကနေ တက်လာပြီး လူတွေက နဂါး မီးလုံးလို့ ခေါ်ကြပါတယ်။",
    ),
    "Mueang Ubon Ratchathani": (
        "At the Candle Festival, artists carve giant candles into scenes from Buddhist stories.",
        "ในงานแห่เทียนพรรษา ช่างแกะสลักเทียนยักษ์เป็นฉากจากพุทธประวัติ",
        "ဖယောင်းတိုင် ပွဲတော်မှာ ပန်းပုသမားတွေက ဧရာမ ဖယောင်းတိုင်တွေကို ဗုဒ္ဓ ဇာတ်တော်တွေအဖြစ် ထွင်းထုကြပါတယ်။",
    ),
    "Khong Chiam": (
        "Pha Taem cliffs have rock paintings made 3,000 years ago by people who lived here long before Thailand existed.",
        "ผาแต้มมีภาพเขียนสีอายุกว่า 3,000 ปี วาดโดยผู้คนที่อาศัยอยู่ก่อนประเทศไทยจะก่อตั้ง",
        "ဖာတဲန်း ချောက်ကမ်းပါးမှာ ထိုင်းနိုင်ငံ မတည်ထောင်ခင်က နေထိုင်ခဲ့တဲ့ လူတွေ ရေးဆွဲခဲ့တဲ့ နှစ် ၃၀၀၀ သက်တမ်းရှိ ကျောက်ဂူ ပန်းချီတွေ ရှိပါတယ်။",
    ),
    "Kantharalak": (
        "Khao Phra Wihan is an ancient Khmer temple on a cliff, looking out over Cambodia.",
        "เขาพระวิหารเป็นปราสาทขอมโบราณบนหน้าผา มองเห็นกัมพูชา",
        "ခေါင် ဖရား ဝိဟန် ဟာ ကမ္ဘောဒီးယားကို မြင်ရတဲ့ ချောက်ကမ်းပါးပေါ်က ရှေးဟောင်း ခမာ ဘုရားကျောင်း ဖြစ်ပါတယ်။",
    ),
    "Chaloem Phra Kiat": (
        "Phanom Rung was built so the rising sun shines through all fifteen doorways on the equinox.",
        "ปราสาทพนมรุ้งสร้างให้แสงอาทิตย์ขึ้นส่องผ่านประตูทั้งสิบห้าบานในวันวิษุวัต",
        "ဖနွမ်ရွန်းကို နေထွက်ချိန်မှာ နေရောင်ခြည်က တံခါး ၁၅ ချပ်လုံးကို ဖြတ်ပြီး ထွန်းလင်းအောင် ဆောက်ထားပါတယ်။",
    ),
    "Mueang Surin": (
        "Surin's Elephant Round-up brings hundreds of elephants together to play football and parade.",
        "งานช้างสุรินทร์นำช้างหลายร้อยเชือกมาร่วมเตะฟุตบอลและเดินขบวน",
        "စူရင်း ဆင်ပွဲမှာ ဆင်တွေ ရာနဲ့ချီ စုဝေးပြီး ဘောလုံး ကစားကာ လှည့်လည်ကြပါတယ်။",
    ),
    "Nong Phok": (
        "Phra Maha Chedi Chai Mongkhon is a huge white stupa with golden decorations, one of the tallest in Thailand.",
        "พระมหาเจดีย์ชัยมงคลเป็นเจดีย์สีขาวขนาดใหญ่ประดับทอง หนึ่งในเจดีย์ที่สูงที่สุดในไทย",
        "ဖရား မဟာ စေတီ ချိုင်မွန်ခွန်းဟာ ရွှေအလှဆင်ထားတဲ့ အဖြူရောင် စေတီကြီးဖြစ်ပြီး ထိုင်းရဲ့ အမြင့်ဆုံး စေတီတွေထဲက တစ်ခု ဖြစ်ပါတယ်။",
    ),
    "Mueang Yasothon": (
        "The Rocket Festival fires giant homemade rockets into the sky to ask the rain gods for rain.",
        "งานบุญบั้งไฟยิงจรวดทำมือยักษ์ขึ้นฟ้าเพื่อขอฝนจากเทวดา",
        "ဘွန်းဘင်ဖိုင် ဒုံးပျံ ပွဲတော်မှာ မိုးရွာဖို့ တောင်းပြီး လက်လုပ် ဒုံးပျံကြီးတွေကို ကောင်းကင်ကို ပစ်လွှတ်ပါတယ်။",
    ),
    "Mueang Chanthaburi": (
        "Chanthaburi's gem street is one of the most famous places in the world to buy and sell rubies and sapphires.",
        "ถนนพลอยจันทบุรีเป็นหนึ่งในสถานที่ซื้อขายทับทิมและไพลินที่มีชื่อเสียงที่สุดในโลก",
        "ချန်ထဘူရီရဲ့ ကျောက်မျက်လမ်းဟာ ပတ္တမြားနဲ့ နီလာတွေ ဝယ်ရောင်းဖို့ ကမ္ဘာမှာ အကျော်ကြားဆုံး နေရာတွေထဲက တစ်ခု ဖြစ်ပါတယ်။",
    ),
    "Ko Chang": (
        "Koh Chang is Thailand's second-largest island, with jungle mountains, waterfalls and white beaches.",
        "เกาะช้างเป็นเกาะที่ใหญ่เป็นอันดับสองของไทย มีภูเขาป่า น้ำตก และหาดทรายขาว",
        "ကိုချန်းဟာ ထိုင်းရဲ့ ဒုတိယအကြီးဆုံး ကျွန်းဖြစ်ပြီး တောတောင်၊ ရေတံခွန်နဲ့ သဲဖြူ ကမ်းခြေတွေ ရှိပါတယ်။",
    ),
    "Mueang Phetchaburi": (
        "Khao Wang is a hilltop palace with white temples and cheeky monkeys that live around it.",
        "เขาวังเป็นพระราชวังบนยอดเขาที่มีวัดสีขาวและลิงซุกซนอาศัยอยู่รอบ",
        "ခေါင်ဝမ်းဟာ ဘုရားကျောင်းဖြူတွေနဲ့ ပတ်ဝန်းကျင်မှာ နေထိုင်တဲ့ ဆော့တတ်တဲ့ မျောက်တွေရှိတဲ့ တောင်ထိပ် နန်းတော် ဖြစ်ပါတယ်။",
    ),
    "Khao Kho": (
        "Khao Kho is famous for its sea of mist, which fills the valleys in the early morning.",
        "เขาค้อมีชื่อเสียงจากทะเลหมอกที่เต็มหน้าผาในยามเช้า",
        "ခေါင်ခေါ်ဟာ မနက်စောစောမှာ တောင်ကြားတွေ ပြည့်နေတဲ့ မြူပင်လယ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Phu Kradueng": (
        "Phu Kradueng is a flat-topped mountain that hikers climb for sunset views over the forest.",
        "ภูกระดึงเป็นภูเขาหัวตัดที่นักเดินป่าปีนขึ้นไปชมพระอาทิตย์ตกเหนือป่า",
        "ဖူ ကရာဒိန်းဟာ တောင်တက်သမားတွေ တောအပေါ်မှာ နေဝင်ချိန် ကြည့်ဖို့ တက်ရတဲ့ ထိပ်ပြား တောင် ဖြစ်ပါတယ်။",
    ),
    "Mueang Satun": (
        "Koh Lipe in Mueang Satun is a tiny island with water so clear you can see the coral from a boat.",
        "เกาะหลีเป๊ะในเมืองสตูลเป็นเกาะเล็กที่มีน้ำใสจนมองเห็นปะการังจากเรือ",
        "စတူးန် မြို့တော်မြို့နယ်က ကိုလီပေ့ ဟာ ရေအလွန်ကြည်လင်လို့ လှေပေါ်ကနေ သန္တာကျောက်တန်းကို မြင်ရတဲ့ ကျွန်းငယ် ဖြစ်ပါတယ်။",
    ),
    "Mueang Songkhla": (
        "Songkhla Lake is the largest lake in Thailand, and fishermen catch its famous giant prawns.",
        "ทะเลสาบสงขลาเป็นทะเลสาบที่ใหญ่ที่สุดในไทย ชาวประมงจับกุ้งยักษ์ที่มีชื่อเสียง",
        "စွန်ခလာ အိုင်ဟာ ထိုင်းရဲ့ အကြီးဆုံး အိုင်ဖြစ်ပြီး တံငါသည်တွေ နာမည်ကျော် ပုစွန်ကြီးတွေ ဖမ်းကြပါတယ်။",
    ),
    "Hat Yai": (
        "Hat Yai is the biggest city in the south, famous for its floating market and its fried chicken.",
        "หาดใหญ่เป็นเมืองที่ใหญ่ที่สุดในภาคใต้ มีชื่อเสียงจากตลาดน้ำและไก่ทอด",
        "ဟတ်ရိုင်းဟာ တောင်ပိုင်းရဲ့ အကြီးဆုံး မြို့ဖြစ်ပြီး ရေပေါ်ဈေးနဲ့ ကြက်ကြော်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Mueang Narathiwat": (
        "Ao Manao is a curved bay of white sand near Narathiwat town, with a view of the mountains.",
        "อ่าวมะนาวเป็นอ่าวโค้งหาดทรายขาวใกล้เมืองนราธิวาส มองเห็นภูเขา",
        "အော် မာနောင်ဟာ နရာထီဝပ် မြို့အနီးက သဲဖြူ ကမ်းခြေ ကွေးကွေးဖြစ်ပြီး တောင်တွေကို မြင်ရပါတယ်။",
    ),
    "Betong": (
        "Betong is a mountain town near the Malaysian border, famous for the Ai Yerweng sea of mist.",
        "เบตงเป็นเมืองบนภูเขาใกล้ชายแดนมาเลเซีย มีชื่อเสียงจากทะเลหมอกอัยเยอร์เวง",
        "ဘီတောင်းဟာ မလေးရှား နယ်စပ်အနီးက တောင်ပေါ်မြို့ဖြစ်ပြီး အိုင်ယာဝင်း မြူပင်လယ်ကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Khuan Khanun": (
        "Thale Noi lake is covered in pink lotus flowers, and hundreds of waterbirds live there.",
        "ทะเลน้อยเต็มไปด้วยดอกบัวสีชมพู และนกน้ำหลายร้อยตัวอาศัยอยู่",
        "သလဲနွိုင်း အိုင်မှာ ပန်းရောင် ကြာပန်းတွေ ပြည့်နေပြီး ရေငှက်တွေ ရာနဲ့ချီ နေထိုင်ပါတယ်။",
    ),
    "Mueang Nakhon Si Thammarat": (
        "Wat Phra Mahathat is a giant stupa more than 1,000 years old, the symbol of Nakhon Si Thammarat.",
        "วัดพระมหาธาตุเป็นเจดีย์ยักษ์อายุกว่าพันปี สัญลักษณ์ของนครศรีธรรมราช",
        "ဝပ် ဖရား မဟာသတ်ဟာ နှစ် ၁၀၀၀ ကျော် သက်တမ်းရှိ ဧရာမ စေတီဖြစ်ပြီး နခွန် စီထမ်မရတ်ရဲ့ သင်္ကေတ ဖြစ်ပါတယ်။",
    ),
    "Khanom": (
        "Pink dolphins swim off Khanom beach — one of the few places in the world where you can see them.",
        "โลมาสีชมพูว่ายน้ำนอกหาดขนอม หนึ่งในไม่กี่แห่งในโลกที่เห็นได้",
        "ပန်းရောင် လင်းပိုင်တွေ ခနွမ်း ကမ်းခြေအနီးမှာ ကူးခတ်နေပြီး ကမ္ဘာမှာ မြင်ရတဲ့ နေရာအနည်းငယ်ထဲက တစ်ခု ဖြစ်ပါတယ်။",
    ),
    "Mueang Chumphon": (
        "Boats to Koh Tao leave from Chumphon, and the town has a viewpoint hill called Khao Matsee.",
        "เรือไปเกาะเต่าออกจากชุมพร และเมืองนี้มีจุดชมวิวบนเขาแมทซี",
        "ကိုတောင် သွားတဲ့ လှေတွေ ချွန်ဖွန်ကနေ ထွက်ပြီး မြို့မှာ ခေါင်မတ်စီ တောင်ပေါ်က ရှုခင်း နေရာ ရှိပါတယ်။",
    ),
    "Mueang Ranong": (
        "Ranong's hot springs are so hot that people boil eggs in the water.",
        "บ่อน้ำพุร้อนระนองร้อนมากจนผู้คนต้มไข่ในน้ำได้",
        "ရနောင်းရဲ့ ရေပူစမ်းတွေဟာ အရမ်းပူလို့ လူတွေ ရေထဲမှာ ကြက်ဥ ပြုတ်နိုင်ပါတယ်။",
    ),
    "Kantang": (
        "The Emerald Cave on Koh Mook hides a white-sand beach inside a sea cave — you swim through a dark tunnel to reach it.",
        "ถ้ำมรกตบนเกาะมุกซ่อนหาดทรายขาวไว้ในถ้ำทะเล ต้องว่ายน้ำผ่านอุโมงค์มืดเข้าไป",
        "ကိုမုတ် ကျွန်းက မြစိမ်းရောင် လှိုဏ်ဂူထဲမှာ သဲဖြူ ကမ်းခြေ ပုန်းနေပြီး မှောင်မိုက်တဲ့ ဥမင်ကို ဖြတ်ပြီး ကူးသွားရပါတယ်။",
    ),
    "Thalang": (
        "Thalang is where the Two Heroines Monument stands, honouring two sisters who defended Phuket in 1785.",
        "ถลางเป็นที่ตั้งของอนุสาวรีย์ท้าวเทพกระษัตรีท้าวศรีสุนทร สองพี่น้องที่ปกป้องภูเก็ตในปี พ.ศ. 2328",
        "သလန်းမှာ ၁၇၈၅ ခုနှစ်မှာ ဖူးခက်ကို ကာကွယ်ခဲ့တဲ့ ညီအစ်မ နှစ်ယောက်ကို ဂုဏ်ပြုထားတဲ့ သူရဲကောင်း ညီအစ်မ အထိမ်းအမှတ် ရှိပါတယ်။",
    ),
    "Mueang Samut Songkhram": (
        "At Maeklong Railway Market, stalls fold away in seconds when the train comes through the market.",
        "ที่ตลาดร่มหุบ แผงขายของหุบลงในไม่กี่วินาทีเมื่อรถไฟวิ่งผ่านตลาด",
        "မဲကလောင်း ရထားဈေးမှာ ရထား ဈေးထဲကို ဖြတ်သွားရင် ဆိုင်တွေ စက္ကန့်ပိုင်းအတွင်း ခေါက်သိမ်းရပါတယ်။",
    ),
    "Amphawa": (
        "Amphawa floating market is famous for its evening boat rides to see fireflies along the river.",
        "ตลาดน้ำอัมพวาโด่งดังจากการล่องเรือยามเย็นชมหิ่งห้อยริมแม่น้ำ",
        "အမ်ဖဝါ ရေပေါ်ဈေးဟာ ညနေခင်း လှေစီးပြီး မြစ်ကမ်းက ပိုးစုန်းကြူးတွေ ကြည့်ရတဲ့ ခရီးကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Damnoen Saduak": (
        "At Damnoen Saduak floating market, vendors in wooden boats sell fruit, noodles and souvenirs.",
        "ที่ตลาดน้ำดำเนินสะดวก พ่อค้าแม่ค้าบนเรือไม้ขายผลไม้ ก๋วยเตี๋ยว และของที่ระลึก",
        "ဒမ်နန်း ဆာဒွပ် ရေပေါ်ဈေးမှာ သစ်သားလှေပေါ်က ရောင်းချသူတွေက သစ်သီး၊ ခေါက်ဆွဲနဲ့ အမှတ်တရ ပစ္စည်းတွေ ရောင်းပါတယ်။",
    ),
    "Mueang Nakhon Pathom": (
        "Phra Pathom Chedi is the tallest stupa in the world, standing 120 metres high.",
        "พระปฐมเจดีย์สูงที่สุดในโลก สูง 120 เมตร",
        "ဖရား ပထုံ စေတီဟာ ကမ္ဘာ့အမြင့်ဆုံး စေတီဖြစ်ပြီး ၁၂၀ မီတာ မြင့်ပါတယ်။",
    ),
    "Pak Kret": (
        "Koh Kret is a river island where Mon potters make red clay pots in the old way, by hand.",
        "เกาะเกร็ดเป็นเกาะกลางแม่น้ำที่ชาวมอญปั้นหม้อดินแดงแบบโบราณด้วยมือ",
        "ကိုခရက်ဟာ မွန် အိုးလုပ်သမားတွေ ရွှံ့နီအိုးကို ရှေးနည်းအတိုင်း လက်နဲ့ ပြုလုပ်တဲ့ မြစ်ကျွန်း ဖြစ်ပါတယ်။",
    ),
    "Bang Len": (
        "Thung Bua Daeng is a lake covered in pink lotus flowers, best seen from a boat in the morning.",
        "ทุ่งบัวแดงเป็นทะเลสาบที่เต็มไปด้วยดอกบัวสีชมพู ชมจากเรือยามเช้าจะสวยที่สุด",
        "ထုန်းဘွား ဒိန်း ဟာ ပန်းရောင် ကြာပန်းတွေ ပြည့်နေတဲ့ အိုင်ဖြစ်ပြီး မနက်ခင်း လှေပေါ်ကနေ ကြည့်ရတာ အလှဆုံး ဖြစ်ပါတယ်။",
    ),
    "Muak Lek": (
        "Muak Lek is famous for its sunflower fields, which bloom yellow across the hills in winter.",
        "มวกเหล็กมีชื่อเสียงจากทุ่งทานตะวันที่บานสีเหลืองทั่วเนินเขาในฤดูหนาว",
        "မွက်လက်ဟာ ဆောင်းရာသီမှာ တောင်ကုန်းတွေ တစ်လျှောက် အဝါရောင် ပွင့်တဲ့ နေကြာခင်းတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Mueang Lop Buri": (
        "Hundreds of monkeys live at Phra Prang Sam Yot temple, and every year there is a feast for the monkeys.",
        "ลิงหลายร้อยตัวอาศัยอยู่ที่พระปรางค์สามยอด และทุกปีมีงานเลี้ยงลิง",
        "မျောက်တွေ ရာနဲ့ချီ ဖရား ပရာန်း ဆမ် ယော့ ဘုရားကျောင်းမှာ နေထိုင်ပြီး နှစ်စဉ် မျောက်တွေအတွက် ပွဲတော် ရှိပါတယ်။",
    ),
    "Phatthana Nikhom": (
        "Phatthana Nikhom is famous for its sunflower fields — whole hills turn yellow when the flowers bloom.",
        "พัฒนานิคมมีชื่อเสียงจากทุ่งทานตะวัน เนินเขาทั้งลูกกลายเป็นสีเหลืองเมื่อดอกบาน",
        "ဖတ်ထနာ နိခုမ်ဟာ နေကြာခင်းတွေကြောင့် နာမည်ကြီးပြီး ပန်းတွေ ပွင့်ချိန်မှာ တောင်ကုန်း တစ်ခုလုံး အဝါရောင် ဖြစ်သွားပါတယ်။",
    ),
    "Sahatsakhan": (
        "Dinosaur fossils found at Phu Kum Khao are shown at the Sirindhorn Dinosaur Museum in Sahatsakhan.",
        "ฟอสซิลไดโนเสาร์ที่ภูคุ้มข้าวจัดแสดงที่พิพิธภัณฑ์ไดโนเสาร์สิรินธรในสหัสขันธ์",
        "ဖူ ကွမ်ခေါင်မှာ တွေ့ရတဲ့ ဒိုင်နိုဆော ရုပ်ကြွင်းတွေကို ဆဟတ်ဆခမ်း ရဲ့ စီရိဓွန် ဒိုင်နိုဆော ပြတိုက်မှာ ပြသထားပါတယ်။",
    ),
    "Thep Sathit": (
        "Pa Hin Ngam in Thep Sathit is famous for pink Siam tulips that bloom in the rainy season.",
        "ป่าหินงามในเทพสถิตมีชื่อเสียงจากดอกกระเจียวสีชมพูที่บานในฤดูฝน",
        "ထေ့စ်သစ်ရဲ့ ပါ ဟင် ငါမ် ဟာ မိုးရာသီမှာ ပွင့်တဲ့ ပန်းရောင် စီယမ် ကျူးလစ် ပန်းတွေကြောင့် နာမည်ကြီးပါတယ်။",
    ),
    "Mueang Nakhon Nayok": (
        "Sarika Waterfall has nine levels of water falling through the forest, and wild elephants sometimes visit.",
        "น้ำตกสาริกามีเก้าชั้นไหลผ่านป่า และช้างป่ามาเยือนบ้าง",
        "ဆာရိကာ ရေတံခွန်မှာ တောထဲကို ကိုးဆင့် ကျဆင်းပြီး တောဆင်တွေ တခါတရံ လာလည်ပါတယ်။",
    ),
    "Mueang Nakhon Sawan": (
        "Bueng Boraphet is Thailand's largest freshwater lake, home to many kinds of waterbirds.",
        "บึงบอระเพ็ดเป็นทะเลสาบน้ำจืดที่ใหญ่ที่สุดในไทย เป็นที่อยู่ของนกน้ำหลายชนิด",
        "ဘွန်းဘော်ရာဖတ်ဟာ ထိုင်းရဲ့ အကြီးဆုံး ရေချိုအိုင်ဖြစ်ပြီး ရေငှက် အမျိုးအစား အများအပြား နေထိုင်ပါတယ်။",
    ),
    "Mueang Phichit": (
        "Bueng Si Fai is a large lake where people feed fish and watch the sunset.",
        "บึงสีไฟเป็นทะเลสาบขนาดใหญ่ที่ผู้คนให้อาหารปลาและชมพระอาทิตย์ตก",
        "ဘွန်းစီဖိုင်ဟာ လူတွေ ငါးစာကျွေးပြီး နေဝင်ချိန် ကြည့်တဲ့ အိုင်ကြီး ဖြစ်ပါတယ်။",
    ),
    "Mueang Kamphaeng Phet": (
        "The old city walls and temples of Kamphaeng Phet are protected as a UNESCO World Heritage site.",
        "กำแพงและวัดของเมืองเก่ากำแพงเพชรได้รับการคุ้มครองเป็นมรดกโลกของยูเนสโก",
        "ကမ်ဖန်ဖတ် မြို့ဟောင်းရဲ့ မြို့ရိုးနဲ့ ဘုရားကျောင်းတွေကို ယူနက်စကို ကမ္ဘာ့အမွေအနှစ် အဖြစ် ထိန်းသိမ်းထားပါတယ်။",
    ),
    "Lan Sak": (
        "Huai Kha Khaeng Wildlife Sanctuary is a UNESCO forest where wild elephants, tigers and many other animals live.",
        "เขตรักษาพันธุ์สัตว์ป่าห้วยขาแข้งเป็นป่ามรดกโลก ที่มีช้างป่า เสือ และสัตว์อื่นอีกมากมาย",
        "ဟွေခါးခင် တောရိုင်း ထိန်းသိမ်းရေးနယ်ဟာ တောဆင်၊ ကျားနဲ့ တိရစ္ဆာန် အများအပြား နေထိုင်တဲ့ ယူနက်စကို တော ဖြစ်ပါတယ်။",
    ),
    "Mueang Mukdahan": (
        "Phu Pha Thoep has mushroom-shaped rocks that formed over millions of years.",
        "ภูผาเทิบมีหินรูปเห็ดที่ก่อตัวมานานหลายล้านปี",
        "ဖူ ဖာ ထိပ်မှာ နှစ်သန်းပေါင်းများစွာ ကြာအောင် ဖြစ်ပေါ်လာတဲ့ မှိုပုံ ကျောက်တုံးတွေ ရှိပါတယ်။",
    ),
    "That Phanom": (
        "Phra That Phanom is a tall golden stupa on the Mekong River, one of the most sacred temples in the northeast.",
        "พระธาตุพนมเป็นเจดีย์ทองสูงริมแม่น้ำโขง หนึ่งในวัดศักดิ์สิทธิ์ที่สุดในภาคอีสาน",
        "ဖရားသတ် ဖနွမ်ဟာ မဲခေါင်မြစ်ကမ်းက ရွှေစေတီမြင့်ဖြစ်ပြီး အရှေ့မြောက်ပိုင်းရဲ့ အမြတ်နိုးဆုံး ဘုရားကျောင်းတွေထဲက တစ်ခု ဖြစ်ပါတယ်။",
    ),
    "Si Wilai": (
        "Phu Thok is a sandstone mountain with wooden walkways spiralling around it to a temple on top.",
        "ภูทอกเป็นภูเขาหินทรายที่มีทางเดินไม้เวียนรอบขึ้นไปถึงวัดบนยอด",
        "ဖူ ထော့ဟာ ထိပ်ပေါ်က ဘုရားကျောင်းဆီ သစ်သားလမ်းလျှောက်လမ်းတွေ ပတ်ပြီး တက်ရတဲ့ သဲကျောက် တောင် ဖြစ်ပါတယ်။",
    ),
    "Senangkhanikhom": (
        "Phu Sa Dok Bua is a national park where wild lotus flowers grow in a forest pond.",
        "ภูสระดอกบัวเป็นอุทยานแห่งชาติที่มีดอกบัวป่าขึ้นในสระกลางป่า",
        "ဖူ ဆာ ဒေါ့ ဘွာ ဟာ တောထဲက ရေကန်မှာ တောရိုင်း ကြာပန်းတွေ ပေါက်တဲ့ အမျိုးသား ဥယျာဉ် ဖြစ်ပါတယ်။",
    ),
    "Mueang Sa Kaeo": (
        "Pang Sida National Park is famous for its butterflies — hundreds gather near the streams in the rainy season.",
        "อุทยานแห่งชาติปางสีดามีชื่อเสียงจากผีเสื้อ หลายร้อยตัวรวมกันใกล้ลำธารในฤดูฝน",
        "ပန်ဆီဒါ အမျိုးသား ဥယျာဉ်ဟာ လိပ်ပြာတွေကြောင့် နာမည်ကြီးပြီး မိုးရာသီမှာ ချောင်းအနီးမှာ ရာနဲ့ချီ စုဝေးပါတယ်။",
    ),
    "Mueang Prachin Buri": (
        "Abhaibhubejhr Hospital is famous for traditional Thai herbal medicine, and has a museum of old remedies.",
        "โรงพยาบาลเจ้าพระยาอภัยภูเบศรมีชื่อเสียงจากสมุนไพรไทย และมีพิพิธภัณฑ์ยาโบราณ",
        "အဘာသီဘူဘက် ဆေးရုံဟာ ရိုးရာ ထိုင်း ဆေးဖက်ဝင် အပင်တွေကြောင့် နာမည်ကြီးပြီး ရှေးဆေးဝါး ပြတိုက် ရှိပါတယ်။",
    ),
    "Wiset Chai Chan": (
        "Wat Muang is home to the Great Buddha of Thailand, one of the tallest Buddha images in the world.",
        "วัดม่วงเป็นที่ประดิษฐานพระพุทธรูปองค์ใหญ่ที่สุดของไทย หนึ่งในพระพุทธรูปที่สูงที่สุดในโลก",
        "ဝပ်မွမ်းမှာ ထိုင်းရဲ့ ဗုဒ္ဓရုပ်ပွားတော်ကြီး ရှိပြီး ကမ္ဘာ့အမြင့်ဆုံး ဗုဒ္ဓရုပ်ပွားတော်တွေထဲက တစ်ဆူ ဖြစ်ပါတယ်။",
    ),
    "Mueang Chai Nat": (
        "Chai Nat Bird Park is a huge aviary where you can walk among colourful birds from all over the world.",
        "สวนนกชัยนาทเป็นกรงนกขนาดใหญ่ที่คุณเดินชมท่ามกลางนกสีสันสดใสจากทั่วโลก",
        "ချိုင်နတ် ငှက်ဥယျာဉ်ဟာ ကမ္ဘာတစ်ဝန်းက ရောင်စုံ ငှက်တွေကြားမှာ လမ်းလျှောက်လို့ရတဲ့ ဧရာမ ငှက်လှောင်အိမ် ဖြစ်ပါတယ်။",
    ),
    "Khai Bang Rachan": (
        "The people of Bang Rachan village fought bravely against the Burmese army in 1765, and their camp is now a monument.",
        "ชาวบ้านบางระจันต่อสู้กับพม่าอย่างกล้าหาญในปี พ.ศ. 2308 และค่ายของพวกเขาเป็นอนุสรณ์สถาน",
        "ဘန်ရာချန် ရွာသားတွေဟာ ၁၇၆၅ ခုနှစ်မှာ မြန်မာတပ်ကို ရဲရင့်စွာ တိုက်ခိုက်ခဲ့ပြီး သူတို့ရဲ့ စခန်းဟာ အခု အထိမ်းအမှတ် ဖြစ်ပါတယ်။",
    ),
    "Don Chedi": (
        "Don Chedi monument marks the place where King Naresuan fought a great battle on elephant back.",
        "อนุสรณ์ดอนเจดีย์เป็นสถานที่ที่สมเด็จพระนเรศวรทรงชนช้างในศึกใหญ่",
        "ဒွန်စိတီ အထိမ်းအမှတ်ဟာ ဘုရင် နရေဆွမ် ဆင်ပေါ်ကနေ တိုက်ပွဲကြီး တိုက်ခဲ့တဲ့ နေရာ ဖြစ်ပါတယ်။",
    ),
    "Mueang Samut Prakan": (
        "The Ancient City is a huge park shaped like Thailand, with small copies of famous temples from every region.",
        "เมืองโบราณเป็นสวนขนาดใหญ่รูปแผนที่ประเทศไทย มีแบบจำลองวัดดังจากทุกภาค",
        "ရှေးဟောင်းမြို့ဟာ ထိုင်းမြေပုံပုံစံ ရှိတဲ့ ကြီးမားတဲ့ ဥယျာဉ်ဖြစ်ပြီး ဒေသတိုင်းက နာမည်ကျော် ဘုရားကျောင်းတွေရဲ့ ပုံစံငယ်တွေ ရှိပါတယ်။",
    ),
    "Mueang Samut Sakhon": (
        "Mahachai is Thailand's largest seafood market — boats unload their catch here every morning.",
        "มหาชัยเป็นตลาดอาหารทะเลที่ใหญ่ที่สุดในไทย เรือขนปลามาขึ้นฝั่งทุกเช้า",
        "မဟာချိုင်းဟာ ထိုင်းရဲ့ အကြီးဆုံး ပင်လယ်စာ ဈေးဖြစ်ပြီး လှေတွေ မနက်တိုင်း ဖမ်းမိတဲ့ ငါးတွေ လာချပါတယ်။",
    ),
    "Mueang Pattani": (
        "Krue Se Mosque is one of the oldest mosques in Thailand, built more than 400 years ago.",
        "มัสยิดกรือเซะเป็นหนึ่งในมัสยิดเก่าแก่ที่สุดในไทย สร้างมากว่า 400 ปี",
        "ခရူးဆဲ ဗလီဟာ ထိုင်းရဲ့ အဟောင်းဆုံး ဗလီတွေထဲက တစ်ခုဖြစ်ပြီး နှစ် ၄၀၀ ကျော် အကြာက ဆောက်ခဲ့ပါတယ်။",
    ),
    "Mueang Lamphun": (
        "Wat Phra That Hariphunchai is a golden temple more than 1,000 years old, the pride of Lamphun.",
        "วัดพระธาตุหริภุญชัยเป็นวัดทองอายุกว่าพันปี ความภาคภูมิใจของลำพูน",
        "ဝပ်ဖရားသတ် ဟရိဘုဉ္ဇယဟာ နှစ် ၁၀၀၀ ကျော် သက်တမ်းရှိ ရွှေဘုရားကျောင်းဖြစ်ပြီး လမ်ဖွန်းရဲ့ ဂုဏ်ယူစရာ ဖြစ်ပါတယ်။",
    ),
    "Mueang Phayao": (
        "Kwan Phayao is a big lake in the middle of Phayao city, where people walk and watch the sunset.",
        "กว๊านพะเยาเป็นทะเลสาบใหญ่กลางเมืองพะเยา ที่ผู้คนเดินเล่นชมพระอาทิตย์ตก",
        "ကွမ်ဖရားရောင်ဟာ ဖရားရောင် မြို့လယ်က အိုင်ကြီးဖြစ်ပြီး လူတွေ လမ်းလျှောက်ပြီး နေဝင်ချိန် ကြည့်ပါတယ်။",
    ),
}

# Region names for the generated geographic fact.
REGION_I18N = {
    "North": ("the North", "ภาคเหนือ", "မြောက်ပိုင်း"),
    "Northeast": ("the Northeast", "ภาคตะวันออกเฉียงเหนือ", "အရှေ့မြောက်ပိုင်း"),
    "Central": ("the Central region", "ภาคกลาง", "အလယ်ပိုင်း"),
    "East": ("the East", "ภาคตะวันออก", "အရှေ့ပိုင်း"),
    "West": ("the West", "ภาคตะวันตก", "အနောက်ပိုင်း"),
    "South": ("the South", "ภาคใต้", "တောင်ပိုင်း"),
}


def _fact(en: str, th: str, my: str) -> dict[str, str]:
    return {"en": en, "th": th, "my": my}


def province_fact(name: str, district_count: int, region: str) -> dict[str, str]:
    """The province's famous-for fact (one per province)."""
    en, th, my = PROVINCE_FACTS[name]
    return _fact(en, th, my)


def district_fact(province_en: str, province_th: str,
                  district_en: str, district_th: str,
                  district_count: int, region: str,
                  is_boss: bool) -> list[dict[str, str]]:
    """Facts for one playable district: a specific fact, then a generated
    geographic fact built from the real data (always accurate)."""
    facts: list[dict[str, str]] = []
    if district_en in DISTRICT_FACTS:
        en, th, my = DISTRICT_FACTS[district_en]
        facts.append(_fact(en, th, my))
    else:
        facts.append(province_fact(province_en, district_count, region))
    r_en, r_th, r_my = REGION_I18N[region]
    facts.append(_fact(
        f"{district_en} is one of {district_count} districts in {province_en} "
        f"province, in {r_en} of Thailand.",
        f"{district_th} เป็นหนึ่งใน {district_count} อำเภอของจังหวัด{province_th} "
        f"ใน{r_th}ของไทย",
        f"{district_en} ဟာ {province_en} ပြည်နယ်ရဲ့ မြို့နယ် {district_count} ခုထဲက "
        f"တစ်ခုဖြစ်ပြီး ထိုင်းနိုင်ငံရဲ့ {r_my} ဒေသမှာ ရှိပါတယ်။",
    ))
    if is_boss:
        facts.append(_fact(
            "This is the capital district — liberate it to free the whole province!",
            "นี่คืออำเภอเมือง — ยึดคืนให้ได้เพื่อปลดปล่อยทั้งจังหวัด!",
            "ဒါက မြို့တော် မြို့နယ်ပါ — ဒါကို သိမ်းမှ ပြည်နယ်တစ်ခုလုံး လွတ်မြောက်မယ်!",
        ))
    return facts
