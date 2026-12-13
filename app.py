
import streamlit as st
from google import genai

st.set_page_config(
    page_title="AI MOVIE RECAP AUTO",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI MOVIE RECAP AUTO")
st.caption("Myanmar Movie Recap Creator")

try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=API_KEY)
except Exception:
    client = None

st.header("🎥 Movie Information")

movie_name = st.text_input("Movie Name")

country = st.selectbox(
    "Movie Country",
    ["Korea", "China", "Japan", "India", "Other"]
)

category = st.selectbox(
    "Movie Category",
    ["International Movie", "Ancient Rome / Gladiator"]
)

duration = st.selectbox(
    "Video Duration",
    ["15 Minutes", "20 Minutes"]
)

synopsis = st.text_area(
    "Movie Story / Information",
    placeholder="ဒီဇာတ်ကားအကြောင်း သိထားတဲ့ အချက်အလက်တွေ ရေးပါ..."
)

st.header("©️ Copyright Safety")

source = st.selectbox(
    "Media Source",
    ["Public Domain", "Creative Commons",
     "Licensed / Authorized", "Permission Not Confirmed"]
)

permission = st.checkbox(
    "Media အသုံးပြုခွင့်ရှိကြောင်း စစ်ဆေးပြီးပါပြီ"
)

st.warning(
    "Copyright ချိုးဖောက်မှုမရှိကြောင်း 100% အာမခံမရပါ။ "
    "ခွင့်ပြုချက်ရှိသော Media များသာ အသုံးပြုပါ။"
)

if st.button("✨ Create Myanmar Recap"):

    if not movie_name.strip():
        st.error("Movie Name ထည့်ပါ။")

    elif not synopsis.strip():
        st.error("Movie အကြောင်းအချက်အလက် ထည့်ပါ။")

    elif source == "Permission Not Confirmed" or not permission:
        st.error("Media အသုံးပြုခွင့်ကို အရင်စစ်ဆေးပါ။")

    elif client is None:
        st.error("Gemini API Key မတွေ့ပါ။ Secrets ကိုစစ်ပါ။")

    else:
        with st.spinner("AI က မြန်မာဇာတ်ကြောင်းရေးနေပါတယ်..."):
            try:
                prompt = f"""
သင်သည် မြန်မာဘာသာဖြင့် Movie Recap ရေးသားသူဖြစ်သည်။

Movie: {movie_name}
Country: {country}
Category: {category}
Duration: {duration}

အောက်ပါအချက်အလက်များကိုသာ အခြေခံပါ။
မသိသောဇာတ်ကွက်များကို မဖန်တီးပါနှင့်။

Story Information:
{synopsis}

လုပ်ဆောင်ရန်:
1. မြန်မာစကားပြောသဘာဝကျကျ ရေးပါ။
2. စိတ်ဝင်စားဖွယ် မိတ်ဆက်ပါ။
3. ဇာတ်လမ်းကို အစဉ်လိုက် ရှင်းပြပါ။
4. ကိုယ်ပိုင်သုံးသပ်ချက် ထည့်ပါ။
5. နိဂုံးချုပ်ပါ။
6. မူရင်းဇာတ်ညွှန်းကို ကူးမချပါနှင့်။
7. ရုပ်ရှင်ထဲက Dialogue များကို မကူးပါနှင့်။
8. မိနစ် {duration} ခန့်အတွက် အသေးစိတ်ရေးပါ။

မြန်မာဘာသာဖြင့် ရေးပါ။
"""

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                    config={"max_output_tokens": 8192}
                )

                st.success("မြန်မာ Movie Recap ရပါပြီ!")
                st.subheader("📝 Myanmar Recap Script")
                st.write(response.text)

                st.download_button(
                    "Download Recap TXT",
                    response.text,
                    file_name="myanmar_recap.txt"
                )

            except Exception as e:
                st.error("AI ချိတ်ဆက်မှု မအောင်မြင်ပါ။")
                st.code(str(e))

st.divider()
st.caption("AI MOVIE RECAP AUTO | Version 2.0")
