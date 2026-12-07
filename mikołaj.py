import random
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import streamlit as st

# Ustawienia strony Streamlit
st.set_page_config(
    page_title="Świąteczny Generator",
    page_icon="🎄",
    layout="centered",
)

st.title("Interaktywny Generator Świąteczny 🎄")
st.caption("Dostosuj parametry sceny w panelu bocznym po lewej stronie.")

# Panel boczny Streamlit do konfiguracji parametrów
st.sidebar.header("Ustawienia sceny")

kolor_skory = st.sidebar.color_picker("Kolor skóry Mikołaja", "#F5CBA7")
kolor_czapki = st.sidebar.color_picker("Kolor stroju i czapki", "#D71920")

liczba_prezentow = st.sidebar.slider(
    "Liczba prezentów na ziemi",
    min_value=0,
    max_value=8,
    value=3,
)

liczba_sniegu = st.sidebar.slider(
    "Ilość płatków śniegu",
    min_value=0,
    max_value=500,
    value=180,
)

pokaz_renifery = st.sidebar.checkbox("Pokaż renifery", value=True)
pokaz_napisy = st.sidebar.checkbox("Pokaż napisy świąteczne", value=True)
ziarno_losowe = st.sidebar.number_input(
    "Ziarno losowości (seed)",
    min_value=0,
    max_value=9999,
    value=10,
    step=1,
)

# Ustawienia losowości
random.seed(int(ziarno_losowe))

fig, ax = plt.subplots(figsize=(12, 9))
fig.patch.set_facecolor("#10243A")
ax.set_facecolor("#10243A")

ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")


# Funkcje pomocnicze rysujące kształty
def elipsa(x, y, szer, wys, kolor, obrys="none", kat=0):
    figura = patches.Ellipse(
        (x, y),
        szer,
        wys,
        angle=kat,
        facecolor=kolor,
        edgecolor=obrys,
        linewidth=2,
    )
    ax.add_patch(figura)


def kolo(x, y, promien, kolor):
    figura = patches.Circle(
        (x, y),
        promien,
        facecolor=kolor,
        edgecolor="none",
    )
    ax.add_patch(figura)


def wielokat(punkty, kolor, obrys="none"):
    figura = patches.Polygon(
        punkty,
        closed=True,
        facecolor=kolor,
        edgecolor=obrys,
        linewidth=2,
    )
    ax.add_patch(figura)


def choinka(x, y, skala):
    ax.add_patch(
        patches.Rectangle(
            (x - 0.12 * skala, y),
            0.24 * skala,
            0.5 * skala,
            color="#80502B",
        )
    )

    for i in range(3):
        poziom = y + (i + 1) * 0.55 * skala
        szer = (1.1 - i * 0.25) * skala

        wielokat(
            [
                (x, poziom + 1.1 * skala),
                (x - szer, poziom),
                (x + szer, poziom),
            ],
            "#087A45",
        )

    for _ in range(5):
        bx = x + random.uniform(-0.55, 0.55) * skala
        by = y + random.uniform(0.5, 2.1) * skala
        kolo(bx, by, 0.06 * skala, random.choice(["gold", "red", "cyan"]))


def renifer(x, y, skala):
    elipsa(x, y, 1.0 * skala, 0.45 * skala, "#8B4513")
    kolo(x + 0.48 * skala, y + 0.35 * skala, 0.23 * skala, "#A0522D")

    # Czerwony nos
    kolo(x + 0.68 * skala, y + 0.3 * skala, 0.07 * skala, "red")

    # Oko
    kolo(x + 0.52 * skala, y + 0.42 * skala, 0.035 * skala, "white")

    # Rogi
    for strona in [-1, 1]:
        ax.plot(
            [
                x + (0.4 + strona * 0.1) * skala,
                x + (0.35 + strona * 0.3) * skala,
            ],
            [y + 0.5 * skala, y + 0.85 * skala],
            color="#D9B382",
            linewidth=3,
        )

    # Nogi
    for dx in [-0.3, 0.3]:
        ax.plot(
            [x + dx * skala, x + dx * skala],
            [y - 0.1 * skala, y - 0.65 * skala],
            color="#8B4513",
            linewidth=3,
        )


def snieg(liczba):
    for _ in range(liczba):
        x = random.uniform(0, 12)
        y = random.uniform(0, 10)
        rozmiar = random.uniform(0.025, 0.07)
        kolo(x, y, rozmiar, "white")


def prezent(x, y, kolor):
    ax.add_patch(
        patches.Rectangle(
            (x, y),
            0.7,
            0.65,
            facecolor=kolor,
            edgecolor="white",
            linewidth=1.5,
        )
    )

    # Wstążki
    ax.plot([x + 0.35, x + 0.35], [y, y + 0.65], color="gold", linewidth=4)
    ax.plot([x, x + 0.7], [y + 0.3, y + 0.3], color="gold", linewidth=4)

    # Kokarda
    elipsa(x + 0.23, y + 0.72, 0.25, 0.13, "gold")
    elipsa(x + 0.47, y + 0.72, 0.25, 0.13, "gold")


# ==============================
# ŚWIĄTECZNE TŁO
# ==============================

# Księżyc
kolo(10.2, 8.5, 0.55, "#FFE8A3")
kolo(10.45, 8.7, 0.5, "#10243A")

# Gwiazdy
for _ in range(35):
    x = random.uniform(0, 12)
    y = random.uniform(6, 10)
    kolo(x, y, 0.025, "gold")

# Góry
wielokat(
    [
        (0, 2),
        (2, 5),
        (4, 2),
        (6, 4.5),
        (9, 2),
        (11, 4.5),
        (12, 3),
        (12, 0),
        (0, 0),
    ],
    "#DDEEFF",
)

