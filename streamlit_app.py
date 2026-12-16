
import streamlit as st

# ==========================================
# EXPLOREVIBE - KARNATAKA TRAVEL GUIDE
# ==========================================

st.set_page_config(
    page_title="ExploreVibe",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101d32, #172d3b);
    color: #fff7e8;
}
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
.hero {
    background: linear-gradient(120deg, #10243c, #176b70);
    padding: 38px 25px;
    border-radius: 22px;
    text-align: center;
    border: 1px solid #4b9b94;
    margin-bottom: 25px;
}
.hero h1 {
    color: #fff1d6;
    font-size: 48px;
}
.hero p {
    color: #d6e9e4;
    font-size: 17px;
}
.info-card {
    background: #20384a;
    border: 1px solid #47736f;
    padding: 18px;
    border-radius: 15px;
    margin-bottom: 12px;
}
.price {
    color: #75d6bd;
    font-weight: bold;
}
h1, h2, h3 {
    color: #f5e8cc !important;
}
.stButton button {
    background: #23877e;
    color: white;
    border-radius: 10px;
    border: none;
}
.stButton button:hover {
    background: #35a394;
    color: white;
}
label, .stMarkdown, p {
    color: #fff7e8;
}
div[data-baseweb="select"] {
    background-color: #fff7e8;
    border-radius: 8px;
}
hr {
    border-color: #47736f;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# LANGUAGE
# ==========================================

language = st.selectbox(
    "🌐 Choose your language / ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
    ["English", "ಕನ್ನಡ"]
)

kn = language == "ಕನ್ನಡ"

def T(english, kannada):
    return kannada if kn else english

# ==========================================
# CITY DATABASE
# Distances are approximate from city centre.
# Food prices are estimated per serving.
# ==========================================

cities = {
    "Ramanagara": {
        "emoji": "⛰️",
        "tag": "Silk City",
        "tag_kn": "ರೇಷ್ಮೆ ನಗರ",
        "description": "Explore rocky hills, nature, temples and local Karnataka food.",
        "description_kn": "ಬಂಡೆ ಬೆಟ್ಟಗಳು, ಪ್ರಕೃತಿ, ದೇವಾಲಯಗಳು ಮತ್ತು ಕರ್ನಾಟಕದ ಸ್ಥಳೀಯ ಆಹಾರವನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "places": [
            ("Ramadevara Betta", "ರಾಮದೇವರ ಬೆಟ್ಟ", "Hill and nature destination", "ಬೆಟ್ಟ ಮತ್ತು ಪ್ರಕೃತಿ ತಾಣ", 4),
            ("Janapada Loka", "ಜನಪದ ಲೋಕ", "Folk culture museum", "ಜಾನಪದ ಸಂಸ್ಕೃತಿ ವಸ್ತುಸಂಗ್ರಹಾಲಯ", 3),
            ("Mekedatu", "ಮೇಕೆದಾಟು", "Scenic river destination", "ಸುಂದರ ನದಿ ತಾಣ", 35),
            ("Channapatna", "ಚನ್ನಪಟ್ಟಣ", "Traditional wooden toys", "ಸಾಂಪ್ರದಾಯಿಕ ಮರದ ಆಟಿಕೆಗಳು", 15),
            ("Kanva Reservoir", "ಕಣ್ವ ಜಲಾಶಯ", "Peaceful reservoir", "ಶಾಂತ ಜಲಾಶಯ", 15)
        ],
        "foods": [
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional finger millet dish", "ಸಾಂಪ್ರದಾಯಿಕ ರಾಗಿ ಆಹಾರ", 40, 70),
            ("Bisi Bele Bath", "ಬಿಸಿ ಬೇಳೆ ಬಾತ್", "Rice, lentils and vegetables", "ಅನ್ನ, ಬೇಳೆ ಮತ್ತು ತರಕಾರಿಗಳು", 40, 80),
            ("Thatte Idli", "ತಟ್ಟೆ ಇಡ್ಲಿ", "Soft large idli", "ಮೃದುವಾದ ದೊಡ್ಡ ಇಡ್ಲಿ", 30, 60),
            ("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", "Crispy dosa with potato filling", "ಆಲೂಗಡ್ಡೆ ಮಸಾಲೆಯ ದೋಸೆ", 40, 90),
            ("Maddur Vada", "ಮದ್ದೂರು ವಡೆ", "Crispy onion snack", "ಗರಿಗರಿಯಾದ ಈರುಳ್ಳಿ ತಿಂಡಿ", 15, 30),
            ("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", "Traditional South Indian coffee", "ದಕ್ಷಿಣ ಭಾರತದ ಸಾಂಪ್ರದಾಯಿಕ ಕಾಫಿ", 15, 35)
        ],
        "stays": [
            ("Budget lodges", "ಕಡಿಮೆ ದರದ ವಸತಿಗೃಹಗಳು", "₹700–₹1,500"),
            ("Family hotels", "ಕುಟುಂಬ ಹೋಟೆಲ್‌ಗಳು", "₹1,500–₹3,000"),
            ("Resorts near nature", "ಪ್ರಕೃತಿಯ ಸಮೀಪದ ರೆಸಾರ್ಟ್‌ಗಳು", "₹2,500–₹5,000")
        ]
    },

    "Pavagada": {
        "emoji": "🌄",
        "tag": "Heritage & Hills",
        "tag_kn": "ಪಾರಂಪರಿಕ ತಾಣಗಳು ಮತ್ತು ಬೆಟ್ಟಗಳು",
        "description": "Discover historic places, temples and peaceful countryside.",
        "description_kn": "ಐತಿಹಾಸಿಕ ಸ್ಥಳಗಳು, ದೇವಾಲಯಗಳು ಮತ್ತು ಶಾಂತ ಗ್ರಾಮೀಣ ಪ್ರದೇಶಗಳನ್ನು ನೋಡಿ.",
        "places": [
            ("Pavagada Fort", "ಪಾವಗಡ ಕೋಟೆ", "Historic hill fort", "ಐತಿಹಾಸಿಕ ಬೆಟ್ಟದ ಕೋಟೆ", 2),
            ("Shani Temple", "ಶನಿ ದೇವಾಲಯ", "Popular temple", "ಪ್ರಸಿದ್ಧ ದೇವಾಲಯ", 3),
            ("Nagalamadike", "ನಾಗಲಮಡಿಕೆ", "Temple destination", "ದೇವಾಲಯದ ತಾಣ", 12),
            ("Pavagada Solar Park", "ಪಾವಗಡ ಸೌರ ಉದ್ಯಾನ", "Large solar energy park", "ದೊಡ್ಡ ಸೌರ ವಿದ್ಯುತ್ ಉದ್ಯಾನ", 15),
            ("Penukonda Fort", "ಪೆನುಕೊಂಡ ಕೋಟೆ", "Historic fort in nearby Andhra Pradesh", "ಆಂಧ್ರ ಪ್ರದೇಶದ ಸಮೀಪದ ಐತಿಹಾಸಿಕ ಕೋಟೆ", 45)
        ],
        "foods": [
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional millet food", "ಸಾಂಪ್ರದಾಯಿಕ ರಾಗಿ ಆಹಾರ", 35, 70),
            ("Jolada Rotti", "ಜೋಳದ ರೊಟ್ಟಿ", "Traditional jowar bread", "ಸಾಂಪ್ರದಾಯಿಕ ಜೋಳದ ರೊಟ್ಟಿ", 40, 80),
            ("Benne Dosa", "ಬೆಣ್ಣೆ ದೋಸೆ", "Butter dosa", "ಬೆಣ್ಣೆ ದೋಸೆ", 40, 90),
            ("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", "South Indian breakfast", "ದಕ್ಷಿಣ ಭಾರತದ ಉಪಹಾರ", 30, 60),
            ("Puliyogare", "ಪುಳಿಯೋಗರೆ", "Tamarind rice", "ಹುಣಸೆಹಣ್ಣಿನ ಅನ್ನ", 30, 60),
            ("Holige", "ಹೋಳಿಗೆ", "Sweet stuffed flatbread", "ಸಿಹಿ ತುಂಬಿದ ರೊಟ್ಟಿ", 25, 50)
        ],
        "stays": [
            ("Budget lodges", "ಕಡಿಮೆ ದರದ ವಸತಿಗೃಹಗಳು", "₹600–₹1,200"),
            ("Standard hotels", "ಸಾಮಾನ್ಯ ಹೋಟೆಲ್‌ಗಳು", "₹1,000–₹2,000"),
            ("Family accommodation", "ಕುಟುಂಬ ವಸತಿ", "₹1,500–₹2,500")
        ]
    },

    "Shivamogga": {
        "emoji": "🌿",
        "tag": "Gateway to Malnad",
        "tag_kn": "ಮಲೆನಾಡಿನ ಹೆಬ್ಬಾಗಿಲು",
        "description": "Experience waterfalls, forests, greenery and Malnad cuisine.",
        "description_kn": "ಜಲಪಾತಗಳು, ಕಾಡುಗಳು, ಹಸಿರು ಪರಿಸರ ಮತ್ತು ಮಲೆನಾಡಿನ ಆಹಾರವನ್ನು ಅನುಭವಿಸಿ.",
        "places": [
            ("Jog Falls", "ಜೋಗ ಜಲಪಾತ", "Famous waterfall", "ಪ್ರಸಿದ್ಧ ಜಲಪಾತ", 100),
            ("Sakrebailu Elephant Camp", "ಸಕ್ರೆಬೈಲು ಆನೆ ಶಿಬಿರ", "Elephant conservation centre", "ಆನೆ ಸಂರಕ್ಷಣಾ ಕೇಂದ್ರ", 14),
            ("Gajanur Dam", "ಗಾಜನೂರು ಅಣೆಕಟ್ಟು", "Scenic dam", "ಸುಂದರ ಅಣೆಕಟ್ಟು", 12),
            ("Tyavarekoppa Lion Safari", "ತ್ಯಾವರೆಕೊಪ್ಪ ಸಿಂಹ ಸಫಾರಿ", "Wildlife safari park", "ವನ್ಯಜೀವಿ ಸಫಾರಿ ಉದ್ಯಾನ", 10),
            ("Keladi", "ಕೆಳದಿ", "Historic heritage site", "ಐತಿಹಾಸಿಕ ಪಾರಂಪರಿಕ ತಾಣ", 75)
        ],
        "foods": [
            ("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Rice flour flatbread", "ಅಕ್ಕಿ ಹಿಟ್ಟಿನ ರೊಟ್ಟಿ", 30, 60),
            ("Neer Dosa", "ನೀರ್ ದೋಸೆ", "Soft rice crepe", "ಮೃದುವಾದ ಅಕ್ಕಿ ದೋಸೆ", 30, 60),
            ("Malnad Chicken", "ಮಲೆನಾಡು ಚಿಕನ್", "Regional chicken preparation", "ಮಲೆನಾಡಿನ ಶೈಲಿಯ ಚಿಕನ್", 120, 220),
            ("Kadle Saaru", "ಕಡಲೆ ಸಾರು", "Traditional chickpea curry", "ಕಡಲೆಕಾಳಿನ ಸಾರು", 50, 90),
            ("Pathrode", "ಪತ್ರೋಡೆ", "Colocasia leaf dish", "ಕೆಸುವಿನ ಎಲೆಯ ಖಾದ್ಯ", 40, 80),
            ("Holige", "ಹೋಳಿಗೆ", "Sweet traditional dish", "ಸಾಂಪ್ರದಾಯಿಕ ಸಿಹಿ ಖಾದ್ಯ", 25, 50)
        ],
        "stays": [
            ("Budget hotels", "ಕಡಿಮೆ ದರದ ಹೋಟೆಲ್‌ಗಳು", "₹800–₹1,500"),
            ("Family hotels", "ಕುಟುಂಬ ಹೋಟೆಲ್‌ಗಳು", "₹1,500–₹3,000"),
            ("Nature resorts", "ಪ್ರಕೃತಿ ರೆಸಾರ್ಟ್‌ಗಳು", "₹3,000–₹6,000")
        ]
    },

    "Madikeri": {
        "emoji": "🌳",
        "tag": "Scotland of Karnataka",
        "tag_kn": "ಕರ್ನಾಟಕದ ಸ್ಕಾಟ್ಲೆಂಡ್",
        "description": "Enjoy coffee plantations, misty hills and Coorg cuisine.",
        "description_kn": "ಕಾಫಿ ತೋಟಗಳು, ಮಂಜಿನ ಬೆಟ್ಟಗಳು ಮತ್ತು ಕೊಡಗಿನ ಆಹಾರವನ್ನು ಆನಂದಿಸಿ.",
        "places": [
            ("Abbey Falls", "ಅಬ್ಬೆ ಜಲಪಾತ", "Beautiful waterfall", "ಸುಂದರ ಜಲಪಾತ", 8),
            ("Raja's Seat", "ರಾಜಾಸೀಟ್", "Sunset viewpoint", "ಸೂರ್ಯಾಸ್ತದ ವೀಕ್ಷಣಾ ಸ್ಥಳ", 1),
            ("Madikeri Fort", "ಮಡಿಕೇರಿ ಕೋಟೆ", "Historic fort", "ಐತಿಹಾಸಿಕ ಕೋಟೆ", 1),
            ("Mandalpatti", "ಮಂಡಲಪಟ್ಟಿ", "Mountain viewpoint", "ಬೆಟ್ಟದ ವೀಕ್ಷಣಾ ಸ್ಥಳ", 18),
            ("Omkareshwara Temple", "ಓಂಕಾರೇಶ್ವರ ದೇವಸ್ಥಾನ", "Historic temple", "ಐತಿಹಾಸಿಕ ದೇವಸ್ಥಾನ", 1)
        ],
        "foods": [
            ("Kadambuttu", "ಕಡಂಬಟ್ಟು", "Steamed rice balls", "ಆವಿಯಲ್ಲಿ ಬೇಯಿಸಿದ ಅಕ್ಕಿ ಉಂಡೆಗಳು", 50, 90),
            ("Pandi Curry", "ಪಂದಿ ಕರಿ", "Traditional Coorg pork curry", "ಕೊಡಗಿನ ಸಾಂಪ್ರದಾಯಿಕ ಹಂದಿ ಮಾಂಸದ ಕರಿ", 180, 300),
            ("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Rice flour flatbread", "ಅಕ್ಕಿ ಹಿಟ್ಟಿನ ರೊಟ್ಟಿ", 30, 60),
            ("Coorgi Chicken Curry", "ಕೊಡವ ಚಿಕನ್ ಕರಿ", "Coorg-style chicken curry", "ಕೊಡಗಿನ ಶೈಲಿಯ ಚಿಕನ್ ಕರಿ", 140, 250),
            ("Bamboo Shoot Curry", "ಬಿದಿರಿನ ಮೊಳಕೆ ಸಾರು", "Local bamboo shoot dish", "ಸ್ಥಳೀಯ ಬಿದಿರಿನ ಮೊಳಕೆಯ ಖಾದ್ಯ", 80, 150),
            ("Coffee", "ಕಾಫಿ", "Fresh local coffee", "ತಾಜಾ ಸ್ಥಳೀಯ ಕಾಫಿ", 25, 60)
        ],
        "stays": [
            ("Budget homestays", "ಕಡಿಮೆ ದರದ ಹೋಂಸ್ಟೇಗಳು", "₹1,000–₹2,000"),
            ("Coffee estate stays", "ಕಾಫಿ ತೋಟದ ವಸತಿ", "₹2,000–₹4,000"),
            ("Luxury resorts", "ಐಷಾರಾಮಿ ರೆಸಾರ್ಟ್‌ಗಳು", "₹4,000–₹8,000")
        ]
    },

    "Mysuru": {
        "emoji": "🏰",
        "tag": "City of Palaces",
        "tag_kn": "ಅರಮನೆಗಳ ನಗರ",
        "description": "Explore royal heritage, beautiful gardens and Mysore sweets.",
        "description_kn": "ರಾಜಮನೆತನದ ಪರಂಪರೆ, ಸುಂದರ ಉದ್ಯಾನಗಳು ಮತ್ತು ಮೈಸೂರು ಸಿಹಿತಿಂಡಿಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "places": [
            ("Mysore Palace", "ಮೈಸೂರು ಅರಮನೆ", "Royal palace", "ರಾಜಮನೆತನದ ಅರಮನೆ", 2),
            ("Chamundi Hills", "ಚಾಮುಂಡಿ ಬೆಟ್ಟ", "Temple and city viewpoint", "ದೇವಾಲಯ ಮತ್ತು ನಗರದ ನೋಟ", 13),
            ("Brindavan Gardens", "ಬೃಂದಾವನ ಉದ್ಯಾನ", "Famous garden", "ಪ್ರಸಿದ್ಧ ಉದ್ಯಾನ", 21),
            ("St. Philomena's Church", "ಸೇಂಟ್ ಫಿಲೋಮಿನಾ ಚರ್ಚ್", "Historic church", "ಐತಿಹಾಸಿಕ ಚರ್ಚ್", 3),
            ("Mysore Zoo", "ಮೈಸೂರು ಮೃಗಾಲಯ", "Zoological garden", "ಪ್ರಾಣಿ ಸಂಗ್ರಹಾಲಯ", 2)
        ],
        "foods": [
            ("Mysore Masala Dosa", "ಮೈಸೂರು ಮಸಾಲೆ ದೋಸೆ", "Famous spicy dosa", "ಪ್ರಸಿದ್ಧ ಖಾರವಾದ ದೋಸೆ", 50, 100),
            ("Mysore Pak", "ಮೈಸೂರು ಪಾಕ್", "Traditional sweet", "ಸಾಂಪ್ರದಾಯಿಕ ಸಿಹಿತಿಂಡಿ", 30, 80),
            ("Mysore Bonda", "ಮೈಸೂರು ಬೋಂಡಾ", "Fried snack", "ಕರಿದ ತಿಂಡಿ", 25, 50),
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Millet-based dish", "ರಾಗಿ ಆಧಾರಿತ ಆಹಾರ", 40, 70),
            ("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", "Breakfast combination", "ಉಪಹಾರದ ಜೋಡಿ", 30, 60),
            ("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", "South Indian coffee", "ದಕ್ಷಿಣ ಭಾರತದ ಕಾಫಿ", 20, 40)
        ],
        "stays": [
            ("Budget hotels", "ಕಡಿಮೆ ದರದ ಹೋಟೆಲ್‌ಗಳು", "₹800–₹1,500"),
            ("Family hotels", "ಕುಟುಂಬ ಹೋಟೆಲ್‌ಗಳು", "₹1,500–₹3,500"),
            ("Luxury hotels", "ಐಷಾರಾಮಿ ಹೋಟೆಲ್‌ಗಳು", "₹3,500–₹7,000")
        ]
    },

    "Bengaluru": {
        "emoji": "🏙️",
        "tag": "Garden City",
        "tag_kn": "ಉದ್ಯಾನ ನಗರಿ",
        "description": "Discover gardens, city attractions, shopping and diverse food.",
        "description_kn": "ಉದ್ಯಾನಗಳು, ನಗರದ ಆಕರ್ಷಣೆಗಳು, ಶಾಪಿಂಗ್ ಮತ್ತು ವಿವಿಧ ಆಹಾರಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "places": [
            ("Lalbagh Botanical Garden", "ಲಾಲ್‌ಬಾಗ್ ಸಸ್ಯೋದ್ಯಾನ", "Historic botanical garden", "ಐತಿಹಾಸಿಕ ಸಸ್ಯೋದ್ಯಾನ", 5),
            ("Cubbon Park", "ಕಬ್ಬನ್ ಪಾರ್ಕ್", "Green city park", "ಹಸಿರು ನಗರ ಉದ್ಯಾನ", 3),
            ("Bangalore Palace", "ಬೆಂಗಳೂರು ಅರಮನೆ", "Royal palace", "ರಾಜಮನೆತನದ ಅರಮನೆ", 5),
            ("Vidhana Soudha", "ವಿಧಾನಸೌಧ", "Government landmark", "ಸರ್ಕಾರದ ಪ್ರಮುಖ ಕಟ್ಟಡ", 3),
            ("ISKCON Temple", "ಇಸ್ಕಾನ್ ದೇವಸ್ಥಾನ", "Famous temple", "ಪ್ರಸಿದ್ಧ ದೇವಸ್ಥಾನ", 10)
        ],
        "foods": [
            ("Benne Masala Dosa", "ಬೆಣ್ಣೆ ಮಸಾಲೆ ದೋಸೆ", "Butter-rich dosa", "ಬೆಣ್ಣೆ ಮಸಾಲೆ ದೋಸೆ", 60, 120),
            ("Thatte Idli", "ತಟ್ಟೆ ಇಡ್ಲಿ", "Soft plate-sized idli", "ಮೃದುವಾದ ತಟ್ಟೆ ಇಡ್ಲಿ", 30, 60),
            ("Bisi Bele Bath", "ಬಿಸಿ ಬೇಳೆ ಬಾತ್", "Rice and lentil dish", "ಅನ್ನ ಮತ್ತು ಬೇಳೆಯ ಖಾದ್ಯ", 40, 80),
            ("Mangalore Bajji", "ಮಂಗಳೂರು ಬಜ್ಜಿ", "Fried snack", "ಕರಿದ ತಿಂಡಿ", 30, 60),
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional millet dish", "ಸಾಂಪ್ರದಾಯಿಕ ರಾಗಿ ಖಾದ್ಯ", 40, 80),
            ("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", "Traditional coffee", "ಸಾಂಪ್ರದಾಯಿಕ ಕಾಫಿ", 20, 45)
        ],
        "stays": [
            ("Hostels and budget stays", "ಹಾಸ್ಟೆಲ್ ಮತ್ತು ಕಡಿಮೆ ದರದ ವಸತಿ", "₹700–₹1,500"),
            ("Business hotels", "ವ್ಯವಹಾರಿಕ ಹೋಟೆಲ್‌ಗಳು", "₹2,000–₹4,000"),
            ("Luxury hotels", "ಐಷಾರಾಮಿ ಹೋಟೆಲ್‌ಗಳು", "₹4,000–₹9,000")
        ]
    }
}

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🌍 ExploreVibe</h1>
    <p>Discover Karnataka • Taste Local Food • Find Your Stay</p>
    <p>ಅನ್ವೇಷಿಸಿ • ರುಚಿಸಿ • ನಿಮ್ಮ ವಸತಿಯನ್ನು ಹುಡುಕಿ</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    f"### {T('Your journey starts here ✨', 'ನಿಮ್ಮ ಪ್ರಯಾಣ ಇಲ್ಲಿ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ ✨')}"
)

