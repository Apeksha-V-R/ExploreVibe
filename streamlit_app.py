
import streamlit as st
import requests

# ==========================================
# EXPLOREVIBE - MULTILINGUAL TRAVEL APP
# ==========================================

st.set_page_config(
    page_title="ExploreVibe",
    page_icon="🌍",
    layout="wide"
)

# ==========================================
# LANGUAGE TRANSLATIONS
# ==========================================

LANGUAGES = {
    "English": {
        "welcome": "Discover Karnataka, Your Way!",
        "subtitle": "Explore places, taste local food and find your perfect stay.",
        "language": "Choose your language",
        "city": "Select your destination",
        "explore": "Explore Destination",
        "places": "Nearby Attractions",
        "food": "Famous Local Food",
        "stay": "Accommodation",
        "planner": "Travel Planner",
        "distance": "Approximate distance",
        "price": "Approximate price",
        "description": "Description",
        "pernight": "Estimated price per night",
        "travellers": "Number of travellers",
        "days": "Number of days",
        "budget": "Your total budget (₹)",
        "create": "Create My Travel Plan",
        "success": "Your travel plan is ready!",
        "special": "Why visit this city?",
        "foodnote": "Prices are approximate per serving and may vary by restaurant.",
        "staynote": "These are estimated accommodation prices, not live hotel bookings.",
        "photo": "Photo",
        "noresults": "Photo currently unavailable.",
        "selectcity": "Please select a destination above."
    },
    "ಕನ್ನಡ": {
        "welcome": "ನಿಮ್ಮ ರೀತಿಯಲ್ಲಿ ಕರ್ನಾಟಕವನ್ನು ಅನ್ವೇಷಿಸಿ!",
        "subtitle": "ಸ್ಥಳಗಳನ್ನು ನೋಡಿ, ಸ್ಥಳೀಯ ಆಹಾರ ಸವಿಯಿರಿ ಮತ್ತು ವಸತಿ ಹುಡುಕಿ.",
        "language": "ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "city": "ನಿಮ್ಮ ಪ್ರಯಾಣದ ಸ್ಥಳವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "explore": "ಸ್ಥಳವನ್ನು ಅನ್ವೇಷಿಸಿ",
        "places": "ಹತ್ತಿರದ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳು",
        "food": "ಪ್ರಸಿದ್ಧ ಸ್ಥಳೀಯ ಆಹಾರ",
        "stay": "ವಸತಿ ವ್ಯವಸ್ಥೆ",
        "planner": "ಪ್ರಯಾಣ ಯೋಜನೆ",
        "distance": "ಅಂದಾಜು ದೂರ",
        "price": "ಅಂದಾಜು ಬೆಲೆ",
        "description": "ವಿವರಣೆ",
        "pernight": "ಒಂದು ರಾತ್ರಿಯ ಅಂದಾಜು ಬೆಲೆ",
        "travellers": "ಪ್ರಯಾಣಿಕರ ಸಂಖ್ಯೆ",
        "days": "ದಿನಗಳ ಸಂಖ್ಯೆ",
        "budget": "ನಿಮ್ಮ ಒಟ್ಟು ಬಜೆಟ್ (₹)",
        "create": "ನನ್ನ ಪ್ರಯಾಣ ಯೋಜನೆ ರಚಿಸಿ",
        "success": "ನಿಮ್ಮ ಪ್ರಯಾಣ ಯೋಜನೆ ಸಿದ್ಧವಾಗಿದೆ!",
        "special": "ಈ ನಗರಕ್ಕೆ ಏಕೆ ಭೇಟಿ ನೀಡಬೇಕು?",
        "foodnote": "ಆಹಾರದ ಬೆಲೆಗಳು ಅಂದಾಜು ಮಾತ್ರ.",
        "staynote": "ಇವು ಅಂದಾಜು ವಸತಿ ಬೆಲೆಗಳು ಮಾತ್ರ.",
        "photo": "ಚಿತ್ರ",
        "noresults": "ಚಿತ್ರ ಲಭ್ಯವಿಲ್ಲ.",
        "selectcity": "ದಯವಿಟ್ಟು ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ."
    },
    "हिन्दी": {
        "welcome": "कर्नाटक को अपने तरीके से जानें!",
        "subtitle": "जगहों को देखें, स्थानीय भोजन का आनंद लें और ठहरने की जगह खोजें।",
        "language": "अपनी भाषा चुनें",
        "city": "अपना शहर चुनें",
        "explore": "शहर देखें",
        "places": "आस-पास के पर्यटन स्थल",
        "food": "प्रसिद्ध स्थानीय भोजन",
        "stay": "रहने की व्यवस्था",
        "planner": "यात्रा योजना",
        "distance": "अनुमानित दूरी",
        "price": "अनुमानित कीमत",
        "description": "विवरण",
        "pernight": "प्रति रात अनुमानित कीमत",
        "travellers": "यात्रियों की संख्या",
        "days": "दिनों की संख्या",
        "budget": "आपका कुल बजट (₹)",
        "create": "मेरी यात्रा योजना बनाएं",
        "success": "आपकी यात्रा योजना तैयार है!",
        "special": "इस शहर की यात्रा क्यों करें?",
        "foodnote": "भोजन की कीमतें अनुमानित हैं।",
        "staynote": "ये अनुमानित आवास की कीमतें हैं।",
        "photo": "तस्वीर",
        "noresults": "तस्वीर उपलब्ध नहीं है।",
        "selectcity": "कृपया एक शहर चुनें।"
    },
    "తెలుగు": {
        "welcome": "మీ పద్ధతిలో కర్ణాటకను అన్వేషించండి!",
        "subtitle": "ప్రదేశాలను చూడండి, స్థానిక ఆహారాన్ని రుచి చూడండి.",
        "language": "మీ భాషను ఎంచుకోండి",
        "city": "మీ నగరాన్ని ఎంచుకోండి",
        "explore": "నగరాన్ని అన్వేషించండి",
        "places": "సమీప పర్యాటక ప్రదేశాలు",
        "food": "ప్రసిద్ధ స్థానిక ఆహారం",
        "stay": "వసతి",
        "planner": "ప్రయాణ ప్రణాళిక",
        "distance": "సుమారు దూరం",
        "price": "సుమారు ధర",
        "description": "వివరణ",
        "pernight": "ఒక రాత్రికి సుమారు ధర",
        "travellers": "ప్రయాణికుల సంఖ్య",
        "days": "రోజుల సంఖ్య",
        "budget": "మీ మొత్తం బడ్జెట్ (₹)",
        "create": "నా ప్రయాణ ప్రణాళికను సృష్టించండి",
        "success": "మీ ప్రయాణ ప్రణాళిక సిద్ధంగా ఉంది!",
        "special": "ఈ నగరాన్ని ఎందుకు సందర్శించాలి?",
        "foodnote": "ఆహార ధరలు సుమారుగా ఉంటాయి.",
        "staynote": "ఇవి వసతి కోసం సుమారు ధరలు.",
        "photo": "చిత్రం",
        "noresults": "చిత్రం అందుబాటులో లేదు.",
        "selectcity": "దయచేసి ఒక నగరాన్ని ఎంచుకోండి."
    },
    "தமிழ்": {
        "welcome": "கர்நாடகாவை உங்கள் விருப்பப்படி ஆராயுங்கள்!",
        "subtitle": "இடங்களைப் பாருங்கள், உள்ளூர் உணவை ருசியுங்கள்.",
        "language": "உங்கள் மொழியைத் தேர்ந்தெடுக்கவும்",
        "city": "உங்கள் நகரத்தைத் தேர்ந்தெடுக்கவும்",
        "explore": "நகரத்தை ஆராயுங்கள்",
        "places": "அருகிலுள்ள சுற்றுலா இடங்கள்",
        "food": "பிரபலமான உள்ளூர் உணவு",
        "stay": "தங்குமிடம்",
        "planner": "பயணத் திட்டம்",
        "distance": "தோராயமான தூரம்",
        "price": "தோராயமான விலை",
        "description": "விளக்கம்",
        "pernight": "ஒரு இரவுக்கான தோராயமான விலை",
        "travellers": "பயணிகளின் எண்ணிக்கை",
        "days": "நாட்களின் எண்ணிக்கை",
        "budget": "மொத்த பட்ஜெட் (₹)",
        "create": "எனது பயணத் திட்டத்தை உருவாக்கு",
        "success": "உங்கள் பயணத் திட்டம் தயார்!",
        "special": "இந்த நகரத்தை ஏன் பார்க்க வேண்டும்?",
        "foodnote": "உணவு விலைகள் தோராயமானவை.",
        "staynote": "இவை தங்குமிடத்திற்கான தோராயமான விலைகள்.",
        "photo": "படம்",
        "noresults": "படம் கிடைக்கவில்லை.",
        "selectcity": "தயவுசெய்து ஒரு நகரத்தைத் தேர்ந்தெடுக்கவும்."
    },
    "Deutsch": {
        "welcome": "Entdecke Karnataka auf deine Weise!",
        "subtitle": "Entdecke Sehenswürdigkeiten, lokales Essen und Unterkünfte.",
        "language": "Sprache auswählen",
        "city": "Reiseziel auswählen",
        "explore": "Reiseziel entdecken",
        "places": "Sehenswürdigkeiten in der Nähe",
        "food": "Berühmte lokale Speisen",
        "stay": "Unterkünfte",
        "planner": "Reiseplaner",
        "distance": "Ungefähre Entfernung",
        "price": "Ungefährer Preis",
        "description": "Beschreibung",
        "pernight": "Geschätzter Preis pro Nacht",
        "travellers": "Anzahl der Reisenden",
        "days": "Anzahl der Tage",
        "budget": "Gesamtbudget (₹)",
        "create": "Reiseplan erstellen",
        "success": "Dein Reiseplan ist fertig!",
        "special": "Warum diese Stadt besuchen?",
        "foodnote": "Die Essenspreise sind ungefähre Angaben.",
        "staynote": "Dies sind geschätzte Unterkunftspreise.",
        "photo": "Foto",
        "noresults": "Foto derzeit nicht verfügbar.",
        "selectcity": "Bitte wähle ein Reiseziel."
    },
    "日本語": {
        "welcome": "あなたらしい方法でカルナータカを発見しよう！",
        "subtitle": "観光地、地元の料理、宿泊施設を見つけましょう。",
        "language": "言語を選択",
        "city": "旅行先を選択",
        "explore": "旅行先を探す",
        "places": "近くの観光スポット",
        "food": "有名な地元料理",
        "stay": "宿泊施設",
        "planner": "旅行プラン",
        "distance": "おおよその距離",
        "price": "おおよその価格",
        "description": "説明",
        "pernight": "1泊のおおよその料金",
        "travellers": "旅行者数",
        "days": "旅行日数",
        "budget": "合計予算 (₹)",
        "create": "旅行プランを作成",
        "success": "旅行プランができました！",
        "special": "この街を訪れる理由",
        "foodnote": "料理の価格は目安です。",
        "staynote": "宿泊料金は目安です。",
        "photo": "写真",
        "noresults": "写真は現在ありません。",
        "selectcity": "旅行先を選択してください。"
    }
}

