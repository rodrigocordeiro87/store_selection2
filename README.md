# Caper Store Selection - Qualitative Assessment Tool

**Project Owner**: Rodrigo Cordeiro (RGTM - Retailer Go-To-Market)
**Last Updated**: March 9, 2026

## Overview

This repository contains tools to enhance Caper's Store Selection process by adding **qualitative assessment** capabilities using Google Places API. The goal is to complement the existing quantitative V4 Data Science model with real-time customer sentiment and operational insights from Google reviews.

## Background

### The Problem

As outlined in the [Master Store Selection Doc](jake-master-store-selection.md), Caper's V4 model uses quantitative signals (foot traffic, dwell time, demographics) from Placer data to rank stores. However, it **lacks qualitative operational signals** such as:
- Store leadership & team commitment
- Store cleanliness and operational excellence
- Customer service quality
- Self-checkout comfort/adoption

These qualitative factors are critical for Caper success but currently require manual store visits or retailer-provided insights.

### The Opportunity

Google Places API provides:
- ✅ Real-time customer reviews and ratings
- ✅ Sentiment analysis on store conditions, staff, and operations
- ✅ Automated assessment at scale (300-400 stores per retailer)
- ✅ Complements quantitative V4 model with qualitative data

### Key Milestones & Context

From Q1 '26 OKRs:
- **Current State**: Manual store selection process, ~60 min per retailer, single dependency (Maunang Kshatriya)
- **Automation Goal**: Remove bottlenecks, enable faster turnaround
- **Success Metrics**: 5% GMV penetration, 3.5 U/C/D baseline

## Repository Contents

### Core Files

- **`google_places_reviews_poc.py`**: Proof of concept script for fetching and analyzing Google reviews
- **`jake-master-store-selection.md`**: Comprehensive Store Selection "State of the Union" documentation
- **`GOOGLE_PLACES_SETUP.md`**: API setup guide (if exists)
- **`store_assessments.json`**: Example output from POC run

### Documentation

- **V4 Model Features** (from master doc):
  - Avg dwell time (Placer)
  - Weekly foot traffic (Placer)
  - Visit frequency (Placer)
  - Ticket size/basket size (Placer)
  - High HHI % (>$125K household income)
  - Weekend visit %

## Getting Started

### Prerequisites

- Python 3.x
- Google Places API key (Legacy API)
- Access to Instacart secretrefs: https://isc.fernet.io/secretrefs/20319/linked

### Installation

```bash
# Clone the repository
git clone https://github.com/rodrigocordeiro87/store_selection2.git
cd store_selection2

# Install dependencies
pip install requests
```

### Usage

**Option 1: Hardcoded API Key (Testing)**
```bash
# API key is already set in the script
python3 google_places_reviews_poc.py
```

**Option 2: Environment Variable (Production)**
```bash
# Set API key as environment variable
export GOOGLE_API_KEY="your-key-here"
python3 google_places_reviews_poc.py
```

### Example Output

```json
{
  "store_info": {
    "name": "Sprouts Farmers Market",
    "address": "4735 E Ray Rd #100, Phoenix, AZ 85044, USA",
    "overall_rating": 4.4,
    "total_reviews": 677
  },
  "qualitative_assessment": {
    "avg_recent_rating": 4.2,
    "review_count": 5,
    "themes": [
      "Staff: Positive",
      "Store Condition: Positive"
    ]
  }
}
```

## API Cost Considerations

**Important**: Google Places API pricing (from Slack conversation with Daniel Zhang):

- **Free Tier**: 1,000 requests/month
- **After Free Tier**: $5 per request (up to 100K requests)
- **Per Store**: 2 API calls (search + details) = $10 after free tier
- **Per Retailer**: 300-400 stores = 600-800 calls = **$3,000-$4,000** (after free tier)

### Cost Optimization Strategies

1. **Prioritize top stores**: Run only on V4 model top 50-100 ranked stores
2. **Caching**: Store results and reuse for 30-90 days
3. **Batch processing**: Group retailer requests to maximize free tier
4. **Sampling**: Run on representative sample (e.g., 10% of stores)

## Features

### Current POC Capabilities

- ✅ Store search by name and address
- ✅ Fetch up to 5 recent reviews per store
- ✅ Extract overall rating and review count
- ✅ Sentiment analysis for common themes:
  - Store Condition (clean, organized, well-stocked vs. dirty, messy)
  - Staff Quality (friendly, helpful vs. rude, unhelpful)
  - Traffic Levels (busy, crowded, popular)
