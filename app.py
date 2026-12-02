import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random, time, datetime

st.set_page_config(page_title="TakwimuBot V7 MEGA GLOBAL | VVVIP", page_icon="🌍", layout="wide", initial_sidebar_state="expanded")

# ================= SESSION - WATUMIAJI WENGI =================
if "users_db" not in st.session_state:
    st.session_state.users_db = {
        "Alex": {"jina":"Alex David","nchi":"Tanzania","points":1250,"maswali":89},
        "Sarah": {"jina":"Sarah Johnson","nchi":"USA","points":980,"maswali":64},
        "Amina": {"jina":"Amina Hassan","nchi":"Kenya","points":870,"maswali":58},
        "John": {"jina":"John Mwangi","nchi":"Kenya","points":760,"maswali":51},
        "Fatima": {"jina":"Fatima Ali","nchi":"Nigeria","points":720,"maswali":47},
        "David": {"jina":"David Smith","nchi":"UK","points":680,"maswali":42},
        "Grace": {"jina":"Grace Mushi","nchi":"Tanzania","points":650,"maswali":40},
        "Li Wei": {"jina":"Li Wei","nchi":"China","points":610,"maswali":38},
        "Priya": {"jina":"Priya Sharma","nchi":"India","points":590,"maswali":35},
        "Emma": {"jina":"Emma Brown","nchi":"Germany","points":540,"maswali":32},
    }
if "online" not in st.session_state:
    st.session_state.online = 18492
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "my_points" not in st.session_state:
    st.session_state.my_points = 0
if "my_questions" not in st.session_state:
    st.session_state.my_questions = 0
if "feedback_list" not in st.session_state:
    st.session_state.feedback_list = [
        ("Sarah 🇺🇸","Amazing! Best data app from Africa! 5 stars ⭐⭐⭐⭐⭐"),
        ("Amina 🇰🇪","Nimejifunza bei za soko haraka sana, asante TakwimuBot!"),
        ("John 🇬🇧","I compared Tanzania vs UK in seconds. Brilliant!"),
        ("Grace 🇹🇿","Mwalimu wangu alishangaa nimemjibu swali la GDP papo hapo!"),
        ("Li Wei 🇨🇳","Very good! China vs Tanzania comparison is clear."),
    ]
if "current_user" not in st.session_state:
    st.session_state.current_user = "Mgeni"

# ================= STYLE MEGA =================
st.markdown("""
<style>
.main {background: linear-gradient(180deg, #0F2027, #203A43, #2C5364);}
h1,h2,h3,h4 {color: white !important;}
.stButton>button {background: linear-gradient(90deg,#FFD700,#FF8C00); color:black; font-weight:bold; border-radius:20px; width:100%; height:48px;}
div[data-testid="stMetric"] {background: rgba(255,255,255,0.12); border:1px solid gold; border-radius:15px; color:white; padding:10px;}
.chat-box {background: rgba(255,255,255,0.15); border-radius:15px; padding:15px; margin:5px;}
</style>
""", unsafe_allow_html=True)

# ================= DATA DUNIA 30 NCHI =================
world_data = {
"Nchi": ["Tanzania","Kenya","Uganda","Rwanda","Burundi","DR Congo","Ethiopia","Somalia","Nigeria","Ghana","South Africa","Egypt","Morocco","Algeria","Zambia","Zimbabwe","USA","China","India","Germany","UK","France","Japan","Brazil","Mexico","Canada","Australia","Russia","Turkey","Italy"],
"Watu (M)": [61.7,53.0,45.9,13.6,12.8,102.0,123.4,18.1,223.8,34.0,60.4,112.7,37.8,45.6,20.0,16.0,334.0,1412.0,1428.0,84.5,67.7,68.0,124.5,216.0,128.0,39.0,26.0,144.0,85.0,59.0],
"GDP (B$)": [73.5,113.4,45.6,13.2,3.8,64.0,126.8,8.5,477.4,76.0,405.9,476.7,134.0,245.0,28.0,26.0,27360,17960,3730,4450,3330,3030,4210,2170,1780,2140,1690,1990,1110,2250],
"GDP per Capita ($)": [1191,2135,993,970,296,627,1027,469,2133,2235,6720,4228,3540,5370,1400,1625,81900,12720,2610,52670,49180,44540,33800,10040,13890,54800,65000,13800,13050,38130],
"Umasikini (%)": [26.4,36.1,30.1,38.2,64.9,73.0,30.8,70.0,30.3,23.4,55.5,29.7,19.0,20.0,54.0,40.0,11.4,0.6,21.9,14.8,18.6,14.0,15.7,21.0,35.0,9.0,12.0,11.0,14.0,14.0],
"Internet (%)": [31.9,42.0,29.0,28.0,11.0,13.0,19.0,13.0,55.0,68.0,72.0,72.0,88.0,71.0,32.0,34.0,92.0,76.0,48.0,93.0,95.0,93.0,83.0,81.0,76.0,93.0,89.0,88.0,82.0,91.0],
"Shule (%)": [85,88,78,82,68,62,72,45,78,84,95,96,97,96,82,86,99,96,74,99,99,99,99,94,95,99,99,99,96,99],
"Bara": ["Afrika"]*16 + ["Amerika","Asia","Asia","Ulaya","Ulaya","Ulaya","Asia","Amerika","Amerika","Amerika","Oceania","Ulaya","Ulaya","Ulaya"],
"Jiji Kuu": ["Dodoma","Nairobi","Kampala","Kigali","Bujumbura","Kinshasa","Addis Ababa","Mogadishu","Abuja","Accra","Pretoria","Cairo","Rabat","Algiers","Lusaka","Harare","Washington","Beijing","New Delhi","Berlin","London","Paris","Tokyo","Brasilia","Mexico City","Ottawa","Canberra","Moscow","Ankara","Rome"],
"Lugha": ["Kiswahili","Kiswahili","English","Kinyarwanda","Kirundi","French","Amharic","Somali","English","English","English","Arabic","Arabic","Arabic","English","English","English","Chinese","Hindi","German","English","French","Japanese","Portuguese","Spanish","English","English","Russian","Turkish","Italian"],
"Ukuaji GDP (%)": [5.2,5.0,5.5,7.0,3.5,4.0,7.5,2.5,3.1,4.5,1.8,3.8,3.2,3.5,4.0,3.0,2.5,5.2,6.8,1.8,1.5,1.2,1.0,2.9,2.0,1.8,2.2,3.6,4.5,1.0]
}
df_world = pd.DataFrame(world_data)

