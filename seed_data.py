import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from mall.models import City, Mall, Floor, Store

Store.objects.all().delete()
Floor.objects.all().delete()
Mall.objects.all().delete()
City.objects.all().delete()

print("Cleared old data...")

CATEGORY_IMAGES = {
    'cinema': 'https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&q=80',
    'salon': 'https://images.unsplash.com/photo-1521590832167-7bcbfaa6381f?w=400&q=80',
    'restaurant': 'https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=400&q=80',
    'gaming': 'https://images.unsplash.com/photo-1542751371-adc38448a05e?w=400&q=80',
    'grocery': 'https://images.unsplash.com/photo-1588964895597-cfccd6e2dbf9?w=400&q=80',
    'fashion': 'https://images.unsplash.com/photo-1558769132-cb1aea458c5e?w=400&q=80',
    'other': 'https://images.unsplash.com/photo-1491553895911-0055eca6402d?w=400&q=80',
}

data = {
    "Chennai": {
        "Phoenix MarketCity": {
            "address": "142, Velachery Main Road, Velachery, Chennai - 600042",
            "image_url": "https://images.unsplash.com/photo-1586880244406-556ebe35f282?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("Big Bazaar", "grocery", False, "09:00", "22:00"),
                    ("Green Trends Salon", "salon", True, "09:00", "21:00"),
                    ("Mango", "fashion", False, "10:00", "22:00"),
                    ("Subway", "restaurant", True, "09:00", "23:00"),
                ],
                "First Floor": [
                    ("PVR Cinemas", "cinema", True, "10:00", "23:00"),
                    ("H&M", "fashion", False, "10:00", "22:00"),
                    ("Naturals Salon", "salon", True, "09:00", "21:00"),
                    ("KFC", "restaurant", True, "10:00", "23:00"),
                ],
                "Food Court": [
                    ("McDonald's", "restaurant", True, "08:00", "23:00"),
                    ("Pizza Hut", "restaurant", True, "10:00", "23:00"),
                    ("Domino's", "restaurant", True, "10:00", "23:00"),
                    ("Burger King", "restaurant", True, "09:00", "23:00"),
                ],
                "Second Floor": [
                    ("Fun City Gaming", "gaming", True, "10:00", "22:00"),
                    ("Reliance Digital", "other", False, "10:00", "22:00"),
                    ("Zara", "fashion", False, "10:00", "22:00"),
                ],
            }
        },
        "Express Avenue": {
            "address": "Express Avenue, Whites Road, Royapettah, Chennai - 600014",
            "image_url": "https://images.unsplash.com/photo-1519566335946-e6f65f0f4fdf?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("Lifestyle", "fashion", False, "10:00", "22:00"),
                    ("VLCC Salon", "salon", True, "09:00", "21:00"),
                    ("Reliance Fresh", "grocery", False, "08:00", "22:00"),
                ],
                "First Floor": [
                    ("INOX Cinemas", "cinema", True, "10:00", "23:00"),
                    ("Lakme Salon", "salon", True, "09:00", "21:00"),
                    ("Adidas", "fashion", False, "10:00", "22:00"),
                ],
                "Food Court": [
                    ("Anjappar", "restaurant", True, "11:00", "23:00"),
                    ("Starbucks", "restaurant", True, "08:00", "23:00"),
                    ("Baskin Robbins", "restaurant", False, "10:00", "22:00"),
                ],
            }
        },
    },
    "Mumbai": {
        "Palladium Mall": {
            "address": "High Street Phoenix, 462, Senapati Bapat Marg, Lower Parel, Mumbai - 400013",
            "image_url": "https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("Louis Vuitton", "fashion", False, "10:00", "21:00"),
                    ("Gucci", "fashion", False, "10:00", "21:00"),
                    ("Harrods Salon", "salon", True, "09:00", "21:00"),
                ],
                "First Floor": [
                    ("PVR Director's Cut", "cinema", True, "10:00", "23:00"),
                    ("Hard Rock Cafe", "restaurant", True, "12:00", "23:00"),
                    ("Bblunt Salon", "salon", True, "09:00", "21:00"),
                ],
                "Food Court": [
                    ("Social", "restaurant", True, "11:00", "23:00"),
                    ("The Bombay Canteen", "restaurant", True, "12:00", "23:00"),
                    ("Starbucks", "restaurant", True, "07:00", "23:00"),
                ],
                "Second Floor": [
                    ("Smaaash Gaming", "gaming", True, "11:00", "23:00"),
                    ("Apple Store", "other", False, "10:00", "21:00"),
                ],
            }
        },
        "Infinity Mall Andheri": {
            "address": "New Link Road, Andheri West, Mumbai - 400053",
            "image_url": "https://images.unsplash.com/photo-1567016432779-094069958ea5?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("D-Mart", "grocery", False, "09:00", "22:00"),
                    ("Enrich Salon", "salon", True, "09:00", "21:00"),
                    ("Nike", "fashion", False, "10:00", "22:00"),
                ],
                "First Floor": [
                    ("Cinemax", "cinema", True, "10:00", "23:00"),
                    ("McDonald's", "restaurant", True, "08:00", "23:00"),
                    ("Zara", "fashion", False, "10:00", "22:00"),
                ],
                "Food Court": [
                    ("Pizza Hut", "restaurant", True, "10:00", "23:00"),
                    ("KFC", "restaurant", True, "10:00", "23:00"),
                    ("Subway", "restaurant", True, "09:00", "23:00"),
                ],
            }
        },
    },
    "Bangalore": {
        "Forum Mall Koramangala": {
            "address": "Koramangala, Hosur Road, Bangalore - 560095",
            "image_url": "https://images.unsplash.com/photo-1555529669-e69e7aa0ba9a?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("Big Bazaar", "grocery", False, "09:00", "22:00"),
                    ("Toni & Guy Salon", "salon", True, "09:00", "21:00"),
                    ("H&M", "fashion", False, "10:00", "22:00"),
                ],
                "First Floor": [
                    ("PVR Cinemas", "cinema", True, "10:00", "23:00"),
                    ("Chili's Restaurant", "restaurant", True, "11:00", "23:00"),
                    ("Marks & Spencer", "fashion", False, "10:00", "22:00"),
                ],
                "Food Court": [
                    ("Domino's", "restaurant", True, "10:00", "23:00"),
                    ("Burger King", "restaurant", True, "09:00", "23:00"),
                    ("Mainland China", "restaurant", True, "11:00", "23:00"),
                ],
                "Second Floor": [
                    ("E-Zone Gaming", "gaming", True, "10:00", "22:00"),
                    ("Crossword Books", "other", False, "10:00", "21:00"),
                ],
            }
        },
        "Mantri Square": {
            "address": "Sampige Road, Malleshwaram, Bangalore - 560003",
            "image_url": "https://images.unsplash.com/photo-1568254183919-78a4f43a2877?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("More Supermarket", "grocery", False, "09:00", "22:00"),
                    ("Lakme Salon", "salon", True, "09:00", "21:00"),
                    ("Levis", "fashion", False, "10:00", "22:00"),
                ],
                "First Floor": [
                    ("INOX Cinemas", "cinema", True, "10:00", "23:00"),
                    ("TGI Fridays", "restaurant", True, "11:00", "23:00"),
                    ("Calvin Klein", "fashion", False, "10:00", "22:00"),
                ],
                "Food Court": [
                    ("McDonald's", "restaurant", True, "08:00", "23:00"),
                    ("KFC", "restaurant", True, "10:00", "23:00"),
                    ("Juice Junction", "restaurant", False, "09:00", "22:00"),
                ],
            }
        },
    },
    "Delhi": {
        "Select Citywalk": {
            "address": "A-3, District Centre, Saket, New Delhi - 110017",
            "image_url": "https://images.unsplash.com/photo-1605276374104-dee2a0ed3cd6?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("Zara", "fashion", False, "10:00", "22:00"),
                    ("Jean Claude Biguine Salon", "salon", True, "09:00", "21:00"),
                    ("Nature's Basket", "grocery", False, "09:00", "22:00"),
                ],
                "First Floor": [
                    ("PVR Cinemas", "cinema", True, "10:00", "23:00"),
                    ("The Big Chill", "restaurant", True, "11:00", "23:00"),
                    ("Tommy Hilfiger", "fashion", False, "10:00", "22:00"),
                ],
                "Food Court": [
                    ("Starbucks", "restaurant", True, "07:00", "23:00"),
                    ("Nando's", "restaurant", True, "11:00", "23:00"),
                    ("Pizza Express", "restaurant", True, "11:00", "23:00"),
                ],
                "Second Floor": [
                    ("Fun Zone Gaming", "gaming", True, "10:00", "22:00"),
                    ("Hamleys", "other", False, "10:00", "22:00"),
                ],
            }
        },
        "DLF Mall of India": {
            "address": "Sector 18, Noida, Uttar Pradesh - 201301",
            "image_url": "https://images.unsplash.com/photo-1441984904996-e0b6ba687e04?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("Hypercity", "grocery", False, "09:00", "22:00"),
                    ("Jawed Habib Salon", "salon", True, "09:00", "21:00"),
                    ("Adidas", "fashion", False, "10:00", "22:00"),
                ],
                "First Floor": [
                    ("INOX Cinemas", "cinema", True, "10:00", "23:00"),
                    ("Barbeque Nation", "restaurant", True, "12:00", "23:00"),
                    ("Forever 21", "fashion", False, "10:00", "22:00"),
                ],
                "Food Court": [
                    ("McDonald's", "restaurant", True, "08:00", "23:00"),
                    ("Subway", "restaurant", True, "09:00", "23:00"),
                    ("Wow Momo", "restaurant", True, "10:00", "23:00"),
                ],
                "Second Floor": [
                    ("Timezone Gaming", "gaming", True, "10:00", "22:00"),
                    ("Samsung Experience", "other", False, "10:00", "21:00"),
                ],
            }
        },
    },
    "Hyderabad": {
        "Inorbit Mall": {
            "address": "Plot No.14, Inorbit Mall Road, Madhapur, Hyderabad - 500081",
            "image_url": "https://images.unsplash.com/photo-1587563871167-1ee9c731aefb?w=600&q=80",
            "floors": {
                "Ground Floor": [
                    ("Big Bazaar", "grocery", False, "09:00", "22:00"),
                    ("Green Trends Salon", "salon", True, "09:00", "21:00"),
                    ("Mango", "fashion", False, "10:00", "22:00"),
                ],
                "First Floor": [
                    ("PVR Cinemas", "cinema", True, "10:00", "23:00"),
                    ("Paradise Restaurant", "restaurant", True, "11:00", "23:00"),
                    ("Puma", "fashion", False, "10:00", "22:00"),
                ],
                "Food Court": [
                    ("Domino's", "restaurant", True, "10:00", "23:00"),
                    ("KFC", "restaurant", True, "10:00", "23:00"),
                    ("Burger King", "restaurant", True, "09:00", "23:00"),
                ],
                "Second Floor": [
                    ("GameZone", "gaming", True, "10:00", "22:00"),
                    ("Croma Electronics", "other", False, "10:00", "22:00"),
                ],
            }
        },
    },
}

for city_name, malls in data.items():
    city = City.objects.create(name=city_name)
    print(f"✅ City: {city_name}")
    for mall_name, mall_data in malls.items():
        mall = Mall.objects.create(
            city=city,
            name=mall_name,
            address=mall_data["address"],
            image_url=mall_data["image_url"],
            description=f"One of the best malls in {city_name}"
        )
        print(f"  🏢 Mall: {mall_name}")
        for floor_name, stores in mall_data["floors"].items():
            floor_number = list(mall_data["floors"].keys()).index(floor_name)
            floor = Floor.objects.create(
                mall=mall,
                number=floor_number,
                name=floor_name
            )
            for store_name, category, is_bookable, open_t, close_t in stores:
                Store.objects.create(
                    floor=floor,
                    name=store_name,
                    category=category,
                    is_bookable=is_bookable,
                    open_time=open_t,
                    close_time=close_t,
                    image_url=CATEGORY_IMAGES.get(category, ''),
                    description=f"{store_name} at {mall_name}"
                )
            print(f"    🏪 Floor '{floor_name}' → {len(stores)} stores")

print("\n🎉 Done! All data with images seeded.")