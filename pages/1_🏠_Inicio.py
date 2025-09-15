import streamlit as st

st.title("🐶 adopt me")

st.markdown("**Adopt Me!** de Roblox es un juego social multijugador en el que los jugadores adoptan, crían y cuidan mascotas virtuales, similar a un Tamagotchi. Los jugadores pueden decorar sus casas, personalizar sus avatares y socializar con otros usuarios, ganando una moneda del juego llamada Bucks al completar tareas para obtener artículos y mascotas más raras. ")


st.image("https://tr.rbxcdn.com/180DAY-7df554fb8cd5f76fd099acd8dfd02626/768/432/Image/Webp/noFilter", caption="Ejemplo de imagen en Inicio")



tab1, tab2, tab3 = st.tabs(["Tier List", "Shadow", "vaca"])

with tab1:
   st.header("Tier List")
   st.image("https://i.pinimg.com/736x/12/c9/e9/12c9e91010bbe9f570592911e016159a.jpg")
   
with tab2:
   st.header("Shadow")
   st.image("https://i.pinimg.com/1200x/95/86/e2/9586e2e2046315893e65d408f9c2d0d4.jpg")

with tab3:
   st.header("vaca")
   st.image("https://i.pinimg.com/736x/60/26/9d/60269d8062005503ebf3120c3471b020.jpg")