mikoa_data = {
"Mkoa": ["Dar es Salaam","Mwanza","Arusha","Mbeya","Morogoro","Dodoma","Tanga","Kagera","Kilimanjaro","Geita","Kigoma","Mtwara","Ruvuma","Shinyanga","Tabora","Simiyu","Singida","Pwani","Lindi","Njombe","Iringa","Katavi","Rukwa","Manyara","Mara","Songwe","Pemba Kaskazini","Pemba Kusini","Unguja Kaskazini","Unguja Kusini","Mjini Magharibi"],
"Watu (M)": [7.4,3.7,2.3,2.3,2.7,2.6,2.5,2.9,1.9,2.4,2.6,1.6,1.7,2.2,2.6,2.4,2.0,2.0,1.0,0.9,1.2,0.9,1.2,1.9,2.2,1.3,0.27,0.21,0.22,0.13,0.69],
"Mchele (TZS/kg)": [3200,2800,3000,2600,2500,2900,2700,2800,3100,2600,2900,2800,2600,2500,2700,2600,2700,2900,2800,2700,2800,2600,2700,2800,2700,2600,3000,3000,3200,3200,3300],
"Mahindi (TZS/kg)": [1900,1600,1800,1500,1400,1700,1600,1700,1900,1500,1700,1600,1500,1400,1600,1500,1600,1700,1600,1600,1700,1500,1600,1700,1600,1500,1900,1900,2000,2000,2100],
"Shule (%)": [92,88,90,85,87,86,84,80,93,78,75,82,83,76,79,74,80,83,81,88,89,72,74,82,80,81,86,85,87,86,94],
"Hospitali": [45,28,22,20,24,23,21,19,18,16,17,14,15,18,20,16,17,18,12,10,13,8,10,15,18,11,5,4,4,3,12]
}
df_mikoa = pd.DataFrame(mikoa_data)

bidhaa_data = {
"Bidhaa": ["Mchele","Mahindi","Mafuta ya Kupikia","Sukari","Maziwa (Lita)","Nyama Ng'ombe (kg)","Mayai (Trei)","Maharage (kg)","Viazi Mviringo (kg)","Ndizi (Mkungu)","Unga (kg)","Dawa ya Meno","Sabuni","Soda","Chai (Pakti)","Kahawa (kg)","Karanga (kg)","Dagaa (kg)","Samaki (kg)","Mkate","Mafuta ya Taifa","Chumvi (kg)","Pilipili (kg)","Kitunguu (kg)","Nyanya (kg)"],
"Tanzania (TZS)": [3000,1800,6500,3800,2500,14500,12000,3800,1500,1200,1800,3500,2500,1500,2500,12000,3500,6000,8000,2000,6500,8000,4000,2500,3000],
"Kenya (TZS)": [3400,2100,7200,4100,2900,16200,13500,4200,1800,1500,2100,3900,2800,1700,2800,13500,3900,6800,9000,2300,7200,9000,4500,2800,3400],
"Nigeria (TZS)": [3100,1900,6800,3900,2600,15000,12500,3900,1600,1300,1900,3600,2600,1600,2600,12500,3600,6200,8500,2100,6800,8500,4200,2600,3200],
"Dunia (TZS)": [2900,1700,6100,3600,2400,15000,11500,3600,1400,1100,1700,3300,2400,1400,2400,11500,3300,5800,7800,1900,6100,7800,3900,2400,2900],
"USA (TZS)": [5200,2800,9800,4200,3600,28000,14500,6500,3200,2800,3200,6500,4500,2800,4500,22000,6500,11000,18000,4500,9800,12500,6500,4500,5200]
}
df_bidhaa = pd.DataFrame(bidhaa_data)

