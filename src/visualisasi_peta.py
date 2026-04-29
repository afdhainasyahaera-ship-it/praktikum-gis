import folium

map = folium.Map(location=[-6.4, 106.8], zoom_start=12)

folium.Marker(
    location=[-6.4, 106.8],
    popup="Lokasi Praktikum GIS"
).add_to(map)

map.save("peta.html")