# ==========================================
# CITY DATABASE
# Distances are approximate from city centre.
# Food prices are estimated per serving.
# ==========================================

CITIES = {
    "Ramanagara": {
        "tag": "Silk City",
        "description": "Famous for rocky hills, silk and nature.",
        "places": [
            ("Ramadevara Betta", 4, "Rocky hill and nature"),
            ("Janapada Loka", 3, "Folk culture museum"),
            ("Mekedatu", 35, "Scenic river destination"),
            ("Channapatna", 15, "Traditional wooden toys"),
            ("Kanva Reservoir", 15, "Peaceful reservoir"),
            ("Savandurga Hills", 35, "Popular trekking destination")
        ],
        "foods": [
            ("Ragi Mudde", 40, 70, "Traditional millet dish"),
            ("Maddur Vada", 15, 30, "Crispy onion snack"),
            ("Thatte Idli", 30, 60, "Soft large idli"),
            ("Bisi Bele Bath", 40, 80, "Rice and lentil dish"),
            ("Masala Dosa", 40, 90, "South Indian dosa"),
            ("Filter Coffee", 15, 35, "Traditional coffee")
        ],
        "stays": [
            ("Budget Lodges", "₹700–₹1,500"),
            ("Family Hotels", "₹1,500–₹3,000"),
            ("Nature Resorts", "₹2,500–₹5,000")
        ]
    },

    "Pavagada": {
        "tag": "Heritage and Hills",
        "description": "Explore historic forts, temples and countryside.",
        "places": [
            ("Pavagada Fort", 2, "Historic hill fort"),
            ("Shani Temple", 3, "Popular temple"),
            ("Nagalamadike", 12, "Temple destination"),
            ("Pavagada Solar Park", 15, "Solar energy park"),
            ("Penukonda Fort", 45, "Historic fort in Andhra Pradesh"),
            ("Madhugiri Fort", 65, "Historic hill fort")
        ],
        "foods": [
            ("Ragi Mudde", 35, 70, "Traditional millet food"),
            ("Jolada Rotti", 40, 80, "Jowar flatbread"),
            ("Benne Dosa", 40, 90, "Butter dosa"),
            ("Idli Vada", 30, 60, "South Indian breakfast"),
            ("Puliyogare", 30, 60, "Tamarind rice"),
            ("Holige", 25, 50, "Sweet stuffed bread")
        ],
        "stays": [
            ("Budget Lodges", "₹600–₹1,200"),
            ("Standard Hotels", "₹1,000–₹2,000"),
            ("Family Accommodation", "₹1,500–₹2,500")
        ]
    },

    "Shivamogga": {
        "tag": "Gateway to Malnad",
        "description": "Discover waterfalls, forests and Malnad cuisine.",
        "places": [
            ("Jog Falls", 100, "Famous waterfall"),
            ("Sakrebailu Elephant Camp", 14, "Elephant conservation centre"),
            ("Gajanur Dam", 12, "Scenic dam"),
            ("Tyavarekoppa Safari", 10, "Wildlife safari"),
            ("Keladi", 75, "Historic heritage site"),
            ("Mandagadde Bird Sanctuary", 30, "Bird watching destination")
        ],
        "foods": [
            ("Akki Rotti", 30, 60, "Rice flour flatbread"),
            ("Neer Dosa", 30, 60, "Soft rice crepe"),
            ("Malnad Chicken", 120, 220, "Regional chicken preparation"),
            ("Kadle Saaru", 50, 90, "Chickpea curry"),
            ("Pathrode", 40, 80, "Colocasia leaf dish"),
            ("Holige", 25, 50, "Traditional sweet")
        ],
        "stays": [
            ("Budget Hotels", "₹800–₹1,500"),
            ("Family Hotels", "₹1,500–₹3,000"),
            ("Nature Resorts", "₹3,000–₹6,000")
        ]
    },

    "Madikeri": {
        "tag": "Scotland of Karnataka",
        "description": "Enjoy coffee plantations, misty hills and Coorg food.",
        "places": [
            ("Abbey Falls", 8, "Beautiful waterfall"),
            ("Raja's Seat", 1, "Sunset viewpoint"),
            ("Madikeri Fort", 1, "Historic fort"),
            ("Mandalpatti", 18, "Mountain viewpoint"),
            ("Omkareshwara Temple", 1, "Historic temple"),
            ("Dubare Elephant Camp", 30, "Elephant camp")
        ],
        "foods": [
            ("Kadambuttu", 50, 90, "Steamed rice balls"),
            ("Pandi Curry", 180, 300, "Traditional Coorg pork curry"),
            ("Akki Rotti", 30, 60, "Rice flour flatbread"),
            ("Coorgi Chicken Curry", 140, 250, "Coorg-style chicken curry"),
            ("Bamboo Shoot Curry", 80, 150, "Local bamboo shoot dish"),
            ("Coorg Coffee", 25, 60, "Fresh local coffee")
        ],
        "stays": [
            ("Budget Homestays", "₹1,000–₹2,000"),
            ("Coffee Estate Stays", "₹2,000–₹4,000"),
            ("Luxury Resorts", "₹4,000–₹8,000")
        ]
    },

    "Mysuru": {
        "tag": "City of Palaces",
        "description": "Discover royal heritage, gardens and Mysore sweets.",
        "places": [
            ("Mysore Palace", 2, "Royal palace"),
            ("Chamundi Hills", 13, "Temple and city viewpoint"),
            ("Brindavan Gardens", 21, "Famous garden"),
            ("St. Philomena's Church", 3, "Historic church"),
            ("Mysore Zoo", 2, "Zoological garden"),
            ("Karanji Lake", 3, "Lake and bird park")
        ],
        "foods": [
            ("Mysore Masala Dosa", 50, 100, "Famous spicy dosa"),
            ("Mysore Pak", 30, 80, "Traditional sweet"),
            ("Mysore Bonda", 25, 50, "Fried snack"),
            ("Ragi Mudde", 40, 70, "Millet-based dish"),
            ("Idli Vada", 30, 60, "Breakfast combination"),
            ("Filter Coffee", 20, 40, "South Indian coffee")
        ],
        "stays": [
            ("Budget Hotels", "₹800–₹1,500"),
            ("Family Hotels", "₹1,500–₹3,500"),
            ("Luxury Hotels", "₹3,500–₹7,000")
        ]
    },

    "Bengaluru": {
        "tag": "Garden City",
        "description": "Explore gardens, shopping, technology and local food.",
        "places": [
            ("Lalbagh Botanical Garden", 5, "Botanical garden"),
            ("Cubbon Park", 3, "Green city park"),
            ("Bangalore Palace", 5, "Royal palace"),
            ("Vidhana Soudha", 3, "Government landmark"),
            ("ISKCON Temple", 10, "Famous temple"),
            ("Bannerghatta Biological Park", 25, "Wildlife park")
        ],
        "foods": [
            ("Benne Masala Dosa", 60, 120, "Butter-rich dosa"),
            ("Thatte Idli", 30, 60, "Soft plate-sized idli"),
            ("Bisi Bele Bath", 40, 80, "Rice and lentil dish"),
            ("Mangalore Bajji", 30, 60, "Fried snack"),
            ("Ragi Mudde", 40, 80, "Traditional millet dish"),
            ("Filter Coffee", 20, 45, "Traditional coffee")
        ],
        "stays": [
            ("Hostels and Budget Stays", "₹700–₹1,500"),
            ("Business Hotels", "₹2,000–₹4,000"),
            ("Luxury Hotels", "₹4,000–₹9,000")
        ]
    },

    "Mangaluru": {
        "tag": "Coastal Paradise",
        "description": "Enjoy beaches, temples and coastal cuisine.",
        "places": [
            ("Panambur Beach", 10, "Popular beach"),
            ("Tannirbhavi Beach", 8, "Peaceful beach"),
            ("Kadri Manjunath Temple", 4, "Historic temple"),
            ("Sultan Battery", 6, "Historic watchtower"),
            ("St. Aloysius Chapel", 3, "Famous chapel"),
            ("Pilikula Nisargadhama", 12, "Nature and cultural park")
        ],
        "foods": [
            ("Mangalorean Fish Curry", 100, 200, "Coastal fish curry"),
            ("Neer Dosa", 30, 60, "Soft rice crepe"),
            ("Kori Rotti", 100, 180, "Chicken and crisp rotti"),
            ("Goli Baje", 25, 50, "Popular fried snack"),
            ("Pathrode", 40, 80, "Traditional leaf dish"),
            ("Mangalore Buns", 25, 50, "Sweet banana buns")
        ],
        "stays": [
            ("Budget Hotels", "₹800–₹1,500"),
            ("Beachside Hotels", "₹2,000–₹4,000"),
            ("Luxury Resorts", "₹4,000–₹8,000")
        ]
    },

    "Udupi": {
        "tag": "Temple and Food City",
        "description": "Experience temple heritage and famous Udupi cuisine.",
        "places": [
            ("Sri Krishna Temple", 1, "Famous temple"),
            ("Malpe Beach", 6, "Popular beach"),
            ("St. Mary's Island", 10, "Scenic island"),
            ("Kaup Lighthouse", 15, "Coastal lighthouse"),
            ("Hasta Shilpa Heritage Village", 5, "Heritage museum"),
            ("Mattu Beach", 10, "Peaceful beach")
        ],
        "foods": [
            ("Udupi Masala Dosa", 40, 90, "Traditional dosa"),
            ("Goli Baje", 25, 50, "Fried snack"),
            ("Neer Dosa", 30, 60, "Rice crepe"),
            ("Idli Sambar", 30, 60, "South Indian breakfast"),
            ("Mangalore Buns", 25, 50, "Sweet banana buns"),
            ("Holige", 25, 50, "Sweet stuffed bread")
        ],
        "stays": [
            ("Budget Lodges", "₹700–₹1,500"),
            ("Family Hotels", "₹1,500–₹3,000"),
            ("Beach Resorts", "₹3,000–₹6,000")
        ]
    },

    "Hampi": {
        "tag": "Ancient Heritage City",
        "description": "Explore ancient monuments, temples and remarkable landscapes.",
        "places": [
            ("Virupaksha Temple", 1, "Ancient temple"),
            ("Vijaya Vittala Temple", 3, "Historic temple complex"),
            ("Stone Chariot", 3, "Famous stone monument"),
            ("Lotus Mahal", 4, "Historic palace"),
            ("Hemakuta Hill", 2, "Hilltop viewpoint"),
            ("Queen's Bath", 4, "Historic royal structure")
        ],
        "foods": [
            ("Jolada Rotti", 40, 80, "Traditional jowar bread"),
            ("Ennegayi", 50, 100, "Stuffed brinjal curry"),
            ("North Karnataka Thali", 100, 180, "Regional meal"),
            ("Bisi Bele Bath", 40, 80, "Rice and lentil dish"),
            ("Holige", 25, 50, "Traditional sweet"),
            ("Filter Coffee", 20, 45, "South Indian coffee")
        ],
        "stays": [
            ("Budget Guesthouses", "₹700–₹1,500"),
            ("Heritage Stays", "₹1,500–₹3,500"),
            ("Luxury Resorts", "₹3,500–₹7,000")
        ]
    },

    "Chikkamagaluru": {
        "tag": "Coffee Land of Karnataka",
        "description": "Discover coffee estates, green hills and waterfalls.",
        "places": [
            ("Mullayanagiri", 25, "Highest peak in Karnataka"),
            ("Baba Budangiri", 30, "Mountain destination"),
            ("Jhari Falls", 23, "Beautiful waterfall"),
            ("Hirekolale Lake", 10, "Scenic lake"),
            ("Kemmangundi", 60, "Hill station"),
            ("Bhadra Wildlife Sanctuary", 35, "Wildlife destination")
        ],
        "foods": [
            ("Akki Rotti", 30, 60, "Rice flour flatbread"),
            ("Malnad Chicken Curry", 120, 220, "Regional chicken curry"),
            ("Neer Dosa", 30, 60, "Soft rice crepe"),
            ("Kadubu", 40, 80, "Traditional steamed food"),
            ("Bamboo Shoot Curry", 80, 150, "Local curry"),
            ("Chikkamagaluru Coffee", 25, 60, "Local estate coffee")
        ],
        "stays": [
            ("Budget Homestays", "₹1,000–₹2,000"),
            ("Coffee Estate Stays", "₹2,000–₹4,000"),
            ("Luxury Resorts", "₹4,000–₹9,000")
        ]
    }
}