- ✅ JSON output for downstream processing

### Planned Enhancements

- [ ] Batch processing for 300-400 store lists
- [ ] Integration with V4 model outputs (CSV/Excel input)
- [ ] Claude API integration for advanced sentiment analysis
- [ ] Cost tracking and optimization
- [ ] ROEST workflow integration
- [ ] Automated retailer report generation
- [ ] Comparison with V4 quantitative scores

## Technical Details

### API Endpoints Used

**Legacy Places API** (available via Instacart secretrefs):
- Text Search: `https://maps.googleapis.com/maps/api/place/textsearch/json`
- Place Details: `https://maps.googleapis.com/maps/api/place/details/json`

**Fields Requested**:
- `name`, `formatted_address`, `rating`, `user_ratings_total`
- `reviews` (up to 5 most recent)
- `editorial_summary` (if available)

### Keyword Extraction Logic

The POC uses simple keyword matching to identify themes:

```python
# Store Condition
Positive: 'clean', 'organized', 'well-stocked'
Negative: 'dirty', 'messy', 'empty shelves'

# Staff Quality
Positive: 'friendly', 'helpful', 'great service'
Negative: 'rude', 'unhelpful', 'poor service'

# Traffic
High: 'busy', 'crowded', 'popular'
```

## Integration with V4 Model

### Quantitative (V4 Model) + Qualitative (Google Reviews) = Better Selection

| Signal Type | Source | V4 Model | This Tool |
|-------------|--------|----------|-----------|
| Foot traffic | Placer | ✅ | ❌ |
| Dwell time | Placer | ✅ | ❌ |
| Demographics | Placer | ✅ | ❌ |
| Customer sentiment | Google | ❌ | ✅ |
| Store cleanliness | Google | ❌ | ✅ |
| Staff quality | Google | ❌ | ✅ |
| Operational excellence | Google | ❌ | ✅ |

### Recommended Workflow

1. **Run V4 Model**: Get quantitative rankings (via Maunang)
2. **Filter Top Stores**: Select top 50-100 stores from V4 output
3. **Run Qualitative Assessment**: Use this tool on filtered list
4. **Combine Scores**: Merge quantitative + qualitative signals
5. **Generate Recommendations**: Present to BD/MSP/CSM teams
6. **Retailer Collaboration**: Refine with retailer input

## Known Limitations

### From Master Doc

- **Operational signals missing**: Cart placement, staff engagement, BA/FSR quality
- **Manual process**: Still requires human interpretation
- **Single-threaded**: Dependency on one person (MK) for model execution
- **International limitation**: Placer + Google Places both US-focused

### POC-Specific

- Limited to 5 reviews per store (API constraint)
- Simple keyword matching (not ML-based sentiment analysis)
- No cost tracking built-in
- Manual store list input (not automated from V4 outputs)

## Stakeholders

**Primary Owner**: Rodrigo Cordeiro (RGTM)

**Key XFN Partners**:
- **Ops**: Jake Eddy, Maunang Kshatriya, Matt Langton, Jodi Montoya, Latrice Coleman
- **Data Science**: Jerry Jiang, Radhika Anand
- **MSP**: Jake Shipman, Sarah Benoit, Adam Spisak, Jeff Roland, Curtis Janes, Jordan Bain
- **Engineering**: Zach Josephson (international data), Peter Shannon (GCP/API), Daniel Zhang (Google Maps API setup)

## Next Steps

### Immediate (Week of March 9, 2026)

1. ✅ POC validation with 2 Sprouts stores
2. [ ] Test with full retailer store list (50-100 stores)
3. [ ] Build batch processing capability
4. [ ] Cost tracking and budget approval

### Short-term (Q1 '26)

- [ ] Integrate with ROEST intake workflow
- [ ] Build automated reporting for BD/MSP teams
- [ ] A/B test: Compare stores selected with/without qualitative data

### Long-term (Q2 '26+)

- [ ] V5 Model integration with qualitative signals
- [ ] International data sources (non-US retailers)
- [ ] Real-time monitoring of store sentiment over time

## Resources

- [Master Store Selection Doc](jake-master-store-selection.md)
- [Instacart Google API Key (Legacy)](https://isc.fernet.io/secretrefs/20319/linked)
- [ROEST Intake System](https://instacart.atlassian.net/) (Analytics Support)
- Slack: #caper-ops, #data-science

## License

Internal Instacart Use Only

---

**Questions?** Contact Rodrigo Cordeiro or Jake Eddy (RGTM/Ops)
