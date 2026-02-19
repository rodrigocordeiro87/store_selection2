# Google Places API - Store Reviews Setup

## 🎯 Goal
Automate qualitative assessments for store selection by fetching and analyzing Google reviews.

---

## 📋 Prerequisites

### 1. Get Google API Key
**Option A: Use Existing Instacart Key**
- Go to: https://isc.fernet.io/secretrefs/6426/linked
- Copy the `USERS__GEOCODER_GOOGLE_API_KEY` value

**Option B: Request Access**
- If you don't have access, reach out to:
  - **Daniel Zhang** (daniel.zhang@instacart.com) - Tech lead on Google Maps
  - **Sean Zheng** (sean.zheng@instacart.com) - Google Maps integration expert
  - Or post in **#infra-cloud-foundations** Slack channel

### 2. Install Requirements
```bash
pip install requests
```

---

## 🚀 Quick Start

### Step 1: Set Your API Key
Edit `google_places_reviews_poc.py` line 15:
```python
GOOGLE_API_KEY = "your-actual-api-key-here"
```

### Step 2: Run the POC
```bash
python google_places_reviews_poc.py
```

### Step 3: Review Output
Check `store_assessments.json` for the results

---

## 📊 What It Does

### Workflow:
1. **Search** → Finds store using name + address
2. **Fetch** → Gets place details including reviews
3. **Analyze** → Extracts themes from reviews
4. **Report** → Generates JSON with qualitative assessment

### Sample Output:
```json
{
  "store_info": {
    "name": "Sprouts Farmers Market",
    "address": "4721 E Ray Rd, Phoenix, AZ 85044",
    "overall_rating": 4.2,
    "total_reviews": 487
  },
  "qualitative_assessment": {
    "avg_recent_rating": 4.4,
    "themes": [
      "Store Condition: Positive",
      "Staff: Positive",
      "Traffic: High"
    ],
    "sample_reviews": [...]
  }
}
```

---

## 🔗 Integration with Store Selection

### Current Process (Manual):
1. Jake calls stores or searches Google Maps manually
2. Reviews are assessed subjectively
3. Time-consuming, ~30 min per store

### Automated Process (This POC):
1. Run script with store list
2. Get structured qualitative data in seconds
3. Merge with quantitative model (V4) outputs

---

## 💰 Cost Considerations

### Google Places API Pricing:
- **Text Search**: $32 per 1,000 requests
- **Place Details**: Varies by fields requested
  - Basic: $17 per 1,000
  - Contact: $3 per 1,000
  - Atmosphere (includes reviews): $5 per 1,000

### Example Cost:
- 100 stores × 2 API calls = 200 requests
- Estimated cost: ~$10

**Much cheaper than:**
- Outscraper: ~$50-100 for same volume
- Manual work: Hours of Jake's time

---

## 🎓 API Methods Explained

From your screenshot, here's what each method does:

| Method | Use Case | When to Use |
|--------|----------|-------------|
| **searchText** | Find place by text query | Initial store lookup |
| **searchNearby** | Find places near coordinates | Find stores in a radius |
| **get** (Place Details) | Get full place info + reviews | After you have place_id |
| **photos > getMedia** | Get store photos | Visual assessment (future) |
| **autocomplete** | Suggest places as user types | Not needed for batch |

**Your workflow**: `searchText` → `get` (with reviews field)

---

## 📝 Customization

### Change stores to assess:
Edit the `test_stores` list in `main()`:
```python
test_stores = [
    {
        'name': 'Sprouts Farmers Market',
        'address': '123 Your St, Phoenix, AZ'
    }
]
```

### Adjust review analysis:
Modify `analyze_reviews()` function to look for your specific keywords:
- Store cleanliness
- Cart availability
- Checkout experience
- Customer service

---

## 🔄 Next Steps

### Phase 1: POC (This Week)
- [x] Create POC script
- [ ] Test with 5-10 Sprouts stores
- [ ] Validate review quality
- [ ] Present to Jake

### Phase 2: Integration (Next Week)
- [ ] Connect to store selection model outputs
- [ ] Automate batch processing
- [ ] Add to ROEST workflow

### Phase 3: Claude Code Skill (Future)
- [ ] Build `/store-qual-assessment` skill
- [ ] Integrate with Snowflake data
- [ ] Auto-generate reports

---

## 🆘 Troubleshooting

### "No results found"
- Check store name spelling
- Try without extra words (e.g., "Sprouts" instead of "Sprouts Farmers Market")
- Verify address is correct

### "API Key Error"
- Verify you copied the full key
- Check you're on VPN
- Confirm key has Places API enabled

### "Empty reviews"
- Some stores don't have reviews
- Try increasing `max_reviews` parameter
- Check if place is newly opened

---

## 📞 Support

**Technical Questions:**
- Slack: #prj-claude-code or #eng-ai-tools

**Google Maps API:**
- Daniel Zhang: #prj-google-map-box
- Sean Zheng: Catalog team

**Store Selection Project:**
- Jake Eddy (your direct collaborator)
- Matt Langton / Rodrigo Cordeiro (leadership)

---

## 📚 Resources

- [Google Places API Docs](https://developers.google.com/maps/documentation/places/web-service/overview)
- [New Places API (2024)](https://developers.google.com/maps/documentation/places/web-service/place-details)
- [Instacart Google Maps ERD](https://instacart.atlassian.net/wiki/spaces/Customers/pages/5504041232)
- [Jake's Store Selection Master Doc](./jake-master-store-selection.md)

---

**Created:** 2026-02-18
**Author:** Rodrigo Cordeiro
**Project:** Store Selection Qualitative Assessment Automation
