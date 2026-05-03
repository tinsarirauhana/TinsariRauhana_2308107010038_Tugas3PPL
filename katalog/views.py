from django.shortcuts import render
from django.http import Http404

PRODUCTS = [
    {
        "id": 1,
        "name": "AuraGlow LED Lamp",
        "category": "Smart Home",
        "price": 350000,
        "description": "Lampu LED pintar dengan kontrol warna penuh via smartphone. Cocok untuk ambient lighting kamar atau workspace kamu.",
        "specs": ["16 juta warna", "WiFi enabled", "Kompatibel Google Home & Alexa", "Daya 9W"],
        "stock": 42,
        "rating": 4.8,
        "emoji": "💡",
        "image": "images/auraglow.jpg",
        "badge": "Best Seller",
    },
    {
        "id": 2,
        "name": "NovaPod Wireless Earbuds",
        "category": "Audio",
        "price": 599000,
        "description": "True wireless earbuds dengan Active Noise Cancellation, suara jernih dan bass yang mantap untuk aktivitas sehari-hari.",
        "specs": ["Active Noise Cancellation (ANC)", "30 jam baterai total", "IPX5 waterproof", "Bluetooth 5.3", "Latency 40ms"],
        "stock": 28,
        "rating": 4.7,
        "emoji": "🎧",
        "image": "images/novapod.jpg",
        "badge": "New",
    },
    {
        "id": 3,
        "name": "PulseWatch Pro",
        "category": "Wearable",
        "price": 899000,
        "description": "Smartwatch dengan monitor detak jantung, SpO2, dan GPS terintegrasi. Desain tipis elegan cocok untuk semua gaya.",
        "specs": ["GPS terintegrasi", "Heart Rate & SpO2 monitor", "Sleep tracking", "7 hari baterai", "Layar AMOLED 1.4 inci"],
        "stock": 15,
        "rating": 4.9,
        "emoji": "⌚",
        "image": "images/pulsewatch.jpg",
        "badge": "Top Rated",
    },
    {
        "id": 4,
        "name": "CloudDesk Laptop Stand",
        "category": "Aksesori",
        "price": 275000,
        "description": "Stand laptop ergonomis dari aluminum aerospace grade. Tinggi adjustable, cocok untuk WFH dan belajar jarak jauh.",
        "specs": ["Material Aluminum alloy", "Adjustable 15-50cm", "Beban maksimum 15kg", "Lipat portable", "Anti-slip base"],
        "stock": 60,
        "rating": 4.6,
        "emoji": "🖥️",
        "image": "images/clouddesk.jpg",
        "badge": "Sale",
    },
    {
        "id": 5,
        "name": "PixelCam Mini",
        "category": "Kamera",
        "price": 1250000,
        "description": "Kamera aksi compact dengan video 4K 60fps dan stabilisasi elektronik canggih. Tahan air hingga 10 meter.",
        "specs": ["Video 4K / 60fps", "Electronic Image Stabilization", "Waterproof hingga 10m", "Built-in WiFi", "Layar touchscreen 2 inci", "FOV 170°"],
        "stock": 9,
        "rating": 4.8,
        "emoji": "📷",
        "image": "images/pixelcam.jpg",
        "badge": "Limited",
    },
]


def homepage(request):
    return render(request, "katalog/homepage.html", {
        "featured_products": PRODUCTS[:3],
        "total_products": len(PRODUCTS),
    })


def daftar_produk(request):
    return render(request, "katalog/daftar_produk.html", {
        "products": PRODUCTS,
        "total": len(PRODUCTS),
    })


def detail_produk(request, id):
    product = next((p for p in PRODUCTS if p["id"] == id), None)
    if not product:
        raise Http404("Produk tidak ditemukan")
    related = [p for p in PRODUCTS if p["id"] != id][:3]
    return render(request, "katalog/detail_produk.html", {
        "product": product,
        "related": related,
    })


def kontak(request):
    return render(request, "katalog/kontak.html")
