"""TripMate's lightweight, standalone Streamlit interface.

The itinerary is intentionally sample data until the TripMate backend is ready.
"""

from datetime import date, timedelta

import streamlit as st


st.set_page_config(
    page_title="TripMate · Your next trip, thoughtfully planned",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="expanded",
)

SAMPLE_DAYS = [
    {
        "label": "Arrive & unwind",
        "items": [
            ("09:30", "Arrive in Manali", "Check in, leave your bags, and take the morning slowly.", "Travel", 0),
            ("12:30", "Lunch at The Corner House", "A relaxed first meal with local Himachali favourites.", "Food", 650),
            ("15:00", "Old Manali stroll", "Explore the riverside lanes and settle into the mountain pace.", "Explore", 0),
            ("19:00", "Dinner near the river", "A warm, easy dinner close to your stay.", "Food", 900),
        ],
    },
    {
        "label": "A little adventure",
        "items": [
            ("08:00", "Breakfast at Café 1947", "Coffee, a hearty breakfast, and a view of the Beas.", "Breakfast", 550),
            ("09:30", "Solang Valley", "Take in the big mountain views; choose activities when you arrive.", "Outdoors", 700),
            ("13:00", "Lunch in the valley", "A simple local lunch and time to rest between stops.", "Lunch", 600),
            ("15:00", "Naggar Castle", "Visit the historic stone castle and its beautiful valley outlook.", "Culture", 150),
            ("19:00", "Dinner back in Manali", "An unhurried dinner and a free evening.", "Dinner", 850),
        ],
    },
    {
        "label": "Forest & fresh air",
        "items": [
            ("08:30", "Breakfast in town", "Start the day with a warm breakfast and a short drive.", "Breakfast", 500),
            ("10:00", "Jogini Falls trail", "A scenic walk through pine forest to the waterfall.", "Outdoors", 0),
            ("13:30", "Lunch in Vashisht", "Take a break in the village after your walk.", "Lunch", 650),
            ("16:00", "Hot springs & village lanes", "Spend the afternoon exploring at your own pace.", "Culture", 0),
        ],
    },
    {
        "label": "Make it your own",
        "items": [
            ("09:00", "Late breakfast", "A slower start with no rush to get anywhere.", "Breakfast", 500),
            ("11:00", "Explore at your own pace", "Browse the local market or choose a favourite spot to revisit.", "Explore", 0),
            ("14:00", "Lunch with a view", "Pick a sunny table and enjoy a long lunch.", "Lunch", 700),
            ("17:00", "Sunset lookout", "Wrap up the afternoon with one last mountain view.", "Outdoors", 0),
        ],
    },
    {
        "label": "One last mountain day",
        "items": [
            ("08:30", "Breakfast in Old Manali", "Revisit a favourite café for your last full day.", "Breakfast", 550),
            ("10:00", "Manu Temple & forest walk", "A peaceful walk through cedar forest to the temple.", "Culture", 0),
            ("13:00", "Long lunch", "Enjoy one more meal in town before a quiet afternoon.", "Lunch", 800),
            ("17:30", "Pack & relax", "Keep the evening open for souvenirs or a cosy night in.", "Free time", 0),
        ],
    },
    {
        "label": "Until next time",
        "items": [
            ("08:00", "Breakfast & check-out", "Have breakfast, check out, and keep essentials handy.", "Breakfast", 450),
            ("10:00", "Depart Manali", "Allow time for the return journey and a few scenic stops.", "Travel", 0),
        ],
    },
]


def inr(amount: int | float) -> str:
    return f"₹{amount:,.0f}"


