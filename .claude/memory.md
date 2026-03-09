# Store Selection Project Memory

**Last Updated**: March 9, 2026
**Project Owner**: Rodrigo Cordeiro (RGTM)

## Project Overview

Building a **Qualitative Assessment Tool** to enhance Caper Store Selection by analyzing Google Places reviews. This complements the existing V4 quantitative model (Placer data) with customer sentiment and operational insights.

## Current Status: POC Complete ✅

### What We Built

**File**: `google_places_reviews_poc.py` (local only, not in git)
- Uses Google Places Legacy API (more expensive but available)
- Searches stores by name + address
- Fetches up to 5 recent reviews per store
- Analyzes sentiment for themes:
  - Store Condition (clean, organized vs. dirty, messy)
  - Staff Quality (friendly, helpful vs. rude, unhelpful)
  - Traffic Levels (busy, crowded)
- Outputs JSON with ratings, reviews, and theme analysis

### Working POC Results

Tested on 2 Sprouts stores in Phoenix:
- ✅ API authentication working (legacy API key)
- ✅ Store search successful
- ✅ Review fetching successful (5 reviews per store)
- ✅ Sentiment analysis extracting themes
- ✅ JSON output generated (`store_assessments.json`)

## Technical Details

### API Configuration

**API Key**: From Instacart secretrefs/20319/linked (Legacy API)
- Currently hardcoded in script (file excluded from git via .gitignore)
- Legacy API key: `AIzaSyCiDBIaW4HZIq9KuJICdu5gcIit6H2QRHI`

**Endpoints**:
- Text Search: `https://maps.googleapis.com/maps/api/place/textsearch/json`
- Place Details: `https://maps.googleapis.com/maps/api/place/details/json`

**Cost Structure** (from Daniel Zhang Slack convo):
- Free: 1,000 requests/month
- After free tier: **$5 per request**
- Per store: 2 calls (search + details) = **$10/store** after free tier
- Per retailer (300-400 stores): **$3,000-$4,000** after free tier

### Repository

**GitHub**: https://github.com/rodrigocordeiro87/store_selection2
- ✅ README.md committed and pushed
- ✅ .gitignore configured (excludes API key file)
- ✅ POC script working locally but not tracked in git (security)

## Context & Background

### The Problem

Current V4 model (Maunang Kshatriya) uses quantitative signals only:
- Foot traffic, dwell time, visit frequency (Placer)
- Demographics, income, weekend mix (Placer)
- **Missing**: Store cleanliness, staff quality, operational excellence

### Qualitative Signals Needed (from Master Doc)

From `jake-master-store-selection.md`:
- Store leadership & team commitment
- Operational excellence culture
- Receptive shopper base (tech-savvy)
- Self-checkout comfort
- Store layout & cart visibility
- Bagging behavior

### Success Metrics

**North Star**: 5% GMV penetration, 3.5 U/C/D baseline

## Key Stakeholders

**Primary**: Rodrigo Cordeiro (RGTM - Launch Success & Retailer Enablement)

**XFN Partners**:
- Ops: Jake Eddy, Maunang Kshatriya, Matt Langton
- Data Science: Jerry Jiang, Radhika Anand
- MSP: Jake Shipman, Sarah Benoit, Adam Spisak
- Engineering: Daniel Zhang (Google Maps API), Peter Shannon (GCP)

## Next Steps

### Immediate Priorities

1. **Test with real store lists** - Run on actual V4 model output (50-100 stores)
2. **Build batch processing** - Scale from 2 stores to 300-400 per retailer
3. **Cost optimization** - Implement caching, prioritization, sampling
4. **Budget approval** - Work with finance for $3-4K per retailer assessment

### Short-term (Q1 '26)

- [ ] Integrate with ROEST intake workflow
- [ ] Build automated reporting for BD/MSP teams
- [ ] Combine with V4 quantitative scores
- [ ] A/B test qualitative impact on store performance

### Long-term (Q2 '26+)

- [ ] V5 model integration with qualitative signals
- [ ] Claude API for advanced sentiment analysis
- [ ] International expansion (non-US data sources)
- [ ] Real-time monitoring of store sentiment

## Known Limitations

1. **Cost**: $3-4K per retailer after free tier (300-400 stores)
2. **API constraints**: Only 5 reviews per store (Legacy API)
3. **Simple keyword matching**: Not ML-based sentiment analysis yet
4. **Manual process**: No automation with ROEST workflow yet
5. **US-only**: Google Places (like Placer) limited to US retailers

## Related Resources

- Master Doc: `jake-master-store-selection.md`
- POC Script: `google_places_reviews_poc.py` (local only)
- API Key: https://isc.fernet.io/secretrefs/20319/linked
- ROEST: Analytics Support sub-category
- Slack: #caper-ops, Daniel Zhang for Google API support

## Decision Log

**March 9, 2026**:
- ✅ Chose Legacy API over New Places API (legacy already approved/available)
- ✅ Hardcoded API key for POC (with .gitignore protection)
- ✅ Simple keyword matching for POC (vs. Claude API for cost reasons)
- ✅ Excluded script from git tracking (security best practice)

---

**Remember**: This is a POC to prove value before requesting budget approval for scaled usage ($3-4K per retailer assessment).
