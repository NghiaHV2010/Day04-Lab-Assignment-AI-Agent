"""Mock hotel database for TravelBuddy."""

from __future__ import annotations

from typing import Dict, List

HOTELS_DB: Dict[str, List[Dict[str, object]]] = {
    "Đà Nẵng": [
        {
            "name": "Mường Thanh Luxury",
            "stars": 5,
            "price_per_night": 1_800_000,
            "area": "Mỹ Khê",
            "rating": 4.5,
        },
        {
            "name": "InterContinental Danang",
            "stars": 5,
            "price_per_night": 8_500_000,
            "area": "Bán đảo Sơn Trà",
            "rating": 4.9,
        },
        {
            "name": "Sala Danang Beach",
            "stars": 4,
            "price_per_night": 1_200_000,
            "area": "Mỹ Khê",
            "rating": 4.3,
        },
        {
            "name": "Fivitel Danang",
            "stars": 3,
            "price_per_night": 650_000,
            "area": "Sơn Trà",
            "rating": 4.1,
        },
        {
            "name": "Christina's Homestay",
            "stars": 2,
            "price_per_night": 350_000,
            "area": "An Thượng",
            "rating": 4.7,
        },
        {
            "name": "Memory Hostel",
            "stars": 2,
            "price_per_night": 250_000,
            "area": "Hải Châu",
            "rating": 4.6,
        },
    ],
    "Phú Quốc": [
        {
            "name": "JW Marriott Phu Quoc",
            "stars": 5,
            "price_per_night": 7_200_000,
            "area": "Bãi Khem",
            "rating": 4.8,
        },
        {
            "name": "Vinpearl Resort",
            "stars": 5,
            "price_per_night": 3_500_000,
            "area": "Bãi Dài",
            "rating": 4.4,
        },
        {
            "name": "Sol by Meliá",
            "stars": 4,
            "price_per_night": 1_500_000,
            "area": "Bãi Trường",
            "rating": 4.2,
        },
        {
            "name": "Lahana Resort",
            "stars": 3,
            "price_per_night": 800_000,
            "area": "Dương Đông",
            "rating": 4.0,
        },
        {
            "name": "9Station Hostel",
            "stars": 2,
            "price_per_night": 200_000,
            "area": "Dương Đông",
            "rating": 4.5,
        },
    ],
    "Hồ Chí Minh": [
        {
            "name": "The Reverie Saigon",
            "stars": 5,
            "price_per_night": 6_500_000,
            "area": "Quận 1",
            "rating": 4.9,
        },
        {
            "name": "Rex Hotel",
            "stars": 5,
            "price_per_night": 2_800_000,
            "area": "Quận 1",
            "rating": 4.3,
        },
        {
            "name": "Liberty Central",
            "stars": 4,
            "price_per_night": 1_400_000,
            "area": "Quận 1",
            "rating": 4.1,
        },
        {
            "name": "Cochin Zen Hotel",
            "stars": 3,
            "price_per_night": 550_000,
            "area": "Quận 3",
            "rating": 4.4,
        },
        {
            "name": "Wink Hotel Saigon",
            "stars": 3,
            "price_per_night": 900_000,
            "area": "Quận 1",
            "rating": 4.5,
        },
        {
            "name": "The Common Room",
            "stars": 2,
            "price_per_night": 180_000,
            "area": "Quận 1",
            "rating": 4.6,
        },
    ],
    "Hà Nội": [
        {
            "name": "Sofitel Legend Metropole",
            "stars": 5,
            "price_per_night": 5_500_000,
            "area": "Hoàn Kiếm",
            "rating": 4.8,
        },
        {
            "name": "Lotte Hotel Hanoi",
            "stars": 5,
            "price_per_night": 3_200_000,
            "area": "Ba Đình",
            "rating": 4.7,
        },
        {
            "name": "Tirant Hotel",
            "stars": 4,
            "price_per_night": 1_300_000,
            "area": "Phố Cổ",
            "rating": 4.4,
        },
        {
            "name": "La Siesta Classic",
            "stars": 3,
            "price_per_night": 850_000,
            "area": "Hoàn Kiếm",
            "rating": 4.6,
        },
        {
            "name": "Hanoi City Backpackers",
            "stars": 2,
            "price_per_night": 150_000,
            "area": "Phố Cổ",
            "rating": 4.2,
        },
    ],
}