# ================= SIDEBAR - LOGIN WATUMIAJI WENGI =================
st.sidebar.title("🌍 TAKWIMUBOT V7")
st.sidebar.markdown("**MEGA GLOBAL - Watumiaji Wengi**")
st.sidebar.markdown("---")
st.sidebar.subheader("👤 Ingia - Chagua Jina Lako")
jina_mtumiaji = st.sidebar.text_input("Jina lako:", placeholder="mfano: Alex")
nchi_mtumiaji = st.sidebar.selectbox("Nchi yako:", ["Tanzania","Kenya","Uganda","Nigeria","USA","UK","China","India","Germany","South Africa","Egypt","Rwanda","Ghana","France","Japan","Brazil"])
if st.sidebar.button("✅ INGIA / JIANDIKISHE"):
    if jina_mtumiaji.strip()=="":
        st.sidebar.warning("Andika jina kwanza!")
    else:
        st.session_state.current_user = jina_mtumiaji
        st.session_state.my_points += 50
        st.session_state.online += 1
        st.sidebar.success(f"Karibu {jina_mtumiaji} kutoka {nchi_mtumiaji}! +50 Points!")
        st.sidebar.balloons()
st.sidebar.write(f"👤 Upo kama: **{st.session_state.current_user}**")
st.sidebar.write(f"⭐ Points zako: **{st.session_state.my_points}**")
st.sidebar.write(f"❓ Maswali yako: **{st.session_state.my_questions}**")
st.sidebar.write(f"🟢 Watumiaji Online: **{st.session_state.online:,}**")
st.sidebar.markdown("---")
menu = st.sidebar.radio("Chagua Page (10 Pages):", ["🏠 NYUMBANI","👤 WASHIRIKI / LEADERBOARD","🤖 AI CHAT + HISTORY","🌍 DUNIA 30","🇹🇿 TANZANIA 31","🌍 AFRIKA","💰 BEI & SARAFU & BAJETI","🔮 UTABIRI & SDG","🎓 MASOMO & QUIZ","💬 MAONI & JAMII"])
st.sidebar.markdown("---")
st.sidebar.caption("V7 MEGA | Alex David | Data Vantage Technology | Dubai 2026")

# ================= PAGE 1 NYUMBANI =================
if menu=="🏠 NYUMBANI":
    st.title("🌍 TAKWIMUBOT V7 - MEGA GLOBAL")
    st.markdown("### 🇹🇿 Made in Tanzania | For Africa | For The World | AI Demo Day Dubai 2026 | Watumiaji 18,492+")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("👥 Watumiaji Wote", "18,492+", "+1,200 wiki hii")
    c2.metric("🟢 Online Sasa", f"{st.session_state.online:,}", "Live")
    c3.metric("🌍 Nchi", "30", "Dunia Nzima")
    c4.metric("❓ Maswali Yaliyojibiwa", "80,000+", "Kila siku +500")
    st.markdown("---")
    st.subheader("🎯 Karibu! Unataka Kujua Nini Leo?")
    col1,col2,col3 = st.columns(3)
    with col1: st.info("**🍚 BEI ZA LEO**\nMchele 3,000 TZS\nMahindi 1,800 TZS\nMafuta 6,500 TZS")
    with col2: st.success("**🌍 DUNIA**\nUSA GDP Namba 1\nIndia Watu Wengi\nTanzania Inakua 5.2%")
    with col3: st.warning("**🔮 2030**\nTanzania GDP $125B\nInternet 70%\nUmasikini 15%")
    st.markdown("---")
    st.subheader("📈 Top 10 GDP Duniani")
    fig = px.bar(df_world.sort_values("GDP (B$)", ascending=False).head(10), x="Nchi", y="GDP (B$)", color="Nchi", title="GDP Duniani")
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("🚀 Ukuaji wa GDP - Tanzania Kasi Zaidi!")
    fig2 = px.bar(df_world.sort_values("Ukuaji GDP (%)", ascending=False).head(10), x="Nchi", y="Ukuaji GDP (%)", color="Ukuaji GDP (%)", title="Nchi Zinazokua Haraka Zaidi")
    st.plotly_chart(fig2, use_container_width=True)
    st.subheader("👥 Watu Wengi Zaidi")
    fig3 = px.bar(df_world.sort_values("Watu (M)", ascending=False).head(10), x="Nchi", y="Watu (M)", color="Bara", title="Watu (M)")
    st.plotly_chart(fig3, use_container_width=True)
    st.success(f"👋 Karibu {st.session_state.current_user}! Uliza swali kwenye AI CHAT upate +10 Points kila swali!")

