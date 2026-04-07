"""Mock flight database for TravelBuddy."""

from __future__ import annotations

from typing import Dict, List, Tuple

FLIGHTS_DB: Dict[Tuple[str, str], List[Dict[str, object]]] = {
    ("Hà Nội", "Đà Nẵng"): [
        {
            "airline": "Vietnam Airlines",
            "departure": "06:00",
            "arrival": "07:20",
            "price": 1_450_000,
            "class": "economy",
        },
        {
            "airline": "Vietnam Airlines",
            "departure": "14:00",
            "arrival": "15:20",
            "price": 2_800_000,
            "class": "business",
        },
        {
            "airline": "VietJet Air",
            "departure": "08:30",
            "arrival": "09:50",
            "price": 890_000,
            "class": "economy",
        },
        {
            "airline": "Bamboo Airways",
            "departure": "11:00",
            "arrival": "12:20",
            "price": 1_200_000,
            "class": "economy",
        },
        {
            "airline": "Vietravel Airlines",
            "departure": "16:45",
            "arrival": "18:05",
            "price": 950_000,
            "class": "economy",
        },
    ],
    ("Đà Nẵng", "Hà Nội"): [
        {
            "airline": "Vietnam Airlines",
            "departure": "08:00",
            "arrival": "09:20",
            "price": 1_500_000,
            "class": "economy",
        },
        {
            "airline": "VietJet Air",
            "departure": "11:30",
            "arrival": "12:50",
            "price": 850_000,
            "class": "economy",
        },
        {
            "airline": "Bamboo Airways",
            "departure": "20:00",
            "arrival": "21:20",
            "price": 1_100_000,
            "class": "economy",
        },
    ],
    ("Hà Nội", "Phú Quốc"): [
        {
            "airline": "Vietnam Airlines",
            "departure": "07:00",
            "arrival": "09:15",
            "price": 2_100_000,
            "class": "economy",
        },
        {
            "airline": "VietJet Air",
            "departure": "10:00",
            "arrival": "12:15",
            "price": 1_350_000,
            "class": "economy",
        },
        {
            "airline": "VietJet Air",
            "departure": "16:00",
            "arrival": "18:15",
            "price": 1_100_000,
            "class": "economy",
        },
        {
            "airline": "Vietnam Airlines",
            "departure": "13:00",
            "arrival": "15:15",
            "price": 4_500_000,
            "class": "business",
        },
    ],
    ("Phú Quốc", "Hà Nội"): [
        {
            "airline": "VietJet Air",
            "departure": "13:00",
            "arrival": "15:15",
            "price": 1_200_000,
            "class": "economy",
        },
        {
            "airline": "Vietnam Airlines",
            "departure": "19:00",
            "arrival": "21:15",
            "price": 2_200_000,
            "class": "economy",
        },
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {
            "airline": "Vietnam Airlines",
            "departure": "06:00",
            "arrival": "08:10",
            "price": 1_600_000,
            "class": "economy",
        },
        {
            "airline": "VietJet Air",
            "departure": "07:30",
            "arrival": "09:40",
            "price": 950_000,
            "class": "economy",
        },
        {
            "airline": "Bamboo Airways",
            "departure": "12:00",
            "arrival": "14:10",
            "price": 1_300_000,
            "class": "economy",
        },
        {
            "airline": "Vietnam Airlines",
            "departure": "18:00",
            "arrival": "20:10",
            "price": 3_200_000,
            "class": "business",
        },
        {
            "airline": "VietJet Air",
            "departure": "22:00",
            "arrival": "00:10",
            "price": 750_000,
            "class": "economy",
        },
    ],
    ("Hồ Chí Minh", "Hà Nội"): [
        {
            "airline": "Vietnam Airlines",
            "departure": "07:00",
            "arrival": "09:10",
            "price": 1_650_000,
            "class": "economy",
        },
        {
            "airline": "VietJet Air",
            "departure": "21:30",
            "arrival": "23:40",
            "price": 800_000,
            "class": "economy",
        },
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {
            "airline": "Vietnam Airlines",
            "departure": "09:00",
            "arrival": "10:20",
            "price": 1_300_000,
            "class": "economy",
        },
        {
            "airline": "VietJet Air",
            "departure": "13:00",
            "arrival": "14:20",
            "price": 780_000,
            "class": "economy",
        },
        {
            "airline": "Bamboo Airways",
            "departure": "16:00",
            "arrival": "17:20",
            "price": 1_050_000,
            "class": "economy",
        },
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {
            "airline": "Vietnam Airlines",
            "departure": "08:00",
            "arrival": "09:00",
            "price": 1_100_000,
            "class": "economy",
        },
        {
            "airline": "VietJet Air",
            "departure": "15:00",
            "arrival": "16:00",
            "price": 650_000,
            "class": "economy",
        },
        {
            "airline": "Bamboo Airways",
            "departure": "11:30",
            "arrival": "12:30",
            "price": 850_000,
            "class": "economy",
        },
    ],
}
