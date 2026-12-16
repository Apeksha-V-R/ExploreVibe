
import streamlit as st
from urllib.parse import quote

# =====================================================
# EXPLOREVIBE - SMART MULTILINGUAL TOURISM APPLICATION
# =====================================================

st.set_page_config(
    page_title="ExploreVibe | Discover More",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM DESIGN -----------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

.stApp {
    background: #F5F1E8;
    color: #14243D;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] {
    background: rgba(245,241,232,0.95);
}
h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #14243D;
}
.hero {
    background: linear-gradient(110deg, rgba(10,25,48,.94), rgba(15,92,91,.78)),
    url("https://loremflickr.com/1600/700/indian,tourism,landscape");
    background-size: cover;
    background-position: center;
    padding: 55px 35px;
    border-radius: 22px;
    color: white;
    margin: 12px 0 25px 0;
}
.hero h1 {
    color: white !important;
    font-size: 48px;
}
.hero p {
    color: #F5F1E8;
    font-size: 17px;
}
.eyebrow {
    color: #7ED6C3;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: 700;
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    color: #14243D;
    margin-top: 22px;
}
.info-card {
    background: white;
    padding: 17px;
    border-radius: 15px;
    border: 1px solid #E5E0D6;
    margin-bottom: 12px;
    min-height: 105px;
}
.price {
    color: #087E78;
    font-weight: 700;
    font-size: 18px;
}
.distance {
    color: #087E78;
    font-weight: 700;
}
.small-muted {
    color: #777F89;
    font-size: 13px;
}
div.stButton > button {
    background: #087E78;
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 42px;
    font-weight: 600;
}
div.stButton > button:hover {
    background: #14243D;
    color: white;
    border: none;
}
div[data-baseweb="select"] > div {
    border-radius: 10px;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}
