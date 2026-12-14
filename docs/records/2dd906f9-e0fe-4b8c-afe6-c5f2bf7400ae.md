---
title: Herring Survey Data - 2016 - BC Central Coast
hide:
  - navigation
  - toc
---

# Herring Survey Data - 2016 - BC Central Coast

<div style="display:flex;flex-wrap:wrap;gap:1rem;margin:1.5rem 0 2rem;">
  <a href="https://catalogue.hakai.org/dataset/ca-cioos_d342e016-1e9a-448a-bc1a-af53fe8d5dfd" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
    <span style="font-weight:600;color:var(--md-typeset-color);">View Record in Hakai Catalogue</span>
  </a>
  
  <a href="https://hakaiinstitute.github.io/hakai-metadata-entry-form#/en/hakai/qbqh6DF00XZq8MOpQ3kKkI9GUv43/-MXhzYmdPTzl2elpwWFM" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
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
            "name" : "Herring Survey Data - 2016 - BC Central Coast"
        },
        "geometry": {'type': 'Polygon', 'coordinates': [[[-128.54187017306685, 51.58844754923095], [-127.72888189181685, 51.58844754923095], [-127.72888189181685, 52.26927804083806], [-128.54187017306685, 52.26927804083806], [-128.54187017306685, 51.58844754923095]]]}
    }
    L.geoJSON(geojsonFeature).addTo(map);
   })
</script>