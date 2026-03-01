{\rtf1\ansi\ansicpg949\cocoartf2868
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset0 HelveticaNeue;}
{\colortbl;\red255\green255\blue255;\red24\green24\blue24;}
{\*\expandedcolortbl;;\cssrgb\c12157\c12157\c12157;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab720
\pard\pardeftab720\sa320\partightenfactor0

\f0\fs32 \cf2 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 import streamlit as st\
import streamlit.components.v1 as components\
\
# \uc0\u54168 \u51060 \u51648  \u49444 \u51221 \
st.set_page_config(page_title="Color Clicker", layout="centered")\
\
# CSS\uc0\u50752  HTML \u44396 \u51312  \u51221 \u51032 \
# \uc0\u51060 \u48120 \u51648 \u45716  \u50696 \u49884 (placeholder)\u51077 \u45768 \u45796 . \u48376 \u51064 \u51032  \u51060 \u48120 \u51648  URL\u51060 \u45208  \u54028 \u51068  \u44221 \u47196 \u47196  \u44368 \u52404 \u54616 \u49464 \u50836 .\
html_code = """\
<style>\
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@700&display=swap');\
    \
    body \{ margin: 0; font-family: 'Inter', sans-serif; overflow: hidden; \}\
    .main-container \{ display: flex; flex-direction: column; height: 100vh; cursor: pointer; \}\
    \
    .row \{ display: flex; width: 100%; align-items: center; justify-content: center; text-align: center; \}\
    \
    /* \uc0\u49465 \u49496  \u44277 \u53685  \u49828 \u53440 \u51068  */\
    .section \{ \
        display: flex; align-items: center; justify-content: center; \
        font-size: 40px; font-weight: 800; transition: opacity 0.3s;\
        user-select: none; position: relative;\
    \}\
    .section:hover \{ opacity: 0.8; \}\
\
    /* \uc0\u44396 \u50669 \u48324  \u48176 \u44221 \u49353  \u48143  \u45458 \u51060  */\
    .take \{ background-color: #f2f1ed; height: 25vh; color: #000; \}\
    .middle-row \{ height: 35vh; display: flex; \}\
    .your \{ background-color: #e8d5e2; flex: 1; \}\
    .own \{ background-color: #d8e4bc; flex: 1; border-left: 1px solid rgba(0,0,0,0.1); \}\
    .color \{ background-color: #d0c9f0; height: 40vh; color: #000; \}\
\
    /* \uc0\u51109 \u49885  \u50836 \u49548 \u46308  (\u44292 \u54840  \u46321 ) */\
    .deco \{ font-weight: normal; margin: 0 15px; color: #333; \}\
\
    /* \uc0\u51060 \u48120 \u51648  \u54364 \u49884 \u50857  \u52968 \u53580 \u51060 \u45320  */\
    #display-area \{\
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;\
        background: rgba(255,255,255,0.95);\
        display: none; flex-direction: column; align-items: center; justify-content: center;\
        z-index: 100;\
    \}\
    #display-area img \{ max-width: 80%; max-height: 70%; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); \}\
    #display-area button \{ margin-top: 20px; padding: 10px 20px; border: none; background: #333; color: white; border-radius: 5px; cursor: pointer; \}\
</style>\
\
<div class="main-container">\
    <div class="section take" onclick="show('https://www.marpple.com/kr/product/detail?bp_id=5046&srsltid=AfmBOoqOChkc7PqpX2KsssERr1bG0VAJEdyGyUl2XMkL_L-YtR7qAo8b', 'TAKE SECTION')">\
        <span class="deco">\{</span> TAKE <span class="deco">\}</span>\
    </div>\
    \
    <div class="middle-row">\
        <div class="section your" onclick="show('https://www.marpple.com/kr/product/detail?bp_id=5046&srsltid=AfmBOoqOChkc7PqpX2KsssERr1bG0VAJEdyGyUl2XMkL_L-YtR7qAo8b', 'YOUR SECTION')">\
            <span class="deco">\uc0\u12296 </span> YOUR <span class="deco">\u12297 </span>\
        </div>\
        <div class="section own" onclick="show('https://picsum.photos/800/600?sig=3', 'OWN SECTION')">\
            <span class="deco">|</span> OWN <span class="deco">|</span>\
        </div>\
    </div>\
    \
    <div class="section color" onclick="show('https://picsum.photos/800/600?sig=4', 'COLOR! SECTION')">\
        <span class="deco">\uc0\u8967 </span> COLOR! <span class="deco">\u8967 </span>\
    </div>\
</div>\
\
<div id="display-area">\
    <h2 id="img-title"></h2>\
    <img id="target-img" src="">\
    <button onclick="hide()">\uc0\u45803 \u44592  (Back)</button>\
</div>\
\
<script>\
    function show(url, title) \{\
        document.getElementById('target-img').src = url;\
        document.getElementById('img-title').innerText = title;\
        document.getElementById('display-area').style.display = 'flex';\
    \}\
    function hide() \{\
        document.getElementById('display-area').style.display = 'none';\
    \}\
</script>\
"""\
\
# HTML \uc0\u52980 \u54252 \u45324 \u53944  \u49892 \u54665  (\u45458 \u51060 \u45716  \u54868 \u47732  \u44873  \u52264 \u44172  800 \u51221 \u46020 \u47196  \u49444 \u51221 )\
components.html(html_code, height=800)}
