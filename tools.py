"""Custom LangChain tools for TravelBuddy."""

from __future__ import annotations

from typing import Dict, List, Tuple

from langchain_core.tools import tool

from flights_db import FLIGHTS_DB
from hotels_db import HOTELS_DB


def format_vnd(amount: int) -> str:
    """Format integers to VND style, e.g. 1450000 -> 1.450.000₫."""
    return f"{amount:,}".replace(",", ".") + "₫"


@tool
def search_flights(origin: str, destination: str) -> str:
    """Search flights by route. If direct route is missing, try reverse route automatically."""
    def normalize_text(text: str) -> str:
        return " ".join(text.strip().casefold().split())

    def find_route(
        start_city: str,
        end_city: str,
    ) -> Tuple[Tuple[str, str], List[Dict[str, object]]]:
        start_norm = normalize_text(start_city)
        end_norm = normalize_text(end_city)

        for route, flights in FLIGHTS_DB.items():
            route_origin, route_destination = route
            if (
                normalize_text(route_origin) == start_norm
                and normalize_text(route_destination) == end_norm
            ):
                return route, flights

        return ("", ""), []

    requested_route, direct_matches = find_route(origin, destination)

    reversed_route = False
    selected_route = requested_route
    results = direct_matches

    if not direct_matches:
        reverse_route_key, reverse_matches = find_route(destination, origin)
        if reverse_matches:
            reversed_route = True
            selected_route = reverse_route_key
            results = reverse_matches

    if not results or not selected_route[0]:
        return (
            "No flights found for the requested route or its reverse route. "
            "TravelBuddy currently supports flight data only. "
            "Do not provide train, limousine, bus, coach, taxi, or ferry options. "
            "Please try another city pair for flight search."
        )

    route_origin, route_destination = selected_route
    header = f"Flights for route {route_origin} -> {route_destination}:"
    if reversed_route:
        header = (
            "No direct flights found for your exact route. "
            "Showing reverse-route alternatives instead "
            f"({route_origin} -> {route_destination}):"
        )

    lines = [header]
    for idx, flight in enumerate(results, start=1):
        lines.append(
            f"{idx}. {flight['airline']} | "
            f"{flight['departure']} - {flight['arrival']} | "
            f"{str(flight['class']).title()} | "
            f"{format_vnd(int(flight['price']))}"
        )

    return "\n".join(lines)


@tool("google_hotels")
def google_hotels(location: str, max_price_per_night: int) -> str:
    """Find hotels in a location under a max nightly budget, sorted by rating desc."""
    def normalize_text(text: str) -> str:
        return " ".join(text.strip().casefold().split())

    matched_location = ""
    for city_name in HOTELS_DB:
        if normalize_text(city_name) == normalize_text(location):
            matched_location = city_name
            break

    if not matched_location:
        return (
            f"No hotels found in {location} within "
            f"{format_vnd(max_price_per_night)} per night."
        )

    filtered_hotels = [
        hotel
        for hotel in HOTELS_DB[matched_location]
        if int(hotel["price_per_night"]) <= max_price_per_night
    ]

    # Prioritize higher-rated hotels first.
    filtered_hotels.sort(key=lambda item: float(item["rating"]), reverse=True)

    if not filtered_hotels:
        return (
            f"No hotels found in {matched_location} within "
            f"{format_vnd(max_price_per_night)} per night."
        )

    lines = [
        (
            f"Hotels in {matched_location} under "
            f"{format_vnd(max_price_per_night)} per night "
            "(sorted by rating):"
        )
    ]

    for idx, hotel in enumerate(filtered_hotels, start=1):
        lines.append(
            f"{idx}. {hotel['name']} | "
            f"{hotel['stars']} stars | "
            f"Area: {hotel['area']} | "
            f"Rating: {hotel['rating']} | "
            f"Price: {format_vnd(int(hotel['price_per_night']))}/night"
        )

    return "\n".join(lines)


@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """Parse expense text, compute totals, and return remaining travel budget summary."""
    try:
        expense_items = [item.strip() for item in expenses.split(",") if item.strip()]
        parsed_expenses: Dict[str, int] = {}

        for item in expense_items:
            if ":" not in item:
                raise ValueError("Missing ':' separator in expense item.")

            key, value = item.split(":", maxsplit=1)
            category = key.strip().lower()
            amount = int(value.strip())

            if not category:
                raise ValueError("Expense category cannot be empty.")

            parsed_expenses[category] = amount

        total_expenses = sum(parsed_expenses.values())
        remaining_balance = total_budget - total_expenses

    except Exception:
        return (
            "Could not parse expenses. Please use this format: "
            "'flight: 2000000, hotel: 1500000, food: 500000'."
        )

    lines = [
        "Budget Summary:",
        f"- Total Budget: {format_vnd(total_budget)}",
        "- Expense Breakdown:",
    ]

    for category, amount in parsed_expenses.items():
        lines.append(f"  - {category.title()}: {format_vnd(amount)}")

    lines.extend(
        [
            f"- Total Expenses: {format_vnd(total_expenses)}",
            f"- Remaining Balance: {format_vnd(remaining_balance)}",
        ]
    )

    return "\n".join(lines)