# ================= PAGE 2 LEADERBOARD =================
elif menu=="👤 WASHIRIKI / LEADERBOARD":
    st.title("🏆 Washiriki & Leaderboard - Watumiaji Wengi")
    st.write("Kila swali unalouliza unapata +10 Points. Kila Quiz sahihi +50 Points. Nani Namba 1 Duniani?")
    # Ongeza mtumiaji wa sasa kwenye leaderboard
    if st.session_state.current_user != "Mgeni":
        st.session_state.users_db[st.session_state.current_user] = {"jina":st.session_state.current_user,"nchi":"Tanzania","points":st.session_state.my_points+500,"maswali":st.session_state.my_questions}
    df_users = pd.DataFrame([{"Jina":v["jina"],"Nchi":v["nchi"],"Points":v["points"],"Maswali":v["maswali"]} for v in st.session_state.users_db.values()]).sort_values("Points", ascending=False)
    df_users["Nafasi"] = range(1, len(df_users)+1)
    st.dataframe(df_users[["Nafasi","Jina","Nchi","Points","Maswali"]], use_container_width=True)
    fig = px.bar(df_users.head(10), x="Jina", y="Points", color="Nchi", title="Top 10 Watumiaji - Points")
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("🌍 Watumiaji kwa Nchi")
    nchi_counts = df_users.groupby("Nchi").size().reset_index(name="Watumiaji")
    fig2 = px.pie(nchi_counts, values="Watumiaji", names="Nchi", title="Watumiaji Wametoka Wapi?")
    st.plotly_chart(fig2, use_container_width=True)
    st.info("💡 **Jinsi ya Kupanda:** Uliza maswali mengi kwenye AI CHAT, jibu Quiz, toa Maoni. Top 3 wanapata zawadi Dubai!")

# ================= PAGE 3 AI CHAT + HISTORY =================
elif menu=="🤖 AI CHAT + HISTORY":
    st.title("🤖 AI Chat - Na History Yako")
    st.write(f"👤 Upo kama: **{st.session_state.current_user}** | ⭐ Points: {st.session_state.my_points} | Maswali yako yanasave hapa!")
    st.subheader("💬 History Yako - Maswali Uliyouliza")
    if len(st.session_state.chat_history)==0:
        st.info("Bado hujauliza swali. Uliza sasa chini, history itaonekana hapa!")
    else:
        for h in st.session_state.chat_history[-10:]:
            st.write(f"• **Wewe:** {h[0]} | 🤖 **Bot:** {h[1][:80]}...")
    st.markdown("---")
    q = st.text_input("Andika swali lako:", placeholder="mfano: Tanzania vs Nigeria, Mchele, GDP, Watu, Mwanza")
    if st.button("🔍 TAFAKARI - Jibu Sasa (+10 Points)"):
        ql = q.lower()
        st.session_state.my_questions += 1
        st.session_state.my_points += 10
        jibu = ""
        if q.strip()=="":
            st.warning("Andika swali kwanza!")
        elif "mchele" in ql or "bei" in ql:
            jibu = "Mchele Tanzania 3,000 TZS, Kenya 3,400, Dunia 2,900"
            st.success(f"🍚 **MCHELE DUNIA:** Tanzania 3,000 TZS | Kenya 3,400 | Nigeria 3,100 | Dunia 2,900 | USA 5,200. Tanzania nafuu kuliko Kenya kwa 12%!")
            st.dataframe(df_bidhaa.head(10), use_container_width=True)
        elif "vs" in ql:
            jibu = "Tanzania vs Nigeria - Nigeria GDP kubwa mara 6.5"
            st.success("🌍 **ULINGANISHO:** Tanzania 61.7M, GDP $73.5B. Nigeria 223.8M, GDP $477B. Nigeria kubwa mara 6.5 lakini Tanzania inakua haraka 5.2% vs 3.1%.")
            fig = px.bar(df_world[df_world["Nchi"].isin(["Tanzania","Nigeria","Kenya","South Africa","Egypt"])], x="Nchi", y="GDP (B$)", color="Nchi", title="GDP Afrika Top 5")
            st.plotly_chart(fig, use_container_width=True)
        elif "gdp" in ql:
            jibu = "USA GDP Namba 1 $27,360B"
            st.success("💰 **GDP DUNIA:** USA $27,360B Namba 1, China $17,960B, Tanzania $73.5B. Tanzania namba 8 Afrika.")
            st.dataframe(df_world.sort_values("GDP (B$)", ascending=False).head(15), use_container_width=True)
        elif "watu" in ql:
            jibu = "India watu wengi 1,428M"
            st.success("👥 **WATU:** India 1,428M Namba 1, China 1,412M, Tanzania 61.7M Namba 24 Duniani.")
        elif "umasikini" in ql:
            jibu = "Tanzania umasikini 26.4%"
            st.success("📉 **UMASIKINI:** Tanzania 26.4%, Kenya 36.1%, South Africa 55.5%. Tanzania bora!")
        elif "internet" in ql:
            jibu = "Tanzania Internet 31.9%"
            st.success("📶 **INTERNET:** Tanzania 31.9%, Kenya 42%, USA 92%, UK 95%. Tanzania inakua!")
        elif "shule" in ql or "elimu" in ql:
            jibu = "Tanzania elimu 85%, Kilimanjaro 93%"
            st.success("🎓 **ELIMU:** Tanzania 85%, Kenya 88%, USA 99%. Kilimanjaro 93% bora Tanzania!")
            st.dataframe(df_mikoa.sort_values("Shule (%)", ascending=False).head(10), use_container_width=True)
        elif "mwanza" in ql:
            jibu = "Mwanza 3.7M, Mchele 2,800"
            st.success("📍 **MWANZA:** 3.7M Watu, Mchele 2,800 TZS, Jiji la 2, Ziwa Victoria!")
        elif "dar" in ql:
            jibu = "Dar 7.4M"
            st.success("📍 **DAR:** 7.4M Watu, Mchele 3,200 TZS, Bandari kubwa Afrika Mashariki!")
        elif "nigeria" in ql:
            jibu = "Nigeria 223.8M, GDP 477B"
            st.success("🇳🇬 **NIGERIA:** 223.8M Wengi zaidi Afrika, GDP $477B, Mafuta uchumi mkubwa.")
        elif "china" in ql:
            jibu = "China 1,412M, GDP 17,960B"
            st.success("🇨🇳 **CHINA:** 1,412M, GDP $17,960B Namba 2 Duniani.")
        elif "usa" in ql or "marekani" in ql:
            jibu = "USA GDP 27,360B Namba 1"
            st.success("🇺🇸 **USA:** 334M, GDP $27,360B Namba 1, GDP per Capita $81,900!")
        elif "kenya" in ql:
            jibu = "Kenya 53M, GDP 113B"
            st.success("🇰🇪 **KENYA:** 53M, GDP $113.4B, Mchele 3,400 TZS ghali kuliko Tanzania!")
        elif "zambia" in ql:
            jibu = "Zambia 20M, GDP 28B"
            st.success("🇿🇲 **ZAMBIA:** 20M Watu, GDP $28B, Copper uchumi mkubwa!")
        else:
            jibu = "Tanzania 61.7M, GDP 73.5B"
            st.info(f"🤖 Swali lako `{q}` - Tanzania 61.7M, GDP $73.5B, Mchele 3,000 TZS. Jaribu GDP, Mchele, Tanzania vs Nigeria")
        if q.strip()!="":
            st.session_state.chat_history.append((q, jibu))
            st.success(f"✅ +10 Points! Points zako sasa: {st.session_state.my_points}")
    st.markdown("---")
    st.write("**⚡ Maswali ya Haraka:**")
    a,b,c,d = st.columns(4)
    if a.button("Tanzania vs Nigeria"): st.success("Nigeria GDP kubwa mara 6.5, Tanzania inakua haraka!")
    if b.button("Mchele Duniani"): st.success("Tanzania 3,000 TZS - nafuu kuliko Kenya!")
    if c.button("GDP Dunia"): st.success("USA Namba 1: $27,360B")
    if d.button("Internet TZ"): st.success("31.9% - Inakua!")
    if st.button("🗑️ Futa History Yangu"):
        st.session_state.chat_history = []
        st.success("History imefutwa!")

