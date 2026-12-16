import streamlit as st

# Page configuration
st.set_page_config(
    page_title="ExploreVibe",
    page_icon="🌍",
    layout="wide"
)

# Language translations for the interface
translations = {
    "English": {
        "welcome": "Explore the World with ExploreVibe!",
        "language": "Select Your Language",
        "city": "Select Your City",
        "food": "Famous Local Foods",
        "places": "Nearby Tourist Places",
        "price": "Approximate Price",
        "distance": "Distance from City Centre",
        "about": "Discover local culture, food and destinations."
    },
    "Kannada": {
        "welcome": "ExploreVibe ಜೊತೆಗೆ ಜಗತ್ತನ್ನು ಅನ್ವೇಷಿಸಿ!",
        "language": "ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "city": "ನಿಮ್ಮ ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "food": "ಪ್ರಸಿದ್ಧ ಸ್ಥಳೀಯ ಆಹಾರಗಳು",
        "places": "ಹತ್ತಿರದ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳು",
        "price": "ಅಂದಾಜು ಬೆಲೆ",
        "distance": "ನಗರ ಕೇಂದ್ರದಿಂದ ದೂರ",
        "about": "ಸ್ಥಳೀಯ ಆಹಾರ ಮತ್ತು ಸಂಸ್ಕೃತಿಯನ್ನು ಅನ್ವೇಷಿಸಿ."
    },
    "Hindi": {
        "welcome": "ExploreVibe के साथ दुनिया घूमिए!",
        "language": "अपनी भाषा चुनें",
        "city": "अपना शहर चुनें",
        "food": "प्रसिद्ध स्थानीय भोजन",
        "places": "पास के पर्यटन स्थल",
        "price": "अनुमानित कीमत",
        "distance": "शहर के केंद्र से दूरी",
        "about": "स्थानीय भोजन और संस्कृति को जानें।"
    },
    "Japanese": {
        "welcome": "ExploreVibeで世界を探索しよう！",
        "language": "言語を選択",
        "city": "都市を選択",
        "food": "有名な地元の料理",
        "places": "近くの観光地",
        "price": "おおよその価格",
        "distance": "市内中心部からの距離",
        "about": "地元の食べ物や文化を発見しましょう。"
    },
    "Russian": {
        "welcome": "Исследуйте мир с ExploreVibe!",
        "language": "Выберите язык",
        "city": "Выберите город",
        "food": "Популярная местная еда",
        "places": "Ближайшие достопримечательности",
        "price": "Примерная цена",
        "distance": "Расстояние от центра города",
        "about": "Откройте для себя местную культуру и еду."
    },
    "German": {
        "welcome": "Entdecke die Welt mit ExploreVibe!",
        "language": "Sprache auswählen",
        "city": "Stadt auswählen",
        "food": "Beliebte lokale Speisen",
        "places": "Sehenswürdigkeiten in der Nähe",
        "price": "Ungefährer Preis",
        "distance": "Entfernung vom Stadtzentrum",
        "about": "Entdecke lokale Kultur und Speisen."
    },
    "Chinese": {
        "welcome": "使用 ExploreVibe 探索世界！",
        "language": "选择语言",
        "city": "选择城市",
        "food": "当地著名美食",
        "places": "附近的旅游景点",
        "price": "大约价格",
        "distance": "距离市中心",
        "about": "探索当地美食和文化。"
    }
}