st.write(
    T(
        "Choose a destination and explore its famous attractions, local food and accommodation options.",
        "ಒಂದು ಸ್ಥಳವನ್ನು ಆಯ್ಕೆಮಾಡಿ ಅದರ ಪ್ರಸಿದ್ಧ ತಾಣಗಳು, ಸ್ಥಳೀಯ ಆಹಾರ ಮತ್ತು ವಸತಿ ಆಯ್ಕೆಗಳನ್ನು ಅನ್ವೇಷಿಸಿ."
    )
)

# ==========================================
# LOCATION SELECTION
# ==========================================

st.markdown("---")
st.subheader(T("📍 Select Your Destination", "📍 ನಿಮ್ಮ ಸ್ಥಳವನ್ನು ಆಯ್ಕೆಮಾಡಿ"))

city_name = st.selectbox(
    T("Choose a Karnataka city", "ಕರ್ನಾಟಕದ ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ"),
    list(cities.keys())
)

city = cities[city_name]

st.markdown(
    f"""
    <div class="info-card">
        <h2>{city['emoji']} {city_name}</h2>
        <h4>{city['tag_kn'] if kn else city['tag']}</h4>
        <p>{city['description_kn'] if kn else city['description']}</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# TRAVEL TABS
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    T("🏞️ Places", "🏞️ ಸ್ಥಳಗಳು"),
    T("🍽️ Famous Food", "🍽️ ಪ್ರಸಿದ್ಧ ಆಹಾರ"),
    T("🏨 Stay", "🏨 ವಸತಿ"),
    T("🧭 Travel Planner", "🧭 ಪ್ರಯಾಣ ಯೋಜನೆ")
])

# ==========================================
# PLACES
# ==========================================

with tab1:
    st.subheader(T("Famous Places to Visit", "ಭೇಟಿ ನೀಡಬೇಕಾದ ಪ್ರಸಿದ್ಧ ಸ್ಥಳಗಳು"))

    for name, kn_name, desc, kn_desc, distance in city["places"]:
        st.markdown(
            f"""
            <div class="info-card">
                <h3>📍 {kn_name if kn else name}</h3>
                <p>{kn_desc if kn else desc}</p>
                <p class="price">
                    {T("Approximate distance from city centre:", "ನಗರ ಕೇಂದ್ರದಿಂದ ಅಂದಾಜು ದೂರ:")}
                    {distance} km
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        T(
            "Distances are approximate and may vary by route and starting point.",
            "ದೂರವು ಅಂದಾಜು ಮಾತ್ರ. ಮಾರ್ಗ ಮತ್ತು ಪ್ರಾರಂಭದ ಸ್ಥಳದ ಆಧಾರದ ಮೇಲೆ ಬದಲಾಗಬಹುದು."
        )
    )