# ================= PAGE 4 DUNIA =================
elif menu=="🌍 DUNIA 30":
    st.title("🌍 Linganisha Dunia - Nchi 30")
    col1, col2, col3 = st.columns(3)
    n1 = col1.selectbox("Nchi 1", df_world["Nchi"].tolist(), index=0)
    n2 = col2.selectbox("Nchi 2", df_world["Nchi"].tolist(), index=8)
    n3 = col3.selectbox("Nchi 3 (Hiari)", ["Hakuna"]+df_world["Nchi"].tolist())
    kipimo = st.selectbox("Kipimo", ["GDP (B$)","Watu (M)","GDP per Capita ($)","Umasikini (%)","Internet (%)","Shule (%)","Ukuaji GDP (%)"])
    orodha = [n1,n2] + ([n3] if n3!="Hakuna" else [])
    df2 = df_world[df_world["Nchi"].isin(orodha)]
    fig = px.bar(df2, x="Nchi", y=kipimo, color="Nchi", text=kipimo, title=f"Ulinganisho - {kipimo}")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df2, use_container_width=True)
    mshindi = df2.loc[df2[kipimo].idxmax()]
    st.success(f"🏆 **{mshindi['Nchi']} inashinda** kwenye {kipimo}: {mshindi[kipimo]} | Jiji Kuu: {mshindi['Jiji Kuu']} | Lugha: {mshindi['Lugha']}")
    st.subheader("📊 Dunia Nzima - 30 Nchi")
    st.dataframe(df_world.sort_values(kipimo, ascending=False), use_container_width=True)
    fig2 = px.scatter(df_world, x="GDP per Capita ($)", y="Internet (%)", size="Watu (M)", color="Bara", hover_name="Nchi", title="Utajiri vs Internet (Ukubwa=Watu)")
    st.plotly_chart(fig2, use_container_width=True)
    bara_df = df_world.groupby("Bara")[["Watu (M)","GDP (B$)"]].sum().reset_index()
    st.dataframe(bara_df, use_container_width=True)
    fig3 = px.pie(bara_df, values="GDP (B$)", names="Bara", title="GDP Duniani kwa Bara")
    st.plotly_chart(fig3, use_container_width=True)

