
import streamlit as st
from google import genai
import edge_tts
import asyncio
import tempfile
import subprocess
import shutil
import os
import re

# =====================================
# AI MOVIE RECAP AUTO VERSION 5.0
# =====================================

st.set_page_config(
    page_title="AI MOVIE RECAP AUTO",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI MOVIE RECAP AUTO")
st.caption("Myanmar Movie Recap Creator | Version 5.0")

# Save data during app session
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


# =====================================
# TEXT CHUNK FUNCTION
# =====================================

def split_text(text, max_chars=2200):
    sentences = re.split(r'(?<=[။.!?])\s*', text.strip())

    chunks = []
    current = ""

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        if len(sentence) > max_chars:
            if current:
                chunks.append(current)
                current = ""

            for i in range(0, len(sentence), max_chars):
                chunks.append(sentence[i:i + max_chars])

        elif len(current) + len(sentence) + 1 <= max_chars:
            current = (current + " " + sentence).strip()

        else:
            if current:
                chunks.append(current)
            current = sentence

    if current:
        chunks.append(current)

    return chunks


# =====================================
# MOVIE INFORMATION
# =====================================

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
    placeholder="ဇာတ်ကားအကြောင်း သိထားသမျှ ရေးထည့်ပါ။",
    height=180
)


# =====================================
# COPYRIGHT SAFETY
# =====================================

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


# =====================================
# GENERATE RECAP
# =====================================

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
            "Streamlit Secrets ကို စစ်ဆေးပါ။"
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
2. စိတ်ဝင်စားဖွယ် မိတ်ဆက်ပါ။
3. ဇာတ်လမ်းကို အစမှအဆုံး အစီအစဉ်တကျ ပြောပြပါ။
4. အရေးကြီးသော ဇာတ်ကောင်များနှင့် ဖြစ်ရပ်များကို ရှင်းပြပါ။
5. နားထောင်သူ စိတ်ဝင်စားစေရန် ဇာတ်ကြောင်းပြောဟန် အသုံးပြုပါ။
6. မူရင်းဇာတ်ကားထဲမှ စကားပြောခန်းများကို
   အရှည်ကြီး တိုက်ရိုက်မကူးပါနှင့်။
7. မသိသော အချက်အလက်များကို အမှန်ဟု မဖန်တီးပါနှင့်။
8. ဇာတ်သိမ်းနှင့် အနှစ်ချုပ် ထည့်ပါ။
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

                st.success("မြန်မာ Movie Recap ရပါပြီ။")

        except Exception as e:
            st.error("AI ချိတ်ဆက်မှု မအောင်မြင်ပါ။")
            st.code(str(e))


# =====================================
# DISPLAY RECAP
# =====================================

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

    # =================================
    # GENERATE FULL AUDIO
    # =================================

    st.subheader("🔊 မြန်မာအသံဖတ်ရန်")

    if st.button("အသံအပြည့်အစုံ ထုတ်မည်"):

        if shutil.which("ffmpeg") is None:
            st.error(
                "FFmpeg မတွေ့ပါ။ packages.txt ထဲမှာ ffmpeg ပါမပါ စစ်ပါ။"
            )

        else:

            async def create_audio(text, output_folder):

                chunks = split_text(text)

                audio_files = []

                progress = st.progress(0)
                status = st.empty()

                for index, chunk in enumerate(chunks):

                    status.write(
                        f"အသံထုတ်နေပါသည်... {index + 1}/{len(chunks)}"
                    )

                    audio_path = os.path.join(
                        output_folder,
                        f"part_{index:03d}.mp3"
                    )

                    communicate = edge_tts.Communicate(
                        chunk,
                        "my-MM-ThihaNeural"
                    )

                    await communicate.save(audio_path)

                    audio_files.append(audio_path)

                    progress.progress(
                        (index + 1) / len(chunks)
                    )

                return audio_files

            try:

                with tempfile.TemporaryDirectory() as temp_folder:

                    audio_files = asyncio.run(
                        create_audio(
                            st.session_state.recap_text,
                            temp_folder
                        )
                    )

                    list_path = os.path.join(
                        temp_folder,
                        "audio_list.txt"
                    )

                    with open(list_path, "w", encoding="utf-8") as file:

                        for audio_path in audio_files:

                            safe_path = audio_path.replace("'", "'\\''")

                            file.write(
                                "file '" + safe_path + "'\n"
                            )

                    output_path = os.path.join(
                        temp_folder,
                        "myanmar_full_recap.mp3"
                    )

                    subprocess.run(
                        [
                            "ffmpeg",
                            "-y",
                            "-f", "concat",
                            "-safe", "0",
                            "-i", list_path,
                            "-c", "copy",
                            output_path
                        ],
                        check=True,
                        capture_output=True,
                        text=True
                    )

                    with open(output_path, "rb") as file:
                        st.session_state.audio_data = file.read()

                st.success("အသံအပြည့်အစုံ ထုတ်ပြီးပါပြီ။")

            except Exception as e:
                st.error("အသံထုတ်ရာတွင် အမှားရှိနေပါသည်။")
                st.code(str(e))


    # =================================
    # PLAY AND DOWNLOAD AUDIO
    # =================================

    if st.session_state.audio_data:

        st.success("အသံဖိုင် အသင့်ဖြစ်ပါပြီ။")

        st.audio(
            st.session_state.audio_data,
            format="audio/mp3"
        )

        st.download_button(
            "⬇️ MP3 အသံဖိုင် Download လုပ်မည်",
            st.session_state.audio_data,
            file_name="myanmar_full_recap.mp3",
            mime="audio/mpeg"
        )


# =====================================
# FOOTER
# =====================================

st.divider()
st.caption("AI MOVIE RECAP AUTO | Version 5.0")
