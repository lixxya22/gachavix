import streamlit as st
page_bg_img = """
<style>
</style>
"""
st.markdown(page_bg_img, unsafe_allow_html=True)
st.set_page_config(page_title="vix", page_icon=":star:", layout="wide")
# HEADER
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("me_gif.gif")
    st.title('"Hi, welcome to gacha vixᐟs library! 𑄝੭"')

with st.expander("✦ **about me** "):
    with st.container(border=True):
        st.write("I'm a content creator, an artist, and a person who is keen to learn about coding! I love enjoying all types of media such as books or films. In summary, I'm just a person who loves exploring and learn more about every aspect of life, as well as share it with others. :dizzy: ")

with st.expander("✦ **shout out**"):
    with st.container(border=True):
        st.write("Wouldn't have achieved this far without my supporters, my friends and my family. Thank you to 3ySap for helping me learn more about social media lol. I love every one of my subscribers!")

with st.expander("✦ **contact**"):
    with st.container(border=True):
        st.write("Any issues, serious or private matter needed to discuss with me? contact my email on vixsartcomission@gmail.com !")
#books
st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.image("socialsbook.png", use_container_width=True)
    st.link_button('「 ✦ socials ✦ 」', 'https://lixxya22.github.io/gachavixsocials/', use_container_width=True)

with col2:
    st.image("arrow.png", use_container_width=True)
with col3:
    st.image("workbook.png", use_container_width=True)
    st.link_button('「 ✦ business ✦ 」', 'https://lixxya22.github.io/gachavixworks/index2.html', use_container_width=True)
        