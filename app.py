
import streamlit as st
from google import genai
import asyncio
import edge_tts

# =====================================
# AI MOVIE RECAP AUTO
# =====================================

st.set_page_config(
    page_title="AI MOVIE RECAP AUTO",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI MOVIE RECAP AUTO")
st.caption("Myanmar Movie Recap Creator")

# Keep generated content
if "recap_text" not in st.session_state:
    st.session_state.recap_text = ""

if "audio_data" not in st.session_state:
    st.session_state.audio_data = None

# Gemini API
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=API_KEY)
except Exception:
    client = None

st.info(
    "ဒီ App သည် ဇာတ်ကားအချက်အလက်အပေါ်မူတည်ပြီး "
    "မြန်မာဘာသာ Recap ဇာတ်ညွှန်းရေးပေးပါသည်။"
)

# Movie information
st.header("🎥 Movie Information")

category = st.selectbox(
    "Movie Category",
    [
        "International Movie",
        "Ancient Rome / Gladiator"
    ]
)

if category == "International Movie":
    country = st.selectbox(
        "Movie Country",
        ["Korea", "China", "Japan", "India", "Other"]
    )
else:
    country = "Ancient Rome"

movie_name = st.text_input(
    "Movie Name",
    placeholder="ဇာတ်ကားအမည် ရေးထည့်ပါ"
)

duration = st.selectbox(
    "Video Duration",
    ["15 Minutes", "20 Minutes"]
)

style = st.selectbox(
    "Narration Style",
    [
        "မြန်မာစကားပြော သဘာဝပုံစံ",
        "စိတ်လှုပ်ရှားဖွယ် ပုံစံ",
        "ရုပ်ရှင်ဇာတ်ကြောင်း ပြောပြသည့်ပုံစံ"
    ]
)

story = st.text_area(
    "Movie Story / Information",
    placeholder="ဇာတ်ကားအကြောင်း သိထားသမျှ ရေးထည့်ပါ။"
)

# Copyright check
st.header("©️ Copyright Safety")

source_type = st.selectbox(
    "Media Source",
    [
        "Public Domain",
        "Creative Commons",
        "Licensed / Authorized",
        "Permission Not Confirmed"
    ]
)

copyright_ok = st.checkbox(
    "အသုံးပြုမည့် Media အတွက် ခွင့်ပြုချက်ရှိကြောင်း အတည်ပြုပါသည်"
)

st.warning(
    "ခွင့်ပြုချက်မရှိသော ဇာတ်ကားအပြည့်အစုံ သို့မဟုတ် "
    "မူပိုင်ခွင့်ရှိသော Video များကို ပြန်တင်ခြင်း မပြုပါနှင့်။"
)

# Generate recap
if st.button("Create Myanmar Recap", type="primary"):

    if not movie_name.strip():
        st.error("ဇာတ်ကားအမည် အရင်ထည့်ပါ။")

    elif not story.strip():
        st.error("ဇာတ်ကားအကြောင်း အချက်အလက် ထည့်ပါ။")

    elif not copyright_ok:
        st.error("Media အသုံးပြုခွင့်ကို အရင်အတည်ပြုပါ။")

    elif client is None:
        st.error(
            "Gemini API Key မတွေ့ပါ။ "
            "Streamlit Settings > Secrets ကို စစ်ဆေးပါ။"
        )

    else:
        prompt = f"""
သင်သည် မြန်မာဘာသာ Movie Recap ဇာတ်ညွှန်းရေးသားသူဖြစ်သည်။

ဇာတ်ကားအမည်: {movie_name}
အမျိုးအစား: {category}
နိုင်ငံ: {country}
ကြာချိန်: {duration}
ပြောပြပုံ: {style}

ဇာတ်ကားအကြောင်း:
{story}

လုပ်ဆောင်ရန် -

1. မြန်မာဘာသာဖြင့်သာ ရေးပါ။
2. စတင်ချိန်တွင် စိတ်ဝင်စားဖွယ် မိတ်ဆက်ပါ။
3. ဇာတ်လမ်းကို အစမှအဆုံး အစီအစဉ်တကျ ပြောပြပါ။
4. အရေးကြီးသော ဇာတ်ကောင်များနှင့် ဖြစ်ရပ်များကို ရှင်းပြပါ။
5. နားထောင်သူ စိတ်ဝင်စားစေရန် ဇာတ်ကြောင်းပြောဟန် အသုံးပြုပါ။
6. မူရင်းဇာတ်ကားထဲမှ စကားပြောခန်းများကို
   အရှည်ကြီး တိုက်ရိုက်မကူးပါနှင့်။
7. မသိသော အချက်အလက်များကို အမှန်ဟု မဖန်တီးပါနှင့်။
8. နောက်ဆုံးတွင် ဇာတ်သိမ်းနှင့် အနှစ်ချုပ် ထည့်ပါ။
9. {duration} ခန့် အသံဖတ်နိုင်မည့်
   အသေးစိတ် ဇာတ်ညွှန်းရေးပါ။
10. အပိုင်းခေါင်းစဉ်များ ခွဲရေးပါ။

မြန်မာ Movie Recap Script ကို အပြည့်အစုံရေးပါ။
"""

        try:
            with st.spinner("AI က ဇာတ်လမ်းရေးနေပါသည်..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            if not response.text:
                st.error("AI မှ ဇာတ်ညွှန်း မရရှိပါ။")
            else:
                st.session_state.recap_text = response.text
                st.session_state.audio_data = None
                st.success("မြန်မာ Movie Recap ရပါပြီ!")

        except Exception as e:
            st.error("AI ချိတ်ဆက်မှု မအောင်မြင်ပါ။")
            st.code(str(e))


# Display saved recap
if st.session_state.recap_text:

    st.divider()
    st.header("📝 Myanmar Recap Script")
    st.write(st.session_state.recap_text)

    st.download_button(
        "Download Recap TXT",
        st.session_state.recap_text,
        file_name="myanmar_movie_recap.txt",
        mime="text/plain"
    )

    # Voice generation
    st.subheader("🔊 မြန်မာအသံဖတ်ရန်")

    if st.button("အသံထုတ်မည်"):

        async def make_audio():
            communicate = edge_tts.Communicate(
                st.session_state.recap_text,
                "my-MM-ThihaNeural"
            )

            audio_chunks = []

            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    audio_chunks.append(chunk["data"])

            return b"".join(audio_chunks)

        try:
            with st.spinner("မြန်မာအသံ ထုတ်နေပါသည်..."):
                st.session_state.audio_data = asyncio.run(
                    make_audio()
                )

            st.success("အသံထုတ်ပြီးပါပြီ။")

        except Exception as e:
            st.error("အသံထုတ်ရာတွင် အမှားရှိနေပါသည်။")
            st.code(str(e))

    # Display saved audio
    if st.session_state.audio_data:

        st.audio(
            st.session_state.audio_data,
            format="audio/mp3"
        )

        st.download_button(
            "အသံ Download လုပ်မည်",
            st.session_state.audio_data,
            file_name="myanmar_recap.mp3",
            mime="audio/mpeg"
        )

st.divider()
st.caption("AI MOVIE RECAP AUTO | Version 4.0")
