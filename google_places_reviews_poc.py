#!/usr/bin/env python3
"""
Google Places API - Store Reviews Fetcher
Proof of Concept for Store Selection Qualitative Assessment

This script demonstrates how to:
1. Search for a store location
2. Fetch Google reviews for that location
3. Analyze review sentiment for store selection

Usage:
    python google_places_reviews_poc.py
"""

import requests
import json
from typing import List, Dict, Optional

# TODO: Replace with actual API key from Instacart secretrefs
# Get from: https://isc.fernet.io/secretrefs/6426/linked
GOOGLE_API_KEY = "YOUR_API_KEY_HERE"

# New Places API endpoints
PLACES_SEARCH_URL = "https://places.googleapis.com/v1/places:searchText"
PLACE_DETAILS_URL = "https://places.googleapis.com/v1/places/{place_id}"


def search_store(store_name: str, store_address: str) -> Optional[str]:
    """
    Search for a store and return its place_id

    Args:
        store_name: Name of the store (e.g., "Sprouts Farmers Market")
        store_address: Address (e.g., "123 Main St, Phoenix, AZ")

    Returns:
        place_id if found, None otherwise
    """
    headers = {
        'Content-Type': 'application/json',
        'X-Goog-Api-Key': GOOGLE_API_KEY,
        'X-Goog-FieldMask': 'places.id,places.displayName,places.formattedAddress'
    }

    payload = {
        "textQuery": f"{store_name} {store_address}"
    }

    try:
        response = requests.post(PLACES_SEARCH_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

        if 'places' in data and len(data['places']) > 0:
            place = data['places'][0]
            place_id = place['id']
            print(f"✓ Found: {place.get('displayName', {}).get('text')} - {place.get('formattedAddress')}")
            return place_id
        else:
            print(f"✗ No results found for {store_name}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Error searching for store: {e}")
        return None


def get_store_reviews(place_id: str, max_reviews: int = 5) -> Dict:
    """
    Fetch reviews for a specific place

    Args:
        place_id: Google Place ID
        max_reviews: Maximum number of reviews to fetch (default 5, max 5 per request)

    Returns:
        Dictionary with reviews and metadata
    """
    headers = {
        'Content-Type': 'application/json',
        'X-Goog-Api-Key': GOOGLE_API_KEY,
        # Request AI-powered summaries + reviews + accessibility
        'X-Goog-FieldMask': 'displayName,formattedAddress,rating,userRatingCount,reviews,editorialSummary,generativeSummary,accessibilityOptions,parkingOptions,goodForChildren,goodForGroups,restroom'
    }

    url = PLACE_DETAILS_URL.format(place_id=place_id)

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()

        return {
            'name': data.get('displayName', {}).get('text', 'Unknown'),
            'address': data.get('formattedAddress', 'Unknown'),
            'rating': data.get('rating', 0),
            'total_reviews': data.get('userRatingCount', 0),
            'reviews': data.get('reviews', [])
        }

    except requests.exceptions.RequestException as e:
        print(f"Error fetching reviews: {e}")
        return {}


def analyze_reviews(reviews: List[Dict]) -> Dict:
    """
    Simple analysis of reviews for qualitative assessment

    Args:
        reviews: List of review dictionaries

    Returns:
        Analysis summary
    """
    if not reviews:
        return {'error': 'No reviews available'}

    # Count ratings
    ratings = [r.get('rating', 0) for r in reviews]
    avg_rating = sum(ratings) / len(ratings) if ratings else 0

    # Extract keywords from review text
    common_themes = []
    for review in reviews:
        text = review.get('text', {}).get('text', '').lower()

        # Look for relevant keywords
        if any(word in text for word in ['clean', 'organized', 'well-stocked']):
            common_themes.append('Store Condition: Positive')
        if any(word in text for word in ['dirty', 'messy', 'empty shelves']):
            common_themes.append('Store Condition: Negative')
        if any(word in text for word in ['friendly', 'helpful', 'great service']):
            common_themes.append('Staff: Positive')
        if any(word in text for word in ['rude', 'unhelpful', 'poor service']):
            common_themes.append('Staff: Negative')
        if any(word in text for word in ['busy', 'crowded', 'popular']):
            common_themes.append('Traffic: High')

    return {
        'avg_recent_rating': round(avg_rating, 2),
        'review_count': len(reviews),
        'themes': list(set(common_themes)),
        'sample_reviews': [
            {
                'rating': r.get('rating'),
                'text': r.get('text', {}).get('text', '')[:200] + '...'  # First 200 chars
            }
            for r in reviews[:3]  # Top 3 reviews
        ]
    }


def assess_store(store_name: str, store_address: str) -> Dict:
    """
    Complete store assessment workflow

    Args:
        store_name: Store name
        store_address: Store address

    Returns:
        Complete assessment report
    """
    print(f"\n{'='*80}")
    print(f"Assessing: {store_name}")
    print(f"Address: {store_address}")
    print(f"{'='*80}\n")

    # Step 1: Find the store
    place_id = search_store(store_name, store_address)
    if not place_id:
        return {'error': 'Store not found'}

    # Step 2: Get reviews
    print(f"\nFetching reviews for place_id: {place_id}...")
    store_data = get_store_reviews(place_id)

    if not store_data:
        return {'error': 'Could not fetch reviews'}

    # Step 3: Analyze
    print(f"\n📊 Store Rating: {store_data['rating']}/5 ({store_data['total_reviews']} total reviews)")
    analysis = analyze_reviews(store_data['reviews'])

    # Step 4: Generate report
    report = {
        'store_info': {
            'name': store_data['name'],
            'address': store_data['address'],
            'overall_rating': store_data['rating'],
            'total_reviews': store_data['total_reviews']
        },
        'qualitative_assessment': analysis,
        'raw_reviews': store_data['reviews']
    }

    print(f"\n📝 Analysis:")
    print(f"  - Average Recent Rating: {analysis.get('avg_recent_rating')}/5")
    print(f"  - Themes Identified: {', '.join(analysis.get('themes', ['None']))}")

    return report


def main():
    """
    Example usage with sample stores
    """
    # Example: Sprouts stores in Phoenix
    test_stores = [
        {
            'name': 'Sprouts Farmers Market',
            'address': '4721 E Ray Rd, Phoenix, AZ 85044'
        },
        {
            'name': 'Sprouts Farmers Market',
            'address': '3201 E Baseline Rd, Phoenix, AZ 85042'
        }
    ]

    results = []

    for store in test_stores:
        result = assess_store(store['name'], store['address'])
        results.append(result)

    # Save results
    output_file = 'store_assessments.json'
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)

    print(f"\n\n✅ Assessment complete! Results saved to {output_file}")
    print(f"\nNext steps:")
    print(f"  1. Review the qualitative themes")
    print(f"  2. Compare against quantitative model (V4)")
    print(f"  3. Add to store selection recommendations")


if __name__ == "__main__":
    # Check if API key is set
    if GOOGLE_API_KEY == "YOUR_API_KEY_HERE":
        print("⚠️  ERROR: Please set your Google API key")
        print("Get it from: https://isc.fernet.io/secretrefs/6426/linked")
        print("\nUpdate line 15 in this script:")
        print('GOOGLE_API_KEY = "your-actual-api-key"')
    else:
        main()
