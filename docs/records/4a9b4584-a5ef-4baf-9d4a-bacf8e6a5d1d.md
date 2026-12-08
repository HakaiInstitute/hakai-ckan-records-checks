---
title: Oceanographic Mooring Time Series, Rivers Inlet, BC, Canada (Research)
hide:
  - navigation
  - toc
---

# Oceanographic Mooring Time Series, Rivers Inlet, BC, Canada (Research)

<div style="display:flex;flex-wrap:wrap;gap:1rem;margin:1.5rem 0 2rem;">
  <a href="https://catalogue.hakai.org/dataset/ca-cioos_41770c7d-27ea-4593-ba55-040bdc5b99f0" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
    <span style="font-weight:600;color:var(--md-typeset-color);">View Record in Hakai Catalogue</span>
  </a>
  
  <a href="https://hakaiinstitute.github.io/hakai-metadata-entry-form#/en/hakai/tV5qE0aUgaOjSVmgPgiZ6MyHuSy1/-MkEosZGlTnDy2oMp9nX" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:200px;padding:1rem 1.5rem;border-radius:8px;background:var(--md-code-bg-color);text-decoration:none;border-left:4px solid var(--md-primary-fg-color);box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;align-items:center;">
    <span style="font-weight:600;color:var(--md-typeset-color);">Resolve Issues in Metadata Entry Form</span>
  </a>
  
</div>

| Issue                                                                                                                                                                                               |
|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ERDDAP data date mismatch: last data point year 2023 is later than the metadata Data Reference Date year(s) [2022] https://catalogue.hakai.org/erddap/tabledap/HakaiRiversInletMooringResearch.html |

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
            "name" : "Oceanographic Mooring Time Series, Rivers Inlet, BC, Canada (Research)"
        },
        "geometry": {'type': 'Point', 'coordinates': [-127.531247, 51.601505]}
    }
    L.geoJSON(geojsonFeature).addTo(map);
   })
</script>