# ==========================================
# IMAGE SEARCH
# Uses Wikimedia Commons. Falls back gracefully.
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def find_photo(search_term):
    try:
        response = requests.get(
            "https://commons.wikimedia.org/w/api.php",
            params={
                "action": "query",
                "generator": "search",
                "gsrsearch": "filetype:bitmap " + search_term,
                "gsrnamespace": 6,
                "gsrlimit": 1,
                "prop": "imageinfo",
                "iiprop": "url",
                "iiurlwidth": 650,
                "format": "json"
            },
            headers={"User-Agent": "ExploreVibeTravelApp/1.0"},
            timeout=7
        )
        response.raise_for_status()
        pages = response.json().get("query", {}).get("pages", {})

        for page in pages.values():
            info = page.get("imageinfo", [{}])[0]
            return info.get("thumburl") or info.get("url")

    except Exception:
        return None

    return None


def show_photo(search_term, caption, width=None):
    url = find_photo(search_term)
    if url:
        st.image(url, caption=caption, use_container_width=True)
    else:
        st.markdown(
            f"🖼️ **{caption}** — {TXT['noresults']}"
        )


# ==========================================
# APP DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#101d32,#173b49);
    color: #fff5df;
}
.block-container {
    max-width: 1250px;
    padding-top: 1.5rem;
}
background: linear-gradient(120deg,#10243c,#176b70);
    border: 1px solid #6aa99d;
    padding: 40px 20px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 25px;
}
.hero h1 {
    color: #fff0d5;
    font-size: 48px;
}
.hero p {
    color: #e0eee6;
    font-size: 17px;
}
h1,h2,h3 {
    color: #f5e8cc !important;
}
.info-card {
    background: #20384a;
    border: 1px solid #47736f;
    padding: 18px;
    border-radius: 15px;
    margin-bottom: 12px;
}
.price {
    color: #80ddc1;
    font-weight: bold;
}
.stButton button {
    background: #21877c;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}
.stButton button:hover {
    background: #35a394;
    color: white;
}
</style>
""", unsafe_allow_html=True)
# ==========================================
# HOME PAGE
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🌍 ExploreVibe</h1>
    <p>Discover Places • Taste Cultures • Create Memories</p>
    <p>Explore Karnataka Your Way!</p>
</div>
""", unsafe_allow_html=True)