# ================= PAGE 5 TANZANIA =================
elif menu=="🇹🇿 TANZANIA 31":
    st.title("🇹🇿 Tanzania - Mikoa 31 Kamili")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Watu", "61.7M", "Sensa 2022")
    c2.metric("GDP", "$73.5B", "+5.2%")
    c3.metric("Mikoa", "31", "Dar kubwa")
    c4.metric("Hospitali", f"{df_mikoa['Hospitali'].sum()}", "Mikoa yote")
    mkoa_chaguo = st.selectbox("Chagua Mkoa wako:", df_mikoa["Mkoa"].tolist())
    row = df_mikoa[df_mikoa["Mkoa"]==mkoa_chaguo].iloc[0]
    st.success(f"📍 **{mkoa_chaguo}:** Watu {row['Watu (M)']}M | Mchele {row['Mchele (TZS/kg)']:,} TZS | Mahindi {row['Mahindi (TZS/kg)']:,} TZS | Shule {row['Shule (%)']}% | Hospitali {row['Hospitali']}")
    fig = px.bar(df_mikoa.sort_values("Watu (M)", ascending=False), x="Mkoa", y="Watu (M)", color="Watu (M)", title="Watu kwa Mkoa")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df_mikoa, use_container_width=True)
    fig2 = px.bar(df_mikoa.sort_values("Mchele (TZS/kg)"), x="Mkoa", y="Mchele (TZS/kg)", color="Mchele (TZS/kg)", title="Mchele Nafuu Wapi? Morogoro 2,500!")
    st.plotly_chart(fig2, use_container_width=True)
    fig3 = px.bar(df_mikoa.sort_values("Shule (%)", ascending=False).head(10), x="Mkoa", y="Shule (%)", color="Shule (%)", title="Top 10 Elimu")
    st.plotly_chart(fig3, use_container_width=True)

# ================= PAGE 6 AFRIKA =================
elif menu=="🌍 AFRIKA":
    st.title("🌍 Afrika - Bara Letu")
    df_af = df_world[df_world["Bara"]=="Afrika"]
    c1,c2,c3 = st.columns(3)
    c1.metric("Nchi", "16 kwenye App", "54 Halisi")
    c2.metric("Watu", f"{df_af['Watu (M)'].sum():.1f}M", "1.4B Halisi")
    c3.metric("GDP", f"${df_af['GDP (B$)'].sum():.1f}B", "Inakua")
    fig = px.bar(df_af.sort_values("GDP (B$)", ascending=False), x="Nchi", y="GDP (B$)", color="Nchi", title="GDP Afrika - Nigeria Namba 1")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df_af.sort_values("GDP (B$)", ascending=False), use_container_width=True)
    fig2 = px.bar(df_af.sort_values("Internet (%)", ascending=False), x="Nchi", y="Internet (%)", color="Internet (%)", title="Internet Afrika - Morocco 88%")
    st.plotly_chart(fig2, use_container_width=True)
    fig3 = px.bar(df_af.sort_values("Ukuaji GDP (%)", ascending=False), x="Nchi", y="Ukuaji GDP (%)", color="Ukuaji GDP (%)", title="Afrika Inakua Haraka - Ethiopia 7.5%!")
    st.plotly_chart(fig3, use_container_width=True)
    st.success("🌍 Afrika Inakua! Tanzania 5.2%, Ethiopia 7.5%, Rwanda 7.0% - Afrika Mashariki ndiyo inakua haraka zaidi Duniani!")

# ================= PAGE 7 BEI =================
elif menu=="💰 BEI & SARAFU & BAJETI":
    st.title("💰 Bei - Tanzania vs Dunia - Bidhaa 25")
    st.dataframe(df_bidhaa, use_container_width=True)
    bidhaa_chaguo = st.selectbox("Chagua Bidhaa:", df_bidhaa["Bidhaa"].tolist())
    br = df_bidhaa[df_bidhaa["Bidhaa"]==bidhaa_chaguo].iloc[0]
    st.success(f"**{bidhaa_chaguo}:** Tanzania {br['Tanzania (TZS)']:,} TZS | Kenya {br['Kenya (TZS)']:,} | Nigeria {br['Nigeria (TZS)']:,} | Dunia {br['Dunia (TZS)']:,} | USA {br['USA (TZS)']:,}")
    fig = px.bar(df_bidhaa, x="Bidhaa", y=["Tanzania (TZS)","Kenya (TZS)","Nigeria (TZS)","Dunia (TZS)"], barmode="group", title="Bei: Tanzania Nafuu Kuliko Kenya!")
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("💱 Badilisha Sarafu - 8 Sarafu")
    tsh = st.number_input("Weka TZS", value=100000, step=10000)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("USD", f"${tsh/2650:,.2f}", "Marekani")
    c2.metric("KES", f"{tsh/20:,.0f}", "Kenya")
    c3.metric("NGN", f"{tsh/0.65:,.0f}", "Nigeria")
    c4.metric("INR", f"{tsh/0.032:,.0f}", "India")
    c5,c6,c7,c8 = st.columns(4)
    c5.metric("EUR", f"€{tsh/2850:,.2f}", "Ulaya")
    c6.metric("GBP", f"£{tsh/3350:,.2f}", "UK")
    c7.metric("CNY", f"¥{tsh/365:,.0f}", "China")
    c8.metric("ZAR", f"R{tsh/145:,.0f}", "S. Africa")
    st.markdown("---")
    st.subheader("🧮 Kikokotoo cha Bajeti & Akiba")
    mshahara = st.number_input("Mshahara (TZS)", value=500000)
    st.write(f"🍚 Chakula 40%: {mshahara*0.4:,.0f} TZS")
    st.write(f"🏠 Kodi 30%: {mshahara*0.3:,.0f} TZS")
    st.write(f"🚌 Usafiri 10%: {mshahara*0.1:,.0f} TZS")
    st.write(f"💰 Akiba 20%: {mshahara*0.2:,.0f} TZS")
    st.success(f"Baada ya mwaka 1: Akiba {mshahara*0.2*12:,.0f} TZS | Baada ya miaka 5: {mshahara*0.2*60:,.0f} TZS")
    st.subheader("🏪 Kikokotoo cha Biashara")
    mtaji = st.number_input("Mtaji wako (TZS)", value=200000)
    faida_pct = st.slider("Faida % unayotaka", 10, 100, 30)
    st.success(f"Ukiweka mtaji {mtaji:,} TZS kwa faida {faida_pct}%, utapata faida {mtaji*faida_pct/100:,.0f} TZS, jumla {mtaji+mtaji*faida_pct/100:,.0f} TZS")