# Śnieżna ziemia
wielokat(
    [
        (0, 1.5),
        (3, 1.9),
        (6, 1.4),
        (9, 1.8),
        (12, 1.3),
        (12, 0),
        (0, 0),
    ],
    "white",
)

# Choinki w tle
choinka(1, 1.3, 0.8)
choinka(10.8, 1.3, 0.9)
choinka(0.2, 2.2, 0.55)
choinka(11.5, 2.1, 0.55)

# Renifery
if pokaz_renifery:
    renifer(1.8, 5.5, 0.7)
    renifer(8.9, 5.6, 0.65)


# ==============================
# WOREK Z PREZENTAMI
# ==============================

elipsa(8.8, 3.5, 2.0, 2.4, "#A52A2A")
elipsa(8.8, 4.65, 1.0, 0.4, "#D4AF37")

for x, y, kolor in [
    (8.0, 4.8, "#00A86B"),
    (8.6, 5.0, "#FFD700"),
    (9.3, 4.8, "#4169E1"),
]:
    prezent(x, y, kolor)

ax.text(
    8.8,
    3.4,
    "PREZENTY",
    color="gold",
    fontsize=12,
    ha="center",
    fontweight="bold",
)


# ==============================
# MIKOŁAJ
# ==============================

# Nogi
elipsa(5.3, 1.9, 1.0, 0.5, "#222222")
elipsa(6.7, 1.9, 1.0, 0.5, "#222222")

# Brzuch
elipsa(6, 3.5, 3.0, 3.0, kolor_czapki)

# Białe wykończenie płaszcza na dole
elipsa(6, 2.15, 2.8, 0.4, "white")

# Pasek i klamra
ax.add_patch(
    patches.Rectangle((4.65, 3.1), 2.7, 0.35, facecolor="#222222")
)
ax.add_patch(
    patches.Rectangle(
        (5.75, 3.03),
        0.5,
        0.48,
        facecolor="gold",
        edgecolor="#8B6914",
        linewidth=2,
    )
)

# Ręce, mankiety i dłonie
elipsa(4.6, 3.7, 0.8, 1.8, kolor_czapki, kat=30)
elipsa(7.4, 3.7, 0.8, 1.8, kolor_czapki, kat=-30)

elipsa(4.25, 3.0, 0.7, 0.35, "white", kat=30)
elipsa(7.75, 3.0, 0.7, 0.35, "white", kat=-30)

kolo(4.05, 2.85, 0.25, kolor_skory)
kolo(7.95, 2.85, 0.25, kolor_skory)

# Głowa i uszy
kolo(6, 6.5, 1.15, kolor_skory)
kolo(4.9, 6.4, 0.25, kolor_skory)
kolo(7.1, 6.4, 0.25, kolor_skory)

# Broda
wielokat(
    [
        (4.9, 6.25),
        (7.1, 6.25),
        (6.8, 4.9),
        (6.0, 4.35),
        (5.2, 4.9),
    ],
    "white",
)

for i in range(6):
    elipsa(
        5.15 + i * 0.34,
        5.35 - abs(2.5 - i) * 0.12,
        0.55,
        0.7,
        "white",
    )

# Wąsy
elipsa(5.6, 6.15, 0.6, 0.28, "white", kat=15)
elipsa(6.4, 6.15, 0.6, 0.28, "white", kat=-15)

# Twarz
kolo(5.6, 6.7, 0.1, "black")
kolo(6.4, 6.7, 0.1, "black")
kolo(6, 6.35, 0.19, "#E88B73")

ax.plot(
    [5.75, 6, 6.25],
    [5.95, 5.85, 5.95],
    color="#8B4513",
    linewidth=2,
)

# Czapka i pompon
wielokat(
    [
        (4.9, 7.2),
        (7.1, 7.2),
        (6.0, 8.8),
    ],
    kolor_czapki,
)
kolo(6.0, 8.8, 0.25, "white")
elipsa(6, 7.25, 2.25, 0.4, "white")


# ==============================
# DYNAMICZNE PREZENTY NA ZIEMI
# ==============================
pul_kolorow = [
    "#228B22",
    "#4169E1",
    "#FFD700",
    "#FF4500",
    "#8A2BE2",
    "#FF1493",
    "#00FFFF",
    "#FF8C00",
]

# Równomierne rozmieszczenie na dole sceny (od x=1.5 do x=10.8)
if liczba_prezentow == 1:
    pozycje_x = [5.65]
elif liczba_prezentow > 1:
    start_x = 1.5
    koniec_x = 10.8
    krok = (koniec_x - start_x) / (liczba_prezentow - 1)
    pozycje_x = [start_x + j * krok for j in range(liczba_prezentow)]
else:
    pozycje_x = []

for j, x_poz in enumerate(pozycje_x):
    kolor = pul_kolorow[j % len(pul_kolorow)]
    prezent(x_poz, 0.35, kolor)


# ==============================
# PŁATKI ŚNIEGU
# ==============================
snieg(liczba_sniegu)


# ==============================
# NAPISY ŚWIĄTECZNE
# ==============================
if pokaz_napisy:
    ax.text(
        6,
        9.4,
        "WESOŁYCH ŚWIĄT!",
        color="gold",
        fontsize=25,
        fontweight="bold",
        ha="center",
        family="serif",
    )
    ax.text(
        6,
        9.0,
        "Ho Ho Ho!",
        color="white",
        fontsize=17,
        ha="center",
        style="italic",
    )

# Wyświetlenie rysunku w Streamlit i zwolnienie pamięci
st.pyplot(fig)
plt.close(fig)