# City information
cities = {
    "Bengaluru": {
        "foods": [
            ("Masala Dosa", 80),
            ("Bisi Bele Bath", 100),
            ("Ragi Mudde", 70)
        ],
        "places": [
            ("Lalbagh Botanical Garden", 4),
            ("Cubbon Park", 3),
            ("Bangalore Palace", 5)
        ]
    },
    "Mysuru": {
        "foods": [
            ("Mysore Pak", 150),
            ("Mysore Masala Dosa", 90),
            ("Mysore Bonda", 60)
        ],
        "places": [
            ("Mysore Palace", 2),
            ("Chamundi Hills", 13),
            ("Brindavan Gardens", 21)
        ]
    },
    "Mangaluru": {
        "foods": [
            ("Neer Dosa", 60),
            ("Mangalorean Fish Curry", 180),
            ("Goli Baje", 50)
        ],
        "places": [
            ("Panambur Beach", 10),
            ("Tannirbhavi Beach", 12),
            ("Kadri Temple", 5)
        ]
    },
    "Mandya": {
        "foods": [
            ("Ragi Mudde", 60),
            ("Maddur Vada", 30),
            ("Idli Vada", 50)
        ],
        "places": [
            ("KRS Dam", 25),
            ("Ranganathittu Bird Sanctuary", 20),
            ("Melukote", 35)
        ]
    },
    "Chennai": {
        "foods": [
            ("Idli Sambar", 50),
            ("Pongal", 60),
            ("Chettinad Chicken", 200)
        ],
        "places": [
            ("Marina Beach", 5),
            ("Kapaleeshwarar Temple", 8),
            ("Fort St. George", 6)
        ]
    },
    "Hyderabad": {
        "foods": [
            ("Hyderabadi Biryani", 200),
            ("Haleem", 180),
            ("Qubani Ka Meetha", 100)
        ],
        "places": [
            ("Charminar", 3),
            ("Golconda Fort", 11),
            ("Hussain Sagar", 6)
        ]
    },
    "Mumbai": {
        "foods": [
            ("Vada Pav", 25),
            ("Pav Bhaji", 100),
            ("Bombay Sandwich", 70)
        ],
        "places": [
            ("Gateway of India", 3),
            ("Marine Drive", 4),
            ("Juhu Beach", 10)
        ]
    },
    "Delhi": {
        "foods": [
            ("Chole Bhature", 100),
            ("Paratha", 80),
            ("Chaat", 50)
        ],
        "places": [
            ("India Gate", 4),
            ("Red Fort", 5),
            ("Qutub Minar", 15)
        ]
    },
    "Kolkata": {
        "foods": [
            ("Kathi Roll", 100),
            ("Rasgulla", 40),
            ("Mishti Doi", 50)
        ],
        "places": [
            ("Victoria Memorial", 4),
            ("Howrah Bridge", 5),
            ("Dakshineswar Temple", 12)
        ]
    },
    "Jaipur": {
        "foods": [
            ("Dal Baati Churma", 150),
            ("Ghewar", 100),
            ("Pyaaz Kachori", 40)
        ],
        "places": [
            ("Hawa Mahal", 2),
            ("Amber Fort", 11),
            ("City Palace", 2)
        ]
    },
    "Kochi": {
        "foods": [
            ("Appam and Stew", 120),
            ("Kerala Fish Curry", 180),
            ("Puttu and Kadala", 70)
        ],
        "places": [
            ("Fort Kochi", 5),
            ("Mattancherry Palace", 4),
            ("Marine Drive", 2)
        ]
    },
    "Goa (Panaji)": {
        "foods": [
            ("Goan Fish Curry", 200),
            ("Bebinca", 100),
            ("Prawn Balchao", 180)
        ],
        "places": [
            ("Miramar Beach", 3),
            ("Dona Paula", 7),
            ("Basilica of Bom Jesus", 10)
        ]
    },
    "Varanasi": {
        "foods": [
            ("Kachori Sabzi", 50),
            ("Banarasi Chaat", 60),
            ("Malaiyo", 80)
        ],
        "places": [
            ("Dashashwamedh Ghat", 2),
            ("Kashi Vishwanath Temple", 2),
            ("Sarnath", 10)
        ]
    },
    "Agra": {
        "foods": [
            ("Agra Petha", 100),
            ("Bedai and Jalebi", 60),
            ("Mughlai Paratha", 100)
        ],
        "places": [
            ("Taj Mahal", 5),
            ("Agra Fort", 3),
            ("Mehtab Bagh", 7)
        ]
    },
    "Pune": {
        "foods": [
            ("Misal Pav", 80),
            ("Puran Poli", 70),
            ("Mastani", 100)
        ],
        "places": [
            ("Shaniwar Wada", 2),
            ("Aga Khan Palace", 6),
            ("Sinhagad Fort", 30)
        ]
    }
}

# Application heading
st.title("🌍 ExploreVibe")
st.subheader("A Smart Travel, Local Food and Cultural Exploration App")

st.write(
    "Discover famous foods, local prices and nearby "
    "tourist destinations in different cities."
)

st.divider()

# Language selection
language = st.selectbox(
    "🌐 Select Your Language",
    list(translations.keys())
)

t = translations[language]

st.title(t["welcome"])
st.write(t["about"])

# City selection
city = st.selectbox(
    "🏙️ " + t["city"],
    list(cities.keys())
)

st.divider()

# Selected city information
st.header("📍 " + city)

# Food section
st.subheader("🍽️ " + t["food"])

food_data = cities[city]["foods"]

for food, price in food_data:
    with st.container(border=True):
        st.write("**" + food + "**")
        st.write(t["price"] + ": ₹" + str(price))

# Tourist places section
st.subheader("🗺️ " + t["places"])

place_data = cities[city]["places"]

for place, distance in place_data:
    with st.container(border=True):
        st.write("**" + place + "**")
        st.write(t["distance"] + ": " + str(distance) + " km")

st.divider()

st.success("Thank you for exploring with ExploreVibe! 🌍")

st.caption(
    "Note: Food prices and distances are approximate "
    "sample values for educational purposes."
)