# ==========================================
# FOOD
# ==========================================

with tab2:
    st.subheader(T("Taste the Local Food 😋", "ಸ್ಥಳೀಯ ಆಹಾರವನ್ನು ಸವಿಯಿರಿ 😋"))

    for name, kn_name, desc, kn_desc, low, high in city["foods"]:
        st.markdown(
            f"""
            <div class="info-card">
                <h3>🍴 {kn_name if kn else name}</h3>
                <p>{kn_desc if kn else desc}</p>
                <p class="price">
                    {T("Approximate price:", "ಅಂದಾಜು ಬೆಲೆ:")}
                    ₹{low} – ₹{high}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        T(
            "Prices are estimates per serving and vary by restaurant.",
            "ಬೆಲೆಗಳು ಒಂದು ಸರ್ವಿಂಗ್‌ಗೆ ಅಂದಾಜು ಮಾತ್ರ. ಹೋಟೆಲ್‌ಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗಬಹುದು."
        )
    )

# ==========================================
# ACCOMMODATION
# ==========================================

with tab3:
    st.subheader(T("Find Your Stay 🏨", "ನಿಮ್ಮ ವಸತಿಯನ್ನು ಹುಡುಕಿ 🏨"))

    for name, kn_name, price in city["stays"]:
        st.markdown(
            f"""
            <div class="info-card">
                <h3>🛏️ {kn_name if kn else name}</h3>
                <p class="price">
                    {T("Estimated price per night:", "ಒಂದು ರಾತ್ರಿಯ ಅಂದಾಜು ಬೆಲೆ:")}
                    {price}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.info(
        T(
            "These are accommodation categories and estimated prices, not verified hotel bookings. Check current availability before booking.",
            "ಇವು ವಸತಿ ವಿಭಾಗಗಳು ಮತ್ತು ಅಂದಾಜು ಬೆಲೆಗಳು ಮಾತ್ರ; ದೃಢೀಕೃತ ಹೋಟೆಲ್ ಬುಕಿಂಗ್‌ಗಳಲ್ಲ. ಬುಕ್ ಮಾಡುವ ಮೊದಲು ಲಭ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಿ."
        )
    )

# ==========================================
# TRAVEL PLANNER
# ==========================================

with tab4:
    st.subheader(T("Plan Your Trip ✨", "ನಿಮ್ಮ ಪ್ರಯಾಣವನ್ನು ಯೋಜಿಸಿ ✨"))

    traveller_count = st.number_input(
        T("Number of travellers", "ಪ್ರಯಾಣಿಕರ ಸಂಖ್ಯೆ"),
        min_value=1,
        max_value=20,
        value=2
    )

    days = st.number_input(
        T("Number of days", "ದಿನಗಳ ಸಂಖ್ಯೆ"),
        min_value=1,
        max_value=15,
        value=2
    )

    budget = st.number_input(
        T("Your total approximate budget (₹)", "ನಿಮ್ಮ ಒಟ್ಟು ಅಂದಾಜು ಬಜೆಟ್ (₹)"),
        min_value=500,
        max_value=500000,
        value=5000,
        step=500
    )

    selected_places = st.multiselect(
        T("Select places you want to visit", "ನೀವು ಭೇಟಿ ನೀಡಲು ಬಯಸುವ ಸ್ಥಳಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ"),
        [p[1] if kn else p[0] for p in city["places"]]
    )

    selected_foods = st.multiselect(
        T("Select food you want to try", "ನೀವು ಸವಿಯಲು ಬಯಸುವ ಆಹಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ"),
        [f[1] if kn else f[0] for f in city["foods"]]
    )

    if st.button(T("Create My Travel Plan 🚀", "ನನ್ನ ಪ್ರಯಾಣ ಯೋಜನೆಯನ್ನು ರಚಿಸಿ 🚀")):
        st.success(T("Your travel plan is ready!", "ನಿಮ್ಮ ಪ್ರಯಾಣ ಯೋಜನೆ ಸಿದ್ಧವಾಗಿದೆ!"))

        st.markdown(f"""
        ### {T("Your ExploreVibe Plan", "ನಿಮ್ಮ ExploreVibe ಯೋಜನೆ")}

        - **{T("Destination", "ಗಮ್ಯಸ್ಥಾನ")}:** {city_name}
        - **{T("Travellers", "ಪ್ರಯಾಣಿಕರು")}:** {traveller_count}
        - **{T("Days", "ದಿನಗಳು")}:** {days}
        - **{T("Total budget", "ಒಟ್ಟು ಬಜೆಟ್")}:** ₹{budget:,}

        **{T("Places selected", "ಆಯ್ಕೆ ಮಾಡಿದ ಸ್ಥಳಗಳು")}:**
        """)

        if selected_places:
            for place in selected_places:
                st.write("📍", place)
        else:
            st.write(T("No places selected.", "ಯಾವುದೇ ಸ್ಥಳ ಆಯ್ಕೆ ಮಾಡಿಲ್ಲ."))

        st.markdown(f"**{T('Foods selected', 'ಆಯ್ಕೆ ಮಾಡಿದ ಆಹಾರಗಳು')}:**")

        if selected_foods:
            for food in selected_foods:
                st.write("🍽️", food)
        else:
            st.write(T("No foods selected.", "ಯಾವುದೇ ಆಹಾರ ಆಯ್ಕೆ ಮಾಡಿಲ್ಲ."))

        st.info(
            T(
                "This is a basic trip plan. Travel, food and room costs should be checked before your journey.",
                "ಇದು ಮೂಲ ಪ್ರಯಾಣ ಯೋಜನೆ. ಪ್ರಯಾಣ, ಆಹಾರ ಮತ್ತು ಕೊಠಡಿ ವೆಚ್ಚಗಳನ್ನು ಪ್ರಯಾಣಕ್ಕೂ ಮೊದಲು ಪರಿಶೀಲಿಸಿ."
            )
        )

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    f"""
    <div style="text-align:center; padding:20px;">
        <h3>🌍 ExploreVibe</h3>
        <p>{T("Explore more. Experience more. Enjoy Karnataka!", "ಹೆಚ್ಚು ಅನ್ವೇಷಿಸಿ. ಹೆಚ್ಚು ಅನುಭವಿಸಿ. ಕರ್ನಾಟಕವನ್ನು ಆನಂದಿಸಿ!")}</p>
        <p>Made with ❤️ using Python and Streamlit</p>
    </div>
    """,
    unsafe_allow_html=True
)