def apply_styles() -> None:
    st.markdown(
        """
        <style>
          @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
          :root { --forest:#244b41; --ink:#202923; --muted:#77817b; --line:#e9ece8; --canvas:#f6f7f4; }
          .stApp { background:var(--canvas); color:var(--ink); font-family:'DM Sans',sans-serif; }
          [data-testid="stHeader"] { background:transparent; }
          [data-testid="stSidebar"] { background:#fff; border-right:1px solid var(--line); }
          [data-testid="stSidebar"] > div:first-child { padding-top:1.6rem; }
          .brand { color:var(--forest); font-size:1.18rem; font-weight:700; letter-spacing:.13em; margin:.25rem 0 2rem; }
          .brand small { display:block; font-size:.68rem; letter-spacing:.04em; color:#89938c; font-weight:500; margin-top:.12rem; }
          .eyebrow { color:#67877c; text-transform:uppercase; letter-spacing:.16em; font-size:.72rem; font-weight:700; }
          h1, h2, h3 { letter-spacing:-.035em; }
          h1 { font-family:'Playfair Display',serif !important; font-weight:700 !important; }
          .hero { background:linear-gradient(90deg,rgba(19,40,35,.86),rgba(19,40,35,.25)),url('https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?auto=format&fit=crop&w=2000&q=85') center 48%/cover; border-radius:24px; padding:3.2rem 3.4rem; min-height:270px; color:#fff; display:flex; flex-direction:column; justify-content:flex-end; margin:.35rem 0 1.3rem; }
          .hero h1 { color:white; font-size:clamp(2.5rem,5vw,4.6rem); margin:.45rem 0 .2rem; }
          .hero p { color:rgba(255,255,255,.84); font-size:1.02rem; max-width:38rem; margin:.2rem 0; }
          .surface { background:white; border:1px solid var(--line); border-radius:18px; padding:1.3rem 1.5rem; margin-bottom:1rem; }
          .surface-title { font-size:1.05rem; font-weight:700; margin-bottom:.9rem; }
          .day-pill { display:inline-block; background:white; border:1px solid var(--line); border-radius:999px; padding:.4rem .8rem; color:#53615a; font-size:.78rem; margin:0 .2rem .7rem 0; }
          .day-pill.active { background:var(--forest); border-color:var(--forest); color:white; }
          .activity { background:#fff; border:1px solid var(--line); border-radius:15px; padding:1rem 1.1rem; margin:.55rem 0; box-shadow:0 2px 7px rgba(20,40,30,.025); }
          .activity-time { color:#69877b; font-size:.78rem; font-weight:700; }
          .activity-name { color:var(--ink); font-size:1rem; font-weight:700; margin:.12rem 0; }
          .activity-detail { color:var(--muted); font-size:.87rem; }
          .activity-meta { color:#68776f; font-size:.78rem; margin-top:.45rem; }
          .chat-note { color:var(--muted); font-size:.87rem; line-height:1.6; }
          [data-testid="stMetric"] { background:white; border:1px solid var(--line); padding:1rem 1.1rem; border-radius:15px; }
          [data-testid="stMetricLabel"] { color:var(--muted); }
          [data-testid="stMetricValue"] { color:var(--forest); }
          .stButton > button[kind="primary"] { background:var(--forest); border-color:var(--forest); border-radius:12px; min-height:2.8rem; }
          .stButton > button { border-radius:11px; }
          .stTextInput input, .stNumberInput input, .stDateInput input, .stTextArea textarea, [data-baseweb="select"] > div { border-radius:10px; }
          div[data-testid="stForm"] { background:white; border:1px solid var(--line); border-radius:18px; padding:1.25rem 1.4rem; }
          .small-muted { color:var(--muted); font-size:.82rem; }
          @media(max-width:700px){ .hero{padding:2rem 1.5rem;min-height:230px} }
        </style>
        """,
        unsafe_allow_html=True,
    )


def sidebar() -> str:
    with st.sidebar:
        st.markdown('<div class="brand">✳ TRIPMATE<small>Your next trip, thoughtfully planned</small></div>', unsafe_allow_html=True)
        page = st.radio("Workspace", ["Plan a trip", "My itinerary"], label_visibility="collapsed", key="navigation")
        st.divider()
        st.caption("YOUR TRIP")
        if st.session_state.get("trip"):
            st.markdown(f"**{st.session_state.trip['destination']}**")
            st.caption(f"{st.session_state.trip['days']} days · {st.session_state.trip['travellers']} travellers")
        else:
            st.caption("Your first adventure starts here.")
        st.divider()
        st.markdown("<div class='small-muted'>A calm place to plan your next great escape.</div>", unsafe_allow_html=True)
    return page


