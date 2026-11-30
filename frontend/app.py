"""TripMate's lightweight, standalone Streamlit interface.

The itinerary is intentionally sample data until the TripMate backend is ready.
"""

from datetime import date, timedelta
from html import escape
import re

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
          [data-testid="stSidebar"] > div:first-child { padding-top:1.2rem; }
          .brand { color:var(--forest); font-size:1.18rem; font-weight:700; letter-spacing:.13em; margin:.25rem 0 2rem; }
          .brand small { display:block; font-size:.68rem; letter-spacing:.04em; color:#89938c; font-weight:500; margin-top:.12rem; }
          .side-nav { display:flex; align-items:center; gap:.8rem; color:#69736d; padding:.78rem .9rem; border-radius:12px; margin:.2rem 0; font-size:.94rem; }
          .side-nav.active { background:var(--forest); color:white; font-weight:700; }
          .eyebrow { color:#67877c; text-transform:uppercase; letter-spacing:.16em; font-size:.72rem; font-weight:700; }
          h1, h2, h3 { letter-spacing:-.035em; }
          h1 { font-family:'Playfair Display',serif !important; font-weight:700 !important; }
          .hero { background:linear-gradient(90deg,rgba(19,40,35,.82),rgba(19,40,35,.24)),url('https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?auto=format&fit=crop&w=2000&q=85') center 48%/cover; border-radius:20px; padding:2.1rem 2.5rem; min-height:190px; color:#fff; display:flex; flex-direction:column; justify-content:flex-end; margin:.1rem 0 1rem; }
          .hero h1 { color:white; font-size:clamp(2.1rem,4vw,3.5rem); margin:.35rem 0 .1rem; }
          .hero p { color:rgba(255,255,255,.84); font-size:.95rem; max-width:38rem; margin:.2rem 0; }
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
          .chat-head { background:var(--forest); color:white; padding:1rem 1.1rem; border-radius:16px 16px 0 0; margin-top:.1rem; }
          .chat-head small { color:rgba(255,255,255,.72); }
          .chat-empty { background:#fff; border:1px solid var(--line); border-radius:15px; padding:1rem; color:#505b54; font-size:.9rem; line-height:1.6; }
          .chat-empty p { margin:.15rem 0; }
          .trip-tag { display:inline-block; padding:.2rem .55rem; background:#edf4ef; border-radius:999px; color:#4f7667; font-size:.7rem; font-weight:700; }
          [data-testid="stMetric"] { background:white; border:1px solid var(--line); padding:1rem 1.1rem; border-radius:15px; }
          [data-testid="stMetricLabel"] { color:var(--muted); }
          [data-testid="stMetricValue"] { color:var(--forest); }
          .stButton > button[kind="primary"] { background:var(--forest); border-color:var(--forest); border-radius:12px; min-height:2.8rem; }
          .stButton > button { border-radius:11px; }
          .stTextInput input, .stNumberInput input, .stDateInput input, .stTextArea textarea, [data-baseweb="select"] > div { border-radius:10px; }
          [data-testid="stChatMessage"] { background:#fff; border:1px solid var(--line); border-radius:15px; padding:.7rem .8rem; }
          [data-testid="stChatInput"] { border-color:#c8d4ce; }
          .small-muted { color:var(--muted); font-size:.82rem; }
          @media(max-width:1100px){ section[data-testid="stMain"] div[data-testid="stHorizontalBlock"]{gap:1rem} }
          @media(max-width:700px){ .hero{padding:1.5rem;min-height:170px} }
        </style>
        """,
        unsafe_allow_html=True,
    )


def sidebar() -> None:
    with st.sidebar:
        st.markdown('<div class="brand">✳ &nbsp; ITINERA<small>Your Travel Brain</small></div>', unsafe_allow_html=True)
        st.markdown('<div class="side-nav">▣ &nbsp; Trips</div><div class="side-nav active">◫ &nbsp; Itinerary</div><div class="side-nav">▤ &nbsp; Bookings</div><div class="side-nav">♧ &nbsp; Pack &amp; Budget</div><div class="side-nav">▧ &nbsp; Documents</div>', unsafe_allow_html=True)
        st.divider()
        trip = st.session_state.get("trip")
        if trip:
            st.markdown("**TOTAL TRIP COST**")
            st.markdown(f"## {inr(trip['budget'])}")
            st.caption("Per person · Estimated")
            st.progress(.72)
            st.markdown('<div class="surface-title" style="margin-top:1rem">◉ &nbsp; AI CONFIDENCE</div><b style="color:#244b41">82 &nbsp; Good</b>', unsafe_allow_html=True)
            safe_destination = escape(str(trip["destination"]))
            st.markdown(f"<div class='chat-empty' style='margin-top:1.5rem'><b>{safe_destination.upper()}</b><br><br>Your adventure awaits<br><span class='small-muted'>{trip['days']} days · {safe_destination}</span></div>", unsafe_allow_html=True)
        else:
            st.markdown("**START PLANNING**")
            st.caption("Your first adventure starts with a message to Itinera AI.")
        st.divider()
        st.markdown("<div class='small-muted'>✳ &nbsp; Your travel brain, always curious.</div>", unsafe_allow_html=True)


def details_from_message(message: str) -> dict:
    details = {}
    days_match = re.search(r"\b(\d{1,2})\s*[- ]?days?\b|\bfor\s+(\d{1,2})\s+nights?\b", message, re.I)
    if days_match:
        details["days"] = int(days_match.group(1) or days_match.group(2))
    people_match = re.search(r"\b(\d{1,2})\s*(?:people|persons|travellers|travelers|adults|of us)\b", message, re.I)
    if people_match:
        details["travellers"] = int(people_match.group(1))
    budget_match = re.search(r"(?:₹|rs\.?\s?|inr\s*)([\d,]+(?:\.\d+)?\s*[kK]?)", message, re.I)
    if not budget_match:
        budget_match = re.search(r"\b(?:budget|under|around)\s*(?:of\s*)?(?:₹|rs\.?\s*|inr\s*)?([\d,]+(?:\.\d+)?\s*[kK]?)", message, re.I)
    if budget_match:
        amount = budget_match.group(1).replace(",", "").replace(" ", "")
        details["budget"] = int(float(amount[:-1]) * 1000) if amount.lower().endswith("k") else int(float(amount))
    destination_match = re.search(r"\b(?:to|in|visit)\s+([A-Za-z][A-Za-z ,'-]*?)(?=\s+(?:for|with|on|under|around|and|budget|from|in|during)\b|[,.;!?]|$)", message, re.I)
    if destination_match:
        details["destination"] = destination_match.group(1).strip(" ,.-")
    elif not st.session_state.get("trip", {}).get("destination"):
        # Also accept concise messages such as "Manali, 5 days, 2 people".
        first_part = re.split(r"[,;.!?]|\b\d{1,2}\s*[- ]?days?\b|\b\d+\s*(?:people|persons|travellers|travelers)\b", message, maxsplit=1, flags=re.I)[0]
        candidate = re.sub(r"^(?:hi|hello|hey|please\s+)?\s*(?:plan\s+(?:a\s+)?trip\s+)?", "", first_part, flags=re.I).strip(" ,.-")
        if candidate and len(candidate.split()) <= 5 and not re.search(r"\b(?:trip|travel|holiday|vacation)\b", candidate, re.I):
            details["destination"] = candidate.title()
    return details


def handle_message(message: str) -> str:
    st.session_state.messages.append({"role": "user", "content": message})
    parsed = details_from_message(message)
    trip = st.session_state.get("trip", {})
    trip.update(parsed)
    if parsed:
        trip.setdefault("destination", "")
        trip.setdefault("days", 0)
        trip.setdefault("travellers", 1)
        trip.setdefault("budget", 30000)
        trip.setdefault("start", date.today() + timedelta(days=30))
        trip.setdefault("interests", [])
        trip.setdefault("notes", "")
        st.session_state.trip = trip
    if not trip.get("destination"):
        response = "Lovely. Where would you like to go? You can tell me a destination, trip length, who’s travelling, and a budget all in one message."
    elif not trip.get("days"):
        response = f"{trip['destination']} sounds wonderful. How many days should I plan for?"
    elif not parsed and st.session_state.get("trip"):
        response = "Got it. I’ve added that to your trip preferences. Once the planner backend is connected, I’ll use it to update the itinerary."
    else:
        response = f"I’ve put together a {trip['days']}-day preview for {trip['destination']}. Choose a day to explore it. This is example content until the planner backend is connected."
    st.session_state.messages.append({"role": "assistant", "content": response})
    return response


def dashboard() -> None:
    sidebar()
    trip = st.session_state.get("trip")
    dest = trip.get("destination") if trip else "Your next adventure"
    meta = f"{trip['days']} days · {trip['travellers']} travellers" if trip else "Your trip, thoughtfully planned"
    st.markdown(f'<section class="hero"><div class="eyebrow" style="color:#d2e3d9">TRIP ITINERARY</div><h1>{escape(str(dest))}</h1><p>{meta}</p></section>', unsafe_allow_html=True)

    if trip and trip.get("days"):
        count = min(int(trip["days"]), 30)
        day_names = [SAMPLE_DAYS[i]["label"] if i < len(SAMPLE_DAYS) else "Explore at your pace" for i in range(count)]
        selected = st.radio("Trip days", range(count), format_func=lambda i: f"Day {i + 1} · {day_names[i]}", horizontal=True, label_visibility="collapsed", key="day_selector")
    else:
        selected = None
        st.caption("Your day-by-day plan will appear here after we have a destination and trip length.")

    overview, plan, chat = st.columns([0.24, 0.48, 0.28], gap="medium")
    with overview:
        st.markdown('<div class="surface-title">Trip overview</div>', unsafe_allow_html=True)
        if trip and trip.get("destination"):
            st.markdown(f'<div class="surface"><div class="eyebrow">DESTINATION</div><b style="font-size:1.15rem">📍 &nbsp;{escape(str(trip["destination"]))}</b><br><br><div class="eyebrow">TRIP LENGTH</div><b>{trip["days"]} days</b><br><br><div class="eyebrow">TRAVELLERS</div><b>{trip["travellers"]}</b></div>', unsafe_allow_html=True)
            st.markdown('<div class="surface-title">Budget overview</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="surface"><p>✈️ &nbsp; Travel <b style="float:right">{inr(trip["budget"] * .38)}</b></p><hr><p>⌂ &nbsp; Stay <b style="float:right">{inr(trip["budget"] * .32)}</b></p><hr><p>◉ &nbsp; Activities <b style="float:right">{inr(trip["budget"] * .16)}</b></p><hr><p>☷ &nbsp; Food <b style="float:right">{inr(trip["budget"] * .14)}</b></p></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="chat-empty"><p><b>Your trip overview</b></p><p>Destination, trip length and budget will appear here as we plan together.</p></div>', unsafe_allow_html=True)
    with plan:
        if trip and selected is not None:
            day = SAMPLE_DAYS[selected] if selected < len(SAMPLE_DAYS) else {
                "label": "Explore at your pace",
                "items": [("09:00", f"A day at your own pace in {dest}", "Keep the schedule open and follow what interests you.", "Explore", 0)],
            }
            st.markdown(f'<div class="eyebrow">DAY {selected + 1}</div><h3 style="margin:.25rem 0 1rem">{day_names[selected]} in {escape(str(dest))}</h3>', unsafe_allow_html=True)
            day_cost = 0
            for time, name, detail, category, cost in day["items"]:
                day_cost += cost
                name = escape(name.replace("Manali", dest))
                detail = escape(detail.replace("Manali", dest))
                st.markdown(f'<article class="activity"><div class="activity-time">{time}</div><div class="activity-name">{name}</div><div class="activity-detail">{detail}</div><div class="activity-meta">{category} &nbsp;·&nbsp; {inr(cost) if cost else "Free"}</div></article>', unsafe_allow_html=True)
            st.caption(f"Estimated activities and meals · {inr(day_cost)}")
            st.caption("Sample itinerary preview · connect the backend to generate destination-specific plans.")
        else:
            st.markdown('<div class="surface" style="min-height:280px;display:grid;place-items:center;text-align:center"><div><div style="font-size:2rem">✳</div><h3>Your itinerary is taking shape</h3><p class="chat-note">Tell Itinera where you’re going and how long you have.<br>Your plan will appear here, one day at a time.</p></div></div>', unsafe_allow_html=True)
    with chat:
        st.markdown('<div class="chat-head"><b>✳ &nbsp; Itinera AI</b><br><small>Ask me to plan or change your trip</small></div>', unsafe_allow_html=True)
        if "messages" not in st.session_state:
            st.session_state.messages = [{"role": "assistant", "content": "Hi! Tell me where you’d like to go and for how long. You can include your budget and who’s travelling, too."}]
        for item in st.session_state.messages:
            with st.chat_message(item["role"]):
                st.write(item["content"])
        prompt = st.chat_input("e.g. Plan 5 days in Manali for 2…", key="planner_chat_input")
        if prompt:
            handle_message(prompt)
            st.rerun()
        st.markdown("<div class='small-muted'>Enter to send · Your plan appears day by day</div>", unsafe_allow_html=True)


def main() -> None:
    apply_styles()
    dashboard()


if __name__ == "__main__":
    main()