.stTabs [data-baseweb="tab"] {
    background: #E8E3D9;
    border-radius: 9px;
    padding: 10px 16px;
}
.stTabs [aria-selected="true"] {
    background: #087E78 !important;
    color: white !important;
}
.footer {
    background: #14243D;
    color: white;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    margin-top: 35px;
}
@media (max-width: 600px) {
    .hero { padding: 30px 20px; }
    .hero h1 { font-size: 34px; }
}
</style>
""", unsafe_allow_html=True)


# ---------------- LANGUAGE SETTINGS -------------------

LANGUAGES = {
    "English": "English",
    "ಕನ್ನಡ": "Kannada",
    "हिन्दी": "Hindi",
    "日本語": "Japanese",
    "Русский": "Russian",
    "Deutsch": "German",
    "中文": "Chinese"
}

TEXT = {
    "English": {
        "welcome": "Discover Places. Taste Cultures. Explore More.",
        "tag": "YOUR WORLD, YOUR LANGUAGE, YOUR JOURNEY",
        "intro": "Discover famous food, beautiful destinations and local experiences across Karnataka.",
        "language": "Choose Your Language",
        "city": "Select Your City",
        "food": "Famous Foods",
        "places": "Nearby Places",
        "rooms": "Stay & Accommodation",
        "maps": "Explore on Google Maps",
        "about_food": "Discover the taste of this city's local cuisine.",
        "about_places": "Discover beautiful destinations around this city.",
        "about_rooms": "Find a comfortable stay for your journey.",
        "price": "Approximate price",
        "distance": "Approximate distance",
        "details": "Details",
        "select": "Select",
        "selected": "Selected",
        "home": "Your travel journey starts here.",
        "city_info": "Discover the city",
        "food_note": "Prices are indicative estimates and may vary by restaurant.",
        "distance_note": "Distances are approximate from the city centre.",
        "room_note": "Room prices are sample estimates and vary by season and property.",
        "food_tab": "Food",
        "places_tab": "Places",
        "rooms_tab": "Rooms",
        "map_tab": "Map",
        "welcome_city": "Explore",
        "room_type": "Room type",
        "book": "Select this room",
        "room_selected": "You selected this room!",
        "search": "Choose a destination",
        "footer": "Made for explorers, food lovers and curious travellers.",
        "all_cities": "Explore Karnataka",
        "city_count": "15 destinations to discover"
    },
    "ಕನ್ನಡ": {
        "welcome": "ಸ್ಥಳಗಳನ್ನು ಅನ್ವೇಷಿಸಿ. ಆಹಾರದ ರುಚಿ ಸವಿಯಿರಿ.",
        "tag": "ನಿಮ್ಮ ಭಾಷೆ, ನಿಮ್ಮ ಪ್ರಯಾಣ",
        "intro": "ಕರ್ನಾಟಕದ ಪ್ರಸಿದ್ಧ ಆಹಾರ, ಸುಂದರ ಸ್ಥಳಗಳು ಮತ್ತು ಪ್ರವಾಸಿ ತಾಣಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "language": "ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "city": "ನಿಮ್ಮ ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "food": "ಪ್ರಸಿದ್ಧ ಆಹಾರಗಳು",
        "places": "ಹತ್ತಿರದ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳು",
        "rooms": "ವಸತಿ ಮತ್ತು ಕೊಠಡಿಗಳು",
        "maps": "ಗೂಗಲ್ ಮ್ಯಾಪ್ಸ್‌ನಲ್ಲಿ ನೋಡಿ",
        "about_food": "ಈ ನಗರದ ಸ್ಥಳೀಯ ಆಹಾರದ ರುಚಿಯನ್ನು ತಿಳಿಯಿರಿ.",
        "about_places": "ಈ ನಗರದ ಸುಂದರ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "about_rooms": "ನಿಮ್ಮ ಪ್ರಯಾಣಕ್ಕೆ ಆರಾಮದಾಯಕ ವಸತಿ ಹುಡುಕಿ.",
        "price": "ಅಂದಾಜು ಬೆಲೆ",
        "distance": "ಅಂದಾಜು ದೂರ",
        "details": "ವಿವರಗಳು",
        "select": "ಆಯ್ಕೆಮಾಡಿ",
        "selected": "ಆಯ್ಕೆಮಾಡಲಾಗಿದೆ",
        "home": "ನಿಮ್ಮ ಪ್ರಯಾಣ ಇಲ್ಲಿಂದ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ.",
        "city_info": "ನಗರವನ್ನು ಅನ್ವೇಷಿಸಿ",
        "food_note": "ಬೆಲೆಗಳು ಅಂದಾಜು ಮಾತ್ರ.",
        "distance_note": "ದೂರವು ನಗರದ ಕೇಂದ್ರದಿಂದ ಅಂದಾಜು ಮಾಡಲಾಗಿದೆ.",
        "room_note": "ಕೊಠಡಿ ಬೆಲೆಗಳು ಅಂದಾಜು ಮಾತ್ರ.",
        "food_tab": "ಆಹಾರ",
        "places_tab": "ಸ್ಥಳಗಳು",
        "rooms_tab": "ಕೊಠಡಿಗಳು",
        "map_tab": "ನಕ್ಷೆ",
        "welcome_city": "ಅನ್ವೇಷಿಸಿ",
        "room_type": "ಕೊಠಡಿ ಪ್ರಕಾರ",
        "book": "ಈ ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "room_selected": "ನೀವು ಈ ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿದ್ದೀರಿ!",
        "search": "ಗಮ್ಯಸ್ಥಾನ ಆಯ್ಕೆಮಾಡಿ",
        "footer": "ಪ್ರಯಾಣಿಕರು ಮತ್ತು ಆಹಾರ ಪ್ರಿಯರಿಗಾಗಿ.",
        "all_cities": "ಕರ್ನಾಟಕವನ್ನು ಅನ್ವೇಷಿಸಿ",
        "city_count": "ಅನ್ವೇಷಿಸಲು 15 ನಗರಗಳು"
    },
    "हिन्दी": {
        "welcome": "नई जगहें खोजें। नए स्वाद चखें।",
        "tag": "आपकी भाषा, आपकी यात्रा",
        "intro": "कर्नाटक के प्रसिद्ध भोजन, खूबसूरत जगहों और पर्यटन स्थलों को खोजें।",
        "language": "अपनी भाषा चुनें",
        "city": "अपना शहर चुनें",
        "food": "प्रसिद्ध भोजन",
        "places": "आस-पास के पर्यटन स्थल",
        "rooms": "रहने की सुविधा",
        "maps": "गूगल मैप्स पर देखें",
        "about_food": "इस शहर के स्थानीय भोजन का स्वाद जानें।",
        "about_places": "इस शहर के खूबसूरत पर्यटन स्थलों को खोजें।",
        "about_rooms": "अपनी यात्रा के लिए आरामदायक कमरा चुनें।",
        "price": "अनुमानित कीमत",
        "distance": "अनुमानित दूरी",
        "details": "विवरण",
        "select": "चुनें",
        "selected": "चुना गया",
        "home": "आपकी यात्रा यहाँ से शुरू होती है।",
        "city_info": "शहर को जानें",
        "food_note": "कीमतें अनुमानित हैं।",
        "distance_note": "दूरी शहर के केंद्र से अनुमानित है।",
        "room_note": "कमरे की कीमतें अनुमानित हैं।",
        "food_tab": "भोजन",
        "places_tab": "स्थान",
        "rooms_tab": "कमरे",
        "map_tab": "नक्शा",
        "welcome_city": "खोजें",
        "room_type": "कमरे का प्रकार",
        "book": "यह कमरा चुनें",
        "room_selected": "आपने यह कमरा चुना है!",
        "search": "गंतव्य चुनें",
        "footer": "यात्रियों और खाने के शौकीनों के लिए।",
        "all_cities": "कर्नाटक की खोज करें",
        "city_count": "खोजने के लिए 15 शहर"
    },
    "日本語": {
        "welcome": "新しい場所を発見し、食文化を楽しもう。",
        "tag": "あなたの言語、あなたの旅",
        "intro": "カルナータカ州の料理や美しい観光地を発見しましょう。",
        "language": "言語を選択",
        "city": "都市を選択",
        "food": "有名な料理",
        "places": "近くの観光地",
        "rooms": "宿泊施設",
        "maps": "Googleマップで見る",
        "about_food": "この街の地元料理を発見しましょう。",
        "about_places": "この街の美しい観光地を見つけましょう。",
        "about_rooms": "旅行に最適な宿泊施設を選びましょう。",
        "price": "おおよその価格",
        "distance": "おおよその距離",
        "details": "詳細",
        "select": "選択",
        "selected": "選択済み",
        "home": "旅はここから始まります。",
        "city_info": "街を探索",
        "food_note": "価格は目安です。",
        "distance_note": "距離は市内中心部からの概算です。",
        "room_note": "宿泊料金は目安です。",
        "food_tab": "料理",
        "places_tab": "観光地",
        "rooms_tab": "客室",
        "map_tab": "地図",
        "welcome_city": "探索する",
        "room_type": "部屋の種類",
        "book": "この部屋を選択",
        "room_selected": "この部屋を選択しました！",
        "search": "目的地を選択",
        "footer": "旅行好きと食べ物好きのために。",
        "all_cities": "カルナータカを探索",
        "city_count": "15都市を探索"
    },
    "Русский": {
        "welcome": "Открывайте места. Пробуйте новые вкусы.",
        "tag": "ВАШ ЯЗЫК, ВАШЕ ПУТЕШЕСТВИЕ",
        "intro": "Откройте знаменитую еду и красивые места Карнатаки.",
        "language": "Выберите язык",
        "city": "Выберите город",
        "food": "Популярная еда",
        "places": "Ближайшие достопримечательности",
        "rooms": "Проживание",
        "maps": "Открыть Google Карты",
        "about_food": "Откройте местную кухню этого города.",
        "about_places": "Посетите красивые места этого города.",
        "about_rooms": "Найдите комфортное жильё для поездки.",
        "price": "Примерная цена",
        "distance": "Примерное расстояние",
        "details": "Подробности",
        "select": "Выбрать",
        "selected": "Выбрано",
        "home": "Ваше путешествие начинается здесь.",
        "city_info": "Исследуйте город",
        "food_note": "Цены являются приблизительными.",
        "distance_note": "Расстояние рассчитано от центра города.",
        "room_note": "Стоимость проживания приблизительная.",
        "food_tab": "Еда",
        "places_tab": "Места",
        "rooms_tab": "Номера",
        "map_tab": "Карта",
        "welcome_city": "Исследовать",
        "room_type": "Тип номера",
        "book": "Выбрать этот номер",
        "room_selected": "Вы выбрали этот номер!",
        "search": "Выберите направление",
        "footer": "Для путешественников и любителей еды.",
        "all_cities": "Исследуйте Карнатаку",
        "city_count": "15 городов для открытия"
    },
    "Deutsch": {
        "welcome": "Entdecke Orte. Probiere neue Geschmäcker.",
        "tag": "DEINE SPRACHE, DEINE REISE",
        "intro": "Entdecke berühmte Speisen und schöne Reiseziele in Karnataka.",
        "language": "Sprache auswählen",
        "city": "Stadt auswählen",
        "food": "Berühmte Speisen",
        "places": "Sehenswürdigkeiten in der Nähe",
        "rooms": "Unterkünfte",
        "maps": "Auf Google Maps ansehen",
        "about_food": "Entdecke die lokale Küche dieser Stadt.",
        "about_places": "Entdecke schöne Reiseziele in dieser Stadt.",
        "about_rooms": "Finde eine komfortable Unterkunft.",
        "price": "Ungefährer Preis",
        "distance": "Ungefähre Entfernung",
        "details": "Details",
        "select": "Auswählen",
        "selected": "Ausgewählt",
        "home": "Deine Reise beginnt hier.",
        "city_info": "Stadt entdecken",
        "food_note": "Preise sind Schätzungen.",
        "distance_note": "Entfernungen ab dem Stadtzentrum.",
        "room_note": "Zimmerpreise sind Schätzungen.",
        "food_tab": "Essen",
        "places_tab": "Orte",
        "rooms_tab": "Zimmer",
        "map_tab": "Karte",
        "welcome_city": "Entdecken",
        "room_type": "Zimmertyp",
        "book": "Dieses Zimmer auswählen",
        "room_selected": "Du hast dieses Zimmer ausgewählt!",
        "search": "Reiseziel auswählen",
        "footer": "Für Reisende und Feinschmecker.",
        "all_cities": "Karnataka entdecken",
        "city_count": "15 Reiseziele entdecken"
    },
    "中文": {
        "welcome": "探索新地方，品尝当地美食。",
        "tag": "你的语言，你的旅程",
        "intro": "探索卡纳塔克邦的特色美食和美丽旅游景点。",
        "language": "选择语言",
        "city": "选择城市",
        "food": "当地特色美食",
        "places": "附近旅游景点",
        "rooms": "住宿选择",
        "maps": "在谷歌地图中查看",
        "about_food": "探索这座城市的当地美食。",
        "about_places": "发现这座城市的美丽景点。",
        "about_rooms": "为你的旅程选择舒适的住宿。",
        "price": "参考价格",
        "distance": "大约距离",
        "details": "详情",
        "select": "选择",
        "selected": "已选择",
        "home": "你的旅程从这里开始。",
        "city_info": "探索城市",
        "food_note": "价格仅供参考。",
        "distance_note": "距离为从市中心出发的估算值。",
        "room_note": "房间价格仅供参考。",
        "food_tab": "美食",
        "places_tab": "景点",
        "rooms_tab": "客房",
        "map_tab": "地图",
        "welcome_city": "开始探索",
        "room_type": "房间类型",
        "book": "选择这个房间",
        "room_selected": "你已选择这个房间！",
        "search": "选择目的地",
        "footer": "为旅行者和美食爱好者打造。",
        "all_cities": "探索卡纳塔克邦",
        "city_count": "探索15个目的地"
    }
}

# ---------------- CITY DATABASE -----------------------

# Food prices are indicative estimates in Indian rupees.
# Distances are approximate road distances from city centres.

CITIES = {
    "Bengaluru": {
        "description": "The vibrant capital of Karnataka, known for gardens, technology and diverse food.",
        "image": "bengaluru city palace india",
        "foods": [
            ("Masala Dosa", 80, "Crispy dosa filled with spiced potato masala.", "masala dosa south indian"),
            ("Bisi Bele Bath", 100, "A traditional rice, lentil and vegetable dish.", "bisi bele bath"),
            ("Ragi Mudde", 70, "A traditional nutritious finger millet dish.", "ragi mudde Karnataka")
        ],
        "places": [
            ("Lalbagh Botanical Garden", 5, "Famous botanical garden with beautiful greenery.", "Lalbagh Bangalore garden"),
            ("Bangalore Palace", 6, "Historic palace with beautiful architecture.", "Bangalore Palace"),
            ("Cubbon Park", 3, "Popular green park in the city centre.", "Cubbon Park Bangalore")
        ]
    }},
    "Mysuru": {
        "description": "The cultural capital of Karnataka, famous for its royal heritage.",
        "image": "Mysore palace Karnataka",
        "foods": [
            ("Mysore Pak", 50, "A famous traditional sweet from Mysuru.", "Mysore pak sweet"),
            ("Mysore Masala Dosa", 90, "A crispy dosa with a spicy red chutney.", "Mysore masala dosa"),
            ("Mysore Bonda", 50, "A popular South Indian fried snack.", "Mysore bonda")
        ],
        "places": [
            ("Mysore Palace", 2, "The iconic royal palace of Mysuru.", "Mysore Palace"),
            ("Chamundi Hills", 13, "A scenic hill with a famous temple.", "Chamundi hills Mysore"),
            ("Brindavan Gardens", 21, "Beautiful gardens with musical fountains.", "Brindavan Gardens")
        ]
    },
    "Mangaluru": {
        "description": "A coastal city known for beaches, temples and seafood.",
        "image": "Mangalore beach Karnataka",
        "foods": [
            ("Neer Dosa", 60, "Soft rice crepes popular in coastal Karnataka.", "neer dosa"),
            ("Mangalorean Fish Curry", 180, "Traditional coastal fish curry.", "Mangalorean fish curry"),
            ("Goli Baje", 50, "A soft and crispy local snack.", "goli baje Mangalore")
        ],
        "places": [
            ("Panambur Beach", 10, "A popular beach with sunset views.", "Panambur beach"),
            ("Tannirbhavi Beach", 9, "A peaceful beach destination.", "Tannirbhavi beach"),
            ("Kadri Manjunath Temple", 5, "An ancient and important temple.", "Kadri Manjunath temple")
        ]
    },
    "Udupi": {
        "description": "A coastal destination famous for temples and traditional vegetarian cuisine.",
        "image": "Udupi Krishna temple Karnataka",
        "foods": [
            ("Udupi Sambar", 50, "Traditional aromatic lentil and vegetable curry.", "Udupi sambar"),
            ("Goli Baje", 50, "A soft local fried snack.", "goli baje"),
            ("Mangalore Buns", 50, "Sweet fluffy banana puris.", "Mangalore buns")
        ],
        "places": [
            ("Sri Krishna Matha", 2, "A famous historic Krishna temple.", "Udupi Krishna temple"),
            ("Malpe Beach", 7, "A beautiful beach with water activities.", "Malpe beach"),
            ("St Mary's Island", 10, "An island known for unusual rock formations.", "St Marys island Udupi")
        ]
    },
    "Shivamogga": {
        "description": "A green city surrounded by forests, rivers and waterfalls.",
        "image": "Jog falls Karnataka landscape",
        "foods": [
            ("Akki Rotti", 60, "Rice flour flatbread served with chutney.", "akki rotti"),
            ("Ragi Mudde", 60, "Traditional finger millet balls.", "ragi mudde"),
            ("Kadubu", 50, "A traditional steamed local dish.", "karnataka kadubu")
        ],
        "places": [
            ("Jog Falls", 105, "One of India's spectacular waterfalls.", "Jog falls Karnataka"),
            ("Sakrebailu Elephant Camp", 14, "A popular elephant conservation attraction.", "Sakrebailu elephant camp"),
            ("Tyavarekoppa Lion Safari", 10, "A wildlife safari attraction.", "Tyavarekoppa lion safari")
        ]
    },
    "Ramanagara": {
        "description": "A scenic destination known for rocky hills and silk production.",
        "image": "Ramanagara rocky hills Karnataka",
        "foods": [
            ("Ragi Mudde", 60, "A traditional millet-based Karnataka dish.", "ragi mudde"),
            ("Thatte Idli", 40, "Soft and large steamed rice cakes.", "thatte idli"),
            ("Bisi Bele Bath", 80, "Rice and lentils cooked with vegetables.", "bisi bele bath")
        ],
        "places": [
            ("Ramadevara Betta", 5, "A popular rocky hill and trekking destination.", "Ramadevara betta"),
            ("Janapada Loka", 6, "A folk culture and heritage museum.", "Janapada Loka Ramanagara"),
            ("Channapatna", 15, "Famous for traditional wooden toys.", "Channapatna Karnataka")
        ]
    },
    "Pavagada": {
        "description": "A town in Tumakuru district with a unique dry landscape and rural culture.",
        "image": "Pavagada Karnataka landscape",
        "foods": [
            ("Jolada Rotti", 70, "Traditional sorghum flatbread.", "jolada rotti"),
            ("Ennegayi", 80, "Stuffed brinjal curry.", "ennegayi Karnataka"),
            ("Ragi Mudde", 60, "A traditional finger millet dish.", "ragi mudde")
        ],
        "places": [
            ("Pavagada Fort", 2, "Historic fort overlooking the town.", "Pavagada fort"),
            ("Shani Mahatma Temple", 5, "A well-known local temple.", "Pavagada Shani temple"),
            ("Madhugiri Fort", 40, "A historic hill fort near the region.", "Madhugiri fort Karnataka")
        ]
    },
    "Chikkamagaluru": {
        "description": "A hill destination known for coffee plantations and misty mountains.",
        "image": "Chikmagalur coffee hills",
        "foods": [
            ("Malnad Meals", 150, "A traditional meal with regional dishes.", "Malnad Karnataka thali"),
            ("Akki Rotti", 60, "Rice flour flatbread with chutney.", "akki rotti"),
            ("Coffee", 40, "Fresh coffee from local plantations.", "south Indian filter coffee")
        ],
        "places": [
            ("Mullayanagiri", 30, "A famous mountain peak in Karnataka.", "Mullayanagiri"),
            ("Baba Budangiri", 35, "A scenic mountain and pilgrimage destination.", "Baba Budangiri"),
            ("Jhari Waterfalls", 22, "A beautiful waterfall surrounded by greenery.", "Jhari waterfalls")
        ]
    },
    "Madikeri": {
        "description": "The beautiful hill town of Coorg, famous for coffee and nature.",
        "image": "Madikeri Coorg hills",
        "foods": [
            ("Coorg Pandi Curry", 250, "A traditional Coorg-style pork curry.", "Coorg pandi curry"),
            ("Kadambuttu", 70,)
        ]}