def planning_page() -> None:
    st.markdown(
        '<section class="hero"><div class="eyebrow" style="color:#d2e3d9">YOUR NEXT ADVENTURE STARTS HERE</div><h1>Travel, your way.</h1><p>Tell us what you have in mind. We’ll help you turn it into a trip worth looking forward to.</p></section>',
        unsafe_allow_html=True,
    )
    left, right = st.columns([1.25, 0.75], gap="large")
    with left:
        st.subheader("Plan your getaway")
        st.caption("A few details are all we need to sketch out your trip.")
        with st.form("trip_form"):
            destination = st.text_input("Where would you like to go?", placeholder="e.g. Manali, Himachal Pradesh")
            c1, c2 = st.columns(2)
            with c1:
                days = st.number_input("How many days?", min_value=1, max_value=30, value=6)
                travellers = st.number_input("Travellers", min_value=1, max_value=20, value=2)
            with c2:
                budget = st.number_input("Budget per person (₹)", min_value=1000, max_value=10000000, value=30000, step=5000)
                start = st.date_input("When would you like to go?", value=date.today() + timedelta(days=30), min_value=date.today())
            interests = st.multiselect("What do you enjoy?", ["Nature", "Food", "Adventure", "Culture", "Relaxation", "Photography", "Local markets"] , default=["Nature", "Food"])
            notes = st.text_area("Anything else we should know?", placeholder="Travelling with kids, dietary needs, a slower pace…", height=85)
            submitted = st.form_submit_button("✳  Create my trip", type="primary", use_container_width=True)
        if submitted:
            if not destination.strip():
                st.error("Add a destination to get started.")
            else:
                st.session_state.trip = {"destination": destination.strip(), "days": int(days), "travellers": int(travellers), "budget": int(budget), "start": start, "interests": interests, "notes": notes.strip()}
                st.session_state.selected_day = 0
                st.session_state.chat = []
                st.session_state.navigation = "My itinerary"
                st.rerun()
    with right:
        st.markdown('<div class="surface"><div class="eyebrow">A GOOD TRIP FEELS LIKE YOU</div><h3 style="margin:.6rem 0">Thoughtful plans, room to wander.</h3><p class="chat-note">Build a day-by-day outline around your pace, your interests, and the places you want to see. Change anything as you go.</p></div>', unsafe_allow_html=True)
        st.image("https://images.unsplash.com/photo-1597074866923-dc0589150358?auto=format&fit=crop&w=1100&q=80", caption="The mountains are calling. Your pace is up to you.", use_container_width=True)
        st.markdown('<div class="surface"><div class="surface-title">A little inspiration</div><p class="chat-note">🏔️  A mountain escape<br><br>🌊  Slow days by the sea<br><br>🏙️  A weekend in the city</p></div>', unsafe_allow_html=True)


def itinerary_page() -> None:
    trip = st.session_state.get("trip")
    if not trip:
        st.info("Your itinerary will show up here once you create a trip.")
        if st.button("Plan your first trip", type="primary"):
            st.session_state.navigation = "Plan a trip"
            st.rerun()
        return

    dest = trip["destination"]
    st.markdown(
        f'<section class="hero"><div class="eyebrow" style="color:#d2e3d9">YOUR TRIP AT A GLANCE</div><h1>{dest}</h1><p>{trip["days"]} days · {trip["travellers"]} travellers · Starting {trip["start"].strftime("%b %d, %Y")}</p></section>',
        unsafe_allow_html=True,
    )
    st.markdown("<div class='eyebrow'>YOUR ITINERARY</div>", unsafe_allow_html=True)
    available = SAMPLE_DAYS[: min(int(trip["days"]), len(SAMPLE_DAYS))]
    tabs = st.tabs([f"Day {i + 1} · {d['label']}" for i, d in enumerate(available)])
    for i, (tab, day) in enumerate(zip(tabs, available)):
        with tab:
            overview, schedule = st.columns([0.32, 0.68], gap="large")
            with overview:
                st.markdown('<div class="surface-title">Trip overview</div>', unsafe_allow_html=True)
                st.metric("Destination", dest)
                st.metric("Travellers", trip["travellers"])
                st.metric("Per-person budget", inr(trip["budget"]))
                st.markdown("<div class='surface-title' style='margin-top:1.1rem'>Your interests</div>", unsafe_allow_html=True)
                st.write(" · ".join(trip["interests"]) if trip["interests"] else "Open to anything")
                if trip["notes"]:
                    st.caption(f"A note from you: {trip['notes']}")
            with schedule:
                st.markdown(f"### Day {i + 1}: {day['label']}")
                day_cost = 0
                for time, name, detail, category, cost in day["items"]:
                    day_cost += cost
                    st.markdown(f'<article class="activity"><div class="activity-time">{time}</div><div class="activity-name">{name}</div><div class="activity-detail">{detail}</div><div class="activity-meta">{category} &nbsp;·&nbsp; {inr(cost) if cost else "Free"}</div></article>', unsafe_allow_html=True)
                st.caption(f"Estimated activities and meals for this day · {inr(day_cost)}")
    st.divider()
    st.subheader("Make it yours")
    st.caption("This is a sample itinerary for now. Use the notes below to explore the kind of changes you'd like to make.")
    with st.form("refine_form", clear_on_submit=True):
        prompt = st.text_input("How would you like to adjust your trip?", placeholder="e.g. Make day 2 more adventurous, keep it under budget…", label_visibility="collapsed")
        sent = st.form_submit_button("Send a note", type="primary")
    if sent and prompt.strip():
        st.session_state.chat = st.session_state.get("chat", []) + [prompt.strip()]
    for message in st.session_state.get("chat", [])[-3:]:
        st.markdown(f"<div class='surface'><b>You asked</b><p class='chat-note' style='margin:.35rem 0 0'>{message}</p></div>", unsafe_allow_html=True)
    st.caption("AI trip changes will be available when the planner backend is connected.")


def main() -> None:
    apply_styles()
    page = sidebar()
    if page == "My itinerary":
        itinerary_page()
    else:
        planning_page()


if __name__ == "__main__":
    main()