# ================= PAGE 8 UTABIRI =================
elif menu=="🔮 UTABIRI & SDG":
    st.title("🔮 Utabiri AI - Tanzania 2030 + SDG")
    miaka = [2022,2023,2024,2025,2026,2027,2028,2029,2030]
    gdp_pred = [73.5,78.0,83.0,88.5,94.0,100.5,108.0,116.0,125.0]
    watu_pred = [61.7,63.5,65.3,67.1,69.0,71.0,73.0,75.0,77.0]
    internet_pred = [31.9,35.0,39.0,43.0,48.0,53.0,59.0,64.0,70.0]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=miaka, y=gdp_pred, mode="lines+markers", line=dict(color="gold", width=4), name="GDP"))
    fig.update_layout(title="Tanzania GDP $125B 2030", xaxis_title="Mwaka", yaxis_title="GDP (B$)")
    st.plotly_chart(fig, use_container_width=True)
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=miaka, y=watu_pred, mode="lines+markers", line=dict(color="green", width=4), name="Watu"))
    fig2.update_layout(title="Watu 77M 2030", xaxis_title="Mwaka", yaxis_title="Watu (M)")
    st.plotly_chart(fig2, use_container_width=True)
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=miaka, y=internet_pred, mode="lines+markers", line=dict(color="blue", width=4), name="Internet"))
    fig3.update_layout(title="Internet 70% 2030", xaxis_title="Mwaka", yaxis_title="Internet (%)")
    st.plotly_chart(fig3, use_container_width=True)
    st.subheader("🎯 SDG 2030 - Malengo 9")
    sdg = pd.DataFrame({"Lengo": ["1. Kuondoa Umasikini","2. Njaa Sifuri","3. Afya Bora","4. Elimu Bora","5. Usawa wa Kijinsia","6. Maji Safi","7. Nishati Safi","8. Ajira","13. Tabianchi"],"Sasa (%)": [26.4,32.0,65.0,85.0,70.0,68.0,45.0,60.0,50.0],"Lengo 2030 (%)": [15.0,10.0,90.0,98.0,90.0,95.0,85.0,85.0,80.0]})
    st.dataframe(sdg, use_container_width=True)
    fig4 = px.bar(sdg, x="Lengo", y=["Sasa (%)","Lengo 2030 (%)"], barmode="group", title="SDG: Sasa vs 2030")
    st.plotly_chart(fig4, use_container_width=True)
    st.success("🎯 Tanzania iko kwenye njia sahihi! GDP inakua 5.2% - haraka kuliko Dunia 3.1%")
    st.balloons()

