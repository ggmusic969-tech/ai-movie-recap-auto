
import streamlit as st

st.set_page_config(
    page_title="AI MOVIE RECAP AUTO",
    page_icon="",
    layout="wide"
)

st.title(" AI MOVIE RECAP AUTO")
st.caption("Myanmar Movie Recap Creator")

st.info("ပထမအဆင့် စမ်းသပ်ဗားရှင်း")

st.header(" Movie Information")

movie_name = st.text_input("Movie Name")
country = st.selectbox(
    "Movie Country",
    ["Korea", "China", "Japan", "India", "Other"]
)

category = st.selectbox(
    "Movie Category",
    ["International Movie", "Ancient Rome / Gladiator"]
)

st.header(" Copyright Safety Check")

source_type = st.selectbox(
    "Media Source",
    [
        "Public Domain",
        "Creative Commons",
        "Licensed / Authorized",
        "Permission Not Confirmed"
    ]
)

permission = st.checkbox(
    "ဒီ Media ကို အသုံးပြုခွင့်ရှိကြောင်း စစ်ဆေးပြီးပါပြီ"
)

st.warning(
    "ခွင့်ပြုချက်မရှိသော ရုပ်ရှင်ဗီဒီယိုများကို "
    "အသုံးမပြုပါနှင့်။ Copyright စစ်ဆေးမှုသည် "
    "ချိုးဖောက်မှုမရှိကြောင်း အာမမခံနိုင်ပါ။"
)

st.header(" Recap Script")

duration = st.selectbox(
    "Video Duration",
    ["15 Minutes", "20 Minutes"]
)

language = st.selectbox(
    "Narration Language",
    ["Myanmar"]
)

if st.button("Create Recap Draft"):
    if not movie_name.strip():
        st.error("Movie Name ထည့်ပါ။")
    elif source_type == "Permission Not Confirmed" or not permission:
        st.error("Media အသုံးပြုခွင့်ကို အရင်စစ်ဆေးပါ။")
    else:
        st.success("အချက်အလက် စစ်ဆေးပြီးပါပြီ။")
        st.write("Movie:", movie_name)
        st.write("Country:", country)
        st.write("Category:", category)
        st.write("Duration:", duration)
        st.write("Language:", language)
        st.info(
            "နောက်အဆင့်တွင် AI ဇာတ်ကြောင်းရေးခြင်း၊ "
            "မြန်မာအသံထုတ်ခြင်းနှင့် Subtitle ထည့်ခြင်း "
            "လုပ်ဆောင်ချက်များကို တည်ဆောက်ပါမည်။"
        )

st.divider()
st.caption("AI MOVIE RECAP AUTO | Version 1.0")