language = st.selectbox(
    "🌐 Choose your language / ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
    list(LANGUAGES.keys()),
    index=0
)

TXT = LANGUAGES[language]

st.markdown(
    f"<h2 style='text-align:center'>{TXT['welcome']}</h2>",
    unsafe_allow_html=True
)
st.markdown(
    f"<p style='text-align:center'>{TXT['subtitle']}</p>",
    unsafe_allow_html=True
)

st.markdown("---")

# ==========================================
# CITY SELECTION
# ==========================================

st.subheader("📍 " + TXT["city"])

city_name = st.selectbox(
    "Karnataka Destinations",
    list(CITIES.keys())
)

city = CITIES[city_name]

if st.button("✨ " + TXT["explore"], use_container_width=True):
    st.session_state["explore_city"] = city_name

if "explore_city" in st.session_state:
    city_name = st.session_state["explore_city"]
    city = CITIES[city_name]

    st.markdown("---")

    st.markdown(
        f"""
        <div class="info-card">
            <h1>{city_name}</h1>
            <h3>✨ {city['tag']}</h3>
            <p>{city['description']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    show_photo(
        city_name + " Karnataka tourism landscape",
        city_name + " – " + city["tag"]
    )

    # ======================================
    # CONTENT TABS
    # ======================================

    tab1, tab2, tab3, tab4 = st.tabs([
        "🏞️ " + TXT["places"],
        "🍽️ " + TXT["food"],
        "🏨 " + TXT["stay"],
        "🧭 " + TXT["planner"]
    ])

    # ======================================
    # NEARBY PLACES
    # ======================================

    with tab1:
        st.subheader("📍 " + TXT["places"])

        for place, distance, description in city["places"]:
            with st.container():
                st.markdown(
                    f"""
                    <div class="info-card">
                        <h3>📍 {place}</h3>
                        <p>{description}</p>
                        <p class="price">
                            {TXT['distance']}: {distance} km
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                show_photo(
                    place + " Karnataka India",
                    place
                )

        st.caption(
            "Distances are approximate from the city centre and may vary by route."
        )
        # ======================================
    # FAMOUS FOOD
    # ======================================

    with tab2:
        st.subheader("🍽️ " + TXT["food"])

        for food, low, high, description in city["foods"]:
            with st.container():
                st.markdown(
                    f"""
                    <div class="info-card">
                        <h3>🍴 {food}</h3>
                        <p>{description}</p>
                        <p class="price">
                            {TXT['price']}: ₹{low} – ₹{high}
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                show_photo(
                    food + " Indian food dish",
                    food
                )

        st.caption(TXT["foodnote"])

    # ======================================
    # ACCOMMODATION
    # ======================================

    with tab3:
        st.subheader("🏨 " + TXT["stay"])

        for name, price in city["stays"]:
            st.markdown(
                f"""
                <div class="info-card">
                    <h3>🛏️ {name}</h3>
                    <p class="price">
                        {TXT['pernight']}: {price}
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.info(TXT["staynote"])

    # ======================================
    # TRAVEL PLANNER
    # ======================================

    with tab4:
        st.subheader("🧭 " + TXT["planner"])

        travellers = st.number_input(
            TXT["travellers"],
            min_value=1,
            max_value=20,
            value=2
        )

        days = st.number_input(
            TXT["days"],
            min_value=1,
            max_value=15,
            value=2
        )

        budget = st.number_input(
            TXT["budget"],
            min_value=500,
            max_value=500000,
            value=5000,
            step=500
        )

        places = st.multiselect(
            TXT["places"],
            [p[0] for p in city["places"]]
        )

        foods = st.multiselect(
            TXT["food"],
            [f[0] for f in city["foods"]]
        )

        if st.button("🚀 " + TXT["create"]):
                     st.success(TXT["success"])

                     st.markdown(f"""
            ### 🌍 ExploreVibe Travel Plan

            **Destination:** {city_name}

            **Travellers:** {travellers}

            **Days:** {days}

            **Total Budget:** ₹{budget:,}
            """)

                   st.write("### 📍 Selected Places")
                   for p in places:
                      st.write("•", p)

                    st.write("### 🍽️ Selected Foods")
                    for f in foods:
                         st.write("•", f)

                          st.info(
                "This is a basic trip plan. Actual travel and accommodation costs should be checked before booking."
            )

       else:
          st.info(TXT["selectcity"])

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:20px">
    <h2>🌍 ExploreVibe</h2>
    <p>Explore More. Experience More.</p>
    <p>Made with ❤️ using Python and Streamlit</p>
    <p>Karnataka Tourism Discovery Platform</p>
</div>
""", unsafe_allow_html=True)
                     