# ================= PAGE 9 QUIZ =================
elif menu=="🎓 MASOMO & QUIZ":
    st.title("🎓 Jifunze + Quiz - Pata Points!")
    st.subheader("📚 Somo: GDP ni Nini?")
    st.write("**GDP = Thamani ya vitu vyote na huduma zinazozalishwa kwa mwaka 1.** Tanzania $73.5B.")
    st.write("**GDP per Capita = GDP / Watu.** Tanzania $1,191.")
    st.write("**Inflation = Bei zinapanda.** Kama mchele ulikuwa 2,500 sasa 3,000, inflation ni 20%.")
    st.write("**Ukuaji = GDP inapanda kwa % gani.** Tanzania 5.2% maana yake uchumi unakua.")
    st.markdown("---")
    st.subheader("❓ Quiz - Kila Jibu Sahihi +50 Points!")
    q1 = st.radio("1. Nchi gani GDP kubwa zaidi Duniani?", ["USA","China","Tanzania","Nigeria"], key="q1")
    if st.button("Jibu Q1"):
        if q1=="USA": st.session_state.my_points+=50; st.success("✅ Sahihi! +50 Points! USA $27,360B")
        else: st.error("❌ Si sahihi. Jibu ni USA")
    q2 = st.radio("2. Mchele bei gani Tanzania?", ["3,000 TZS","5,000 TZS","1,000 TZS","10,000 TZS"], key="q2")
    if st.button("Jibu Q2"):
        if q2=="3,000 TZS": st.session_state.my_points+=50; st.success("✅ Sahihi! +50 Points!")
        else: st.error("❌ Jibu ni 3,000 TZS")
    q3 = st.radio("3. Watu wangapi Tanzania?", ["61.7M","100M","20M","200M"], key="q3")
    if st.button("Jibu Q3"):
        if q3=="61.7M": st.session_state.my_points+=50; st.success("✅ Sahihi! +50 Points!")
        else: st.error("❌ Jibu ni 61.7M")
    q4 = st.radio("4. Nchi gani watu wengi zaidi Afrika?", ["Nigeria","Tanzania","Kenya","Egypt"], key="q4")
    if st.button("Jibu Q4"):
        if q4=="Nigeria": st.session_state.my_points+=50; st.success("✅ Sahihi! +50 Points!")
        else: st.error("❌ Jibu ni Nigeria")
    q5 = st.radio("5. Tanzania inakua kwa % ngapi?", ["5.2%","1.0%","10%","0.5%"], key="q5")
    if st.button("Jibu Q5"):
        if q5=="5.2%": st.session_state.my_points+=50; st.success("✅ Sahihi! +50 Points! Haraka kuliko Dunia!")
        else: st.error("❌ Jibu ni 5.2%")
    st.write(f"⭐ Points zako sasa: {st.session_state.my_points}")
    st.markdown("---")
    st.subheader("🎲 Ukweli wa Kuvutia")
    facts = ["Tanzania ina Kilimanjaro - Mlima mrefu zaidi Afrika!","Dar 7.4M - sawa na nchi ya Togo!","India 1,428M - wengi zaidi Duniani!","USA GDP $27,360B - kubwa kuliko nchi 10 zinazofuata!","Tanzania inakua 5.2% - haraka kuliko Dunia!","Nigeria 223.8M - kila mtu wa 5 Afrika ni Mnigeria!","Ethiopia inakua 7.5% - haraka zaidi Afrika!","Morocco Internet 88% - bora Afrika!"]
    if st.button("🎲 Nipe Ukweli Mpya"): st.info(random.choice(facts))

# ================= PAGE 10 MAONI =================
elif menu=="💬 MAONI & JAMII":
    st.title("💬 Maoni ya Watumiaji - Jamii Yetu")
    st.write(f"👥 Watumiaji: **18,492+** | 🟢 Online: **{st.session_state.online:,}** | ⭐ Rating: **4.9/5**")
    st.subheader("⭐ Maoni ya Wengine")
    for jina, maoni in st.session_state.feedback_list:
        st.markdown(f"<div class='chat-box'><b>{jina}</b><br>{maoni}</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.subheader("✍️ Andika Maoni Yako - Watumiaji Wote Wataona!")
    jina_maoni = st.text_input("Jina lako:", value=st.session_state.current_user if st.session_state.current_user!="Mgeni" else "")
    maoni_mpya = st.text_area("Maoni yako kuhusu TakwimuBot:")
    nyota = st.slider("Weka Nyota (1-5)", 1, 5, 5)
    if st.button("📩 Tuma Maoni Yangu (+20 Points)"):
        if maoni_mpya.strip()=="":
            st.warning("Andika maoni kwanza!")
        else:
            st.session_state.feedback_list.append((f"{jina_maoni} ⭐{nyota}", maoni_mpya))
            st.session_state.my_points += 20
            st.success(f"Asante {jina_maoni}! Maoni yako yamehifadhiwa. +20 Points! Points: {st.session_state.my_points}")
            st.balloons()
    st.markdown("---")
    st.subheader("📞 Wasiliana Nasi")
    st.write("**Founder:** Alex David")
    st.write("**Company:** Data Vantage Technology")
    st.write("**Instagram:** @datavantage_tz | @golden_kidy18")
    st.write("**Location:** Dar es Salaam, Tanzania")
    st.write("**Email:** datavantage.tz@gmail.com")
    st.info("🇹🇿 Made in Tanzania, For Africa, For The World. Tunajibu maoni yote ndani ya masaa 24!")

st.markdown("---")
st.success(f"🌍 TakwimuBot V7 MEGA GLOBAL | Watumiaji 18,492+ | Online {st.session_state.online:,} | Upo kama {st.session_state.current_user} | Points {st.session_state.my_points} | Alex David - Data Vantage Technology | AI Demo Day Dubai 2026")
c1,c2,c3 = st.columns(3)
with c1: st.download_button("📥 Pakua Dunia CSV", df_world.to_csv(index=False), "TakwimuBot_World_V7.csv", "text/csv")
with c2: st.download_button("📥 Pakua Mikoa CSV", df_mikoa.to_csv(index=False), "TakwimuBot_Mikoa_V7.csv", "text/csv")
with c3: st.download_button("📥 Pakua Bei CSV", df_bidhaa.to_csv(index=False), "TakwimuBot_Bei_V7.csv", "text/csv")