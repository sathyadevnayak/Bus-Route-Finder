import csv

# Output CSV file
filename = "routes.csv"

# Bus route data (you can keep adding more)
bus_routes = [
    ("1", "State Bank – Car Street – Mannagudda – Ladyhill – Chilimbi – Urva Stores – Kavoor – MCF colony – Kunjathbail"),
    ("1A", "State Bank – Lalbagh – Urva Stores – Kulur – Thannir Bavi"),
    ("1B", "State Bank – Car Street – Mannagudda – Ladyhill – Chilimbi – Urva Stores – Kodikal"),
    ("2", "State Bank – Lalbagh – Ashoknagar – Baikampady – Suratkal – Mukka"),
    ("2A", "State Bank – Lalbagh – Ashoknagar – Baikampady – Suratkal – Mukka – Sasihitlu"),
    ("2C", "State Bank – Lalbagh – Ashoknagar – Baikampady – Baikampady Industrial Estate – Jokatte"),
    ("2D", "State Bank – Lalbagh – Ashoknagar – Baikampady – Baikampady Industrial Estate – Jokatte – Parkodi"),
    ("2E", "Kankanady – Jyothi – Lalbagh – Ashoknagar – Baikampady – Baikampady Industrial Estate – Jokatte – Kalavar – Bajpe"),
    ("2F", "Kankanady – Jyothi – Lalbagh – Ashoknagar – Baikampady – Baikampady Industrial Estate – Jokatte – Kalavar – Bajpe"),
    ("3", "State Bank – Falnir – Bendoorwell – Mallikatte – Kadri – Bikkarnakatta – Kulshekar – Kudupu – Vamanjoor – Moodushedde"),
    ("3A", "State Bank – Jyothi – Bendoorwell – Mallikatte – Kadri – Bikkarnakatta – Kulshekar – Kudupu – Vamanjoor – Moodushedde"),
    ("3B", "Mangaladevi – Kankanady – Mallikatte – Kadri – Bikkarnakatta – Kulshekar – Kudupu – Vamanjoor – Moodushedde"),
    ("3D", "State Bank – Jyothi – Bunts Hostel – Kadri – Vamanjoor – Ulaibettu"),
    ("4", "State Bank – Falnir – Kankanady – Bendoorwell – Mallikatte – Kadri – Bikkarnakatta – Kulshekar – Kulshekar Chowki"),
    ("4A", "State Bank – Falnir – Kankanady – Bendoorwell – Mallikatte – Kadri – Nanthur – Kulshekar – Kaikamba – Neermarga – Merlapadavu"),
    ("4C", "State Bank – Falnir – Kankanady – Bendoorwell – Mallikatte – Kadri – Nanthur – Kulshekar – Kaikamba – Neermarga"),
    ("5", "State Bank – Jyothi – Bendoorwell – Kankanady – Nandigudda – Marnamikatta – Morgan Gate"),
    ("6A", "State Bank – Jyothi – Bendoorwell – Mallikatte – Kadri – Bikkarnakatta – Kulshekar – Shaktinagar"),
    ("6B", "State Bank – Falnir – Kankanady – Bendoorwell – Mallikatte – Kadri – Bikkarnakatta – Kulshekar – Shaktinagar"),
    ("6C", "State Bank – Jyothi – Bunts Hostel – Mallikatte – Kadri – Bikkarnakatta – Kulshekar – Shaktinagar"),
    ("7", "State Bank – Car Street – Alake – Mannagudda – Ladyhill – Chilimbi – Urva Stores"),
    ("9A", "State Bank – Pandeshwar – Jeppu – Morgan Gate – Jeppupatna – Ekkur – Mugeru – Bajal – Bajal Pakkaladka – J.M. Road"),
    ("9B", "State Bank – Jyothi – Pumpwell – Ekkur – Mugeru – Bajal – Bajal Pakkaladka – J.M. Road"),
    ("10A", "State Bank – Balmatta – Jyothi – Kankanady – Pumpwell – Nagori – Padil – Kannurbettu – Adyar – Adyar Launch Jetty"),
    ("10B", "State Bank – Jyothi – Balmatta – Kankanady – Pumpwell – Nagori – Padil – Kannurbettu – Adyar – Adyar Launch Jetty"),
]

# Write to CSV
with open(filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["bus_number", "route"])  # header
    writer.writerows(bus_routes)

print(f"✅ '{filename}' created successfully with {len(bus_routes)} routes.")
