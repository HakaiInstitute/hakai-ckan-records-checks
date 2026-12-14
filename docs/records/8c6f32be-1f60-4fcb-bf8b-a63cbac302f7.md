---
title: Observed stream flow from seven small coastal watersheds in British Columbia, Canada, Sept 2013 - Sept 2019
hide:
  - navigation
  - toc
---

# Observed stream flow from seven small coastal watersheds in British Columbia, Canada, Sept 2013 - Sept 2019

<div style="display:flex;flex-wrap:wrap;gap:1rem;margin:1.5rem 0 2rem;">
  <a href="https://catalogue.hakai.org/dataset/ca-cioos_5033d8e4-7b58-45b5-86e6-e98e14d1d6b9" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
    <span style="font-weight:600;color:var(--md-typeset-color);">View Record in Hakai Catalogue</span>
  </a>
  
  <a href="https://hakaiinstitute.github.io/hakai-metadata-entry-form#/en/hakai/qbqh6DF00XZq8MOpQ3kKkI9GUv43/-MVhmY1RwNHlma250bWg" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
    <span style="font-weight:600;color:var(--md-typeset-color);">Resolve Issues in Metadata Entry Form</span>
  </a>
  
</div>

| Issue                                                                                                                                                                             |
|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| GitHub release date mismatch: latest release 2022-09-02 is not in the same year as the data reference date (publication 2019-12-25) https://github.com/HakaiInstitute/RatingCurve |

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
            "name" : "Observed stream flow from seven small coastal watersheds in British Columbia, Canada, Sept 2013 - Sept 2019"
        },
        "geometry": {'type': 'Polygon', 'coordinates': [[[-128.13265424, 51.60936247], [-127.95907025, 51.60936247], [-127.95907025, 51.69558793], [-128.13265424, 51.69558793], [-128.13265424, 51.60936247]]]}
    }
    L.geoJSON(geojsonFeature).addTo(map);
   })
</script>