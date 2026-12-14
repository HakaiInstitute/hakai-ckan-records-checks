---
title: Seton and Anderson Lake Multibeam Survey - 2024 - British Columbia
hide:
  - navigation
  - toc
---

# Seton and Anderson Lake Multibeam Survey - 2024 - British Columbia

<div style="display:flex;flex-wrap:wrap;gap:1rem;margin:1.5rem 0 2rem;">
  <a href="https://catalogue.hakai.org/dataset/ca-cioos_d7ffd737-5725-4a56-9134-a9ad91c2734d" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
    <span style="font-weight:600;color:var(--md-typeset-color);">View Record in Hakai Catalogue</span>
  </a>
  
  <a href="https://hakaiinstitute.github.io/hakai-metadata-entry-form#/en/hakai/RvRPlFMSsIaBwoGdQIq5BVYfBBa2/-OCe-GBA4i93dk_I9uOR" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
    <span style="font-weight:600;color:var(--md-typeset-color);">Resolve Issues in Metadata Entry Form</span>
  </a>
  
</div>

| Issue                                                                             |
|:----------------------------------------------------------------------------------|
| Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record |
| Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite |

<script>
   document.addEventListener("DOMContentLoaded", function() {
    var map = L.map('map').setView([51.505, -125.09], 5);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(map);
    var geojsonFeature = {
        "type": "Feature",
        "properties": {
            "name" : "Seton and Anderson Lake Multibeam Survey - 2024 - British Columbia"
        },
        "geometry": {'type': 'Polygon', 'coordinates': [[[-122.4, 50.62], [-122.0, 50.62], [-122.0, 50.75], [-122.4, 50.75], [-122.4, 50.62]]]}
    }
    L.geoJSON(geojsonFeature).addTo(map);
   })
</script>