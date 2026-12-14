---
hide:
 - toc
---
# Hakai Metadata Records Issue Summary

This page present a summary of issues detected on the [Hakai Catalogue]().

## Issue Distribution

<div id="issue-distribution-chart" style="width:100%;min-height:400px;"></div>
<script>
(function waitForPlotly() {
  if (typeof Plotly !== 'undefined') {
    var fig = {"data": [{"hovertemplate": "Number of Records with Issue=%{text}<br>message=%{y}<extra></extra>", "legendgroup": "", "marker": {"color": "#AA2026", "pattern": {"shape": ""}}, "name": "", "orientation": "h", "showlegend": false, "text": [1.0, 1.0, 1.0, 2.0, 3.0, 4.0, 5.0, 7.0, 13.0, 80.0], "textposition": "outside", "x": [1, 1, 1, 2, 3, 4, 5, 7, 13, 80], "xaxis": "x", "y": ["Failed to retrieve DOI from dataCite [404] The resource you are looking for doesn't exist.", "No funder", "Resource is also listed as a Related Work", "Resource GitHub repository is not under the HakaiInstitute organization", "Broken link (202)", "Broken link (404)", "ERDDAP data date mismatch", "Invalid Resource URL", "GitHub release date mismatch", "Metadata mismatch"], "yaxis": "y", "type": "bar", "cliponaxis": false}], "layout": {"template": {"data": {"scatter": [{"type": "scatter"}]}}, "xaxis": {"anchor": "y", "domain": [0.0, 1.0], "title": {"text": "Number of Records with Issue"}, "tickformat": "d"}, "yaxis": {"anchor": "x", "domain": [0.0, 1.0], "title": {}, "tickfont": {"size": 10}, "linecolor": "black", "automargin": true}, "legend": {"tracegroupgap": 0}, "margin": {"t": 20, "l": 0, "r": 60, "b": 40}, "barmode": "relative", "plot_bgcolor": "rgba(0,0,0,0)", "paper_bgcolor": "rgba(0,0,0,0)", "showlegend": false}};
    var el = document.getElementById('issue-distribution-chart');
    Plotly.newPlot(el, fig.data, fig.layout, {responsive: true}).then(function() {
      el.on('plotly_click', function(data) {
        var label = data.points[0].y;
        var slug = label.replace(/[.'"]/g, '').replace(/[^a-zA-Z0-9]/g, '-').toLowerCase().replace(/-+/g, '-');
        window.location.href = slug + '/';
      });
    });
  } else {
    setTimeout(waitForPlotly, 50);
  }
})();
</script>

## Records Summary

<table border="1" class="dataframe table table-striped table-hover table-sm" id="records_table">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Title</th>
      <th>publication</th>
      <th>revision</th>
      <th>Issues</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>319</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3c8efc65-f4a8-4089-8f19-f30a72a5b1fe'>Kelp canopy area time series derived from Planet satellite imagery (3 m) British Columbia, Canada</a></td>
      <td>2026-12-09</td>
      <td>2026-12-09</td>
      <td></td>
    </tr>
    <tr>
      <th>318</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5843a289-2c88-4253-bed8-25b5b58b1d79'>Spatial extent of surface canopy kelp derived from fixed-wing surveys (2022), Central Coast, British Columbia, Canada</a></td>
      <td>2026-12-07</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>317</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c34dba66-59dd-4687-b21a-47f7fd230c72'>Data record does not exist anymore: Bathymetric Substrate Survey of the Hoeya Sill - 2023</a></td>
      <td>2026-12-04</td>
      <td>2026-12-10</td>
      <td><a title='218d7bf5-8f01-4ee2-b0d2-e2dbd81594a9' href='../records/218d7bf5-8f01-4ee2-b0d2-e2dbd81594a9'>1</a></td>
    </tr>
    <tr>
      <th>315</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3802d5c7-b0db-4792-bed9-af49b0727cce'>Seawater Inorganic Carbonate System Measurements and Derived Parameters from Bottle Samples and Corresponding CTD Measurements Collected in Bute, Knight, and Toba Inlets Between June 24 and June 27, 2019</a></td>
      <td>2026-12-03</td>
      <td>2026-12-03</td>
      <td></td>
    </tr>
    <tr>
      <th>316</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_78686602-1aa9-4246-8a24-915471fe4255'>Spatial extent of surface canopy kelp derived from fixed-wing surveys (2025), North Coast, British Columbia, Canada</a></td>
      <td>2026-12-03</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>314</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0bdcc00f-973e-4831-a6e2-38e710574b26'>Nutrients including Nitrate-Nitrite, Silicate, Phosphate measured throughout Coastal BC (Research)</a></td>
      <td>2026-12-02</td>
      <td>2026-12-08</td>
      <td></td>
    </tr>
    <tr>
      <th>313</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f102e1a1-3066-4c98-a71b-de8b534da4b4'>Seawater Carbon Dioxide (CO2) Content from the SuperCO2 System in the Pacific Ecosystem Autonomous Research Laboratory, Bamfield Marine Sciences Centre, BC, Canada (Research)</a></td>
      <td>2026-12-01</td>
      <td>2026-12-01</td>
      <td></td>
    </tr>
    <tr>
      <th>311</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_59b61363-6283-428f-bcad-27553fdb3549'>Pacific eDNA Coastal Observatory (PECO)</a></td>
      <td>2026-11-26</td>
      <td>2026-11-26</td>
      <td></td>
    </tr>
    <tr>
      <th>312</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_789a8909-d7de-45d7-987e-0de1f4186dfd'>Data for Paper: Effect of environmental DNA sampling resolution in detecting nearshore fish biodiversity compared to capture surveys</a></td>
      <td>2026-11-26</td>
      <td>2026-11-26</td>
      <td><a title='4ef0965c-2293-4478-bb28-8ad679f12c43' href='../records/4ef0965c-2293-4478-bb28-8ad679f12c43'>1</a></td>
    </tr>
    <tr>
      <th>310</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6231af54-b405-4b6b-bfb9-4d9fe8ad247d'>The Quadra Biomarathon: Year-round eDNA samples from Quadra Island, BC (2020-2023)</a></td>
      <td>2026-11-17</td>
      <td>2026-12-04</td>
      <td></td>
    </tr>
    <tr>
      <th>307</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_244b5915-0ccf-4fab-9720-d2ac9394a27b'>LiDAR Dataset - Calvert Island - 2012 & 2014 - British Columbia - Canada</a></td>
      <td>2026-10-28</td>
      <td>2026-10-28</td>
      <td></td>
    </tr>
    <tr>
      <th>308</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_70568978-7011-4ebf-8857-c5fd538ab0e1'>Bathymetric Survey of the Fraser River - 2023</a></td>
      <td>2026-10-28</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>309</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a8f45d4f-6e6b-4cce-a92d-28e8924148b7'>Phytoplankton and zooplankton observations from coastal British Columbia, Canada, and Southeast Alaska, United States</a></td>
      <td>2026-10-28</td>
      <td>2026-10-28</td>
      <td></td>
    </tr>
    <tr>
      <th>306</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d1bde732-9401-4cd9-9e4a-2e5b02a69ad2'>Parasitism of an intertidal foundation species: Allometric scaling and environmental constraints on trematode distribution in barnacles across biological scales</a></td>
      <td>2026-10-27</td>
      <td>2026-10-29</td>
      <td><a title='a3b64e3a-3315-4d64-81d8-6e772e44951d' href='../records/a3b64e3a-3315-4d64-81d8-6e772e44951d'>1</a></td>
    </tr>
    <tr>
      <th>305</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f622773a-3ac2-4d91-bc4d-7286c7324434'>Genetic evidence for the presence of Maritrema gratiosum in the Northeast Pacific</a></td>
      <td>2026-10-26</td>
      <td>2026-10-26</td>
      <td><a title='9cdf1117-a07a-4fc1-ba03-e69f3e2963fb' href='../records/9cdf1117-a07a-4fc1-ba03-e69f3e2963fb'>1</a></td>
    </tr>
    <tr>
      <th>304</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6795d6e1-cca7-484c-b5f3-0eff351b91df'>Observations from the 2024 Hakai Quadra Island Bioblitz</a></td>
      <td>2026-10-19</td>
      <td>2026-10-19</td>
      <td></td>
    </tr>
    <tr>
      <th>303</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_377d68a4-59d3-4026-8f1e-3c754a7bc1f4'>The Integrated Coastal Observatory 1.0</a></td>
      <td>2026-10-13</td>
      <td>2026-10-16</td>
      <td></td>
    </tr>
    <tr>
      <th>301</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_290a0bb2-ddcb-4150-be33-0c0eaa2fa243'>Freezing seawater samples alters eDNA community composition and richness</a></td>
      <td>2026-10-08</td>
      <td>2026-12-03</td>
      <td></td>
    </tr>
    <tr>
      <th>302</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_94d216e4-79b5-49cd-a940-bdaecaaa674a'>Vertical water property profiles from ship-based casts and autonomous profilers in coastal British Columbia, Canada</a></td>
      <td>2026-10-08</td>
      <td>2026-10-08</td>
      <td></td>
    </tr>
    <tr>
      <th>300</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_741bd412-6387-4dcd-8d61-7046b949f406'>Global Eutrophication Monitoring Dataset of Trinidad and Tobago</a></td>
      <td>2026-10-06</td>
      <td>2026-10-06</td>
      <td><a title='1e13d2ee-580f-4785-838b-908a449781a3' href='../records/1e13d2ee-580f-4785-838b-908a449781a3'>2</a></td>
    </tr>
    <tr>
      <th>298</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_da232383-781d-4852-8542-cf0cb8aa5f26'>Data for Paper: Detection differences between eDNA and mid-water trawls are driven by fish biomass and habitat preferences</a></td>
      <td>2026-10-05</td>
      <td>2026-10-16</td>
      <td><a title='d269f354-8527-4e94-bb32-9de4fe3fabdf' href='../records/d269f354-8527-4e94-bb32-9de4fe3fabdf'>1</a></td>
    </tr>
    <tr>
      <th>299</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e5e61f93-db9b-48d0-b779-45e73fabfd0a'>High Resolution Coastal Carbon Monitoring in the Northeast Pacific</a></td>
      <td>2026-10-05</td>
      <td>2026-10-05</td>
      <td></td>
    </tr>
    <tr>
      <th>297</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ac765dbb-8e47-415d-8685-d9090946b86b'>Marine invertebrate DNA Barcodes from Quadra Island, BC (Biomarathon)</a></td>
      <td>2026-09-21</td>
      <td>2026-11-12</td>
      <td></td>
    </tr>
    <tr>
      <th>296</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_aeb30028-a7eb-462e-ac0f-6c5fe101d4a2'>DNA Metabarcoding Captures Temporal and Vertical Dynamics of Mesozooplankton Communities</a></td>
      <td>2026-09-17</td>
      <td>2026-09-17</td>
      <td></td>
    </tr>
    <tr>
      <th>295</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b922699f-69b6-4d63-b538-7c290086a408'>BC Estuary Water Quality Monitoring Data - Quw'utsun/Xwulqw'selu River Estuary (Provisional)</a></td>
      <td>2026-09-15</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>279</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_05c75bd9-1953-4ab9-8573-878845854662'>BC Estuary Water Quality Monitoring Data - Glendale River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>280</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0e50f5a3-6100-4f1a-b184-ba327def9f3a'>BC Estuary Water Quality Monitoring Data - Kaouk River estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>281</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_2ba57f02-c88b-42b8-8f8c-07cfdeab45d3'>BC Estuary Water Quality Monitoring Data - Kw'a'luxw River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>282</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_354b5b83-e752-4ffb-a740-d1cdc02ac8c6'>BC Estuary Water Quality Monitoring Data - Dtlaxsiwè River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>283</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_58a5140a-0b2c-4186-a648-53d9f58e5226'>BC Estuary Water Quality Monitoring Data - Kvai River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>284</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7fbc28f7-ee87-4361-bbee-0ed8ce24522d'>BC Estuary Water Quality Monitoring Data - Gwa'dzi River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>285</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_81883927-2334-45eb-b1c5-f6deb7add791'>BC Estuary Water Quality Monitoring Data - Conuma River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>286</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_83a949b4-99be-4a36-a910-0c81946a9bf6'>BC Estuary Water Quality Monitoring Data - Muuyaḥi River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>287</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_86f1dd95-27a0-4c52-97e4-15be649ce73a'>BC Estuary Water Quality Monitoring Data - Xwésam River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>288</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ae7e017c-9211-4f98-b56e-90a4bbac161c'>BC Estuary Water Quality Monitoring Data - Snuneymuxw River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>289</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_bea3da72-dafe-4e25-b5b2-0176e0ffba44'>BC Estuary Water Quality Monitoring Data - Chemainus River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>290</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d6e2bb44-2cad-4008-8af8-268054f5dfc6'>BC Estuary Water Quality Monitoring Data - Asiixw River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>291</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_dce15b7b-3772-4106-ab20-c3979c4c3f57'>BC Estuary Water Quality Monitoring Data - Fulmore River - Shoal Creek Estuary Complex (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>292</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_dfb93c87-300e-4843-91f9-7c51bc59422e'>BC Estuary Water Quality Monitoring Data - Little Qualicum River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>293</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e9b72149-8cf1-4000-ae3e-6b29ad60b078'>BC Estuary Water Quality Monitoring Data - Malksope River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>294</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ed84df74-5a2d-4a7d-87c8-a7b93f11088e'>BC Estuary Water Quality Monitoring Data - Nalaxdlala River Estuary (Provisional)</a></td>
      <td>2026-09-11</td>
      <td>2026-09-23</td>
      <td></td>
    </tr>
    <tr>
      <th>277</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1f1774ff-7398-4099-b89f-59df7ef0749e'>Surface underway seawater and marine boundary layer observations of partial pressure of carbon dioxide (pCO2), water temperature, salinity and other parameters made during the M/V Seaspan Royal cruises in the coastal waters of British Columbia, Canada from 2022-07-01 to 2022-12-20</a></td>
      <td>2026-09-10</td>
      <td>2026-09-10</td>
      <td></td>
    </tr>
    <tr>
      <th>278</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a787372d-e6f0-4128-bd08-7e9f5e667e1d'>Discrete water chemistry measurements of the carbon dioxide system, nutrients, and organic carbon in fresh and marine waters of the Northeast Pacific coast of North America</a></td>
      <td>2026-09-10</td>
      <td>2026-12-08</td>
      <td></td>
    </tr>
    <tr>
      <th>276</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b4844ae2-d9c1-42f2-ae4d-a8f994c395a0'>Putting fjord biodiversity on the map for British Columbia conservation planning</a></td>
      <td>2026-09-09</td>
      <td>2026-09-28</td>
      <td><a title='c7a168e8-f15e-446f-a49d-0b4a1f043ac2' href='../records/c7a168e8-f15e-446f-a49d-0b4a1f043ac2'>1</a></td>
    </tr>
    <tr>
      <th>275</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_52e97374-bee5-4b1a-9b85-7170a5df8d6b'>Biomass and density of Pycnopodia helianthoides from the central coast of BC</a></td>
      <td>2026-09-01</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>272</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_73abfecf-d35c-4f9c-a991-eee5cece08ea'>Kelp Canopy Extent 2012 - NW Calvert Island</a></td>
      <td>2026-08-31</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>273</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_940218ef-d7f8-4f3f-9e69-52150ecdbec5'>North Vancouver Island Aerial Survey - 2024 - Airborne Coastal Observatory</a></td>
      <td>2026-08-31</td>
      <td>2026-12-09</td>
      <td><a title='bc1133da-5601-4f92-bc53-41be547c936b' href='../records/bc1133da-5601-4f92-bc53-41be547c936b'>3</a></td>
    </tr>
    <tr>
      <th>274</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c7466354-bacc-4781-acdc-543dd03d1eab'>Nanwakolas LiDAR Surveys - Airborne Coastal Observatory</a></td>
      <td>2026-08-31</td>
      <td>2026-12-10</td>
      <td><a title='39818579-9692-4256-9810-d8b80e9821aa' href='../records/39818579-9692-4256-9810-d8b80e9821aa'>2</a></td>
    </tr>
    <tr>
      <th>271</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_53189107-9df5-426b-acb4-f903468554fe'>Comparing invertebrate and seaweed diversity in kelp forests and urchin barrens in Owen Bay, British Columbia, using Autonomous Reef Monitoring Structures (ARMS)</a></td>
      <td>2026-08-25</td>
      <td>2026-08-25</td>
      <td><a title='c4932b55-1dd8-4f2f-89da-5822056ecc37' href='../records/c4932b55-1dd8-4f2f-89da-5822056ecc37'>1</a></td>
    </tr>
    <tr>
      <th>269</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0219e1d6-8dfc-4718-b89b-ea3dff06a70d'>Modeled Eelgrass Extent, British Columbia, Canada</a></td>
      <td>2026-08-19</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>270</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d43a79c1-a6ba-4e37-8dc2-6ced6312828e'>Data from Manuscript: Parasites of the hermit crab Pagurus hirsutiusculus; distribution, prevalence, and thermal ecology</a></td>
      <td>2026-08-19</td>
      <td>2026-12-10</td>
      <td><a title='3988f8e8-36ea-4cda-9bd9-a03157116ef5' href='../records/3988f8e8-36ea-4cda-9bd9-a03157116ef5'>1</a></td>
    </tr>
    <tr>
      <th>268</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3f40326a-23f9-4e30-a16a-f332ace14e2f'>Nereocystis kelp canopy productivity data from BC Central Coast</a></td>
      <td>2026-08-04</td>
      <td>2026-09-24</td>
      <td></td>
    </tr>
    <tr>
      <th>267</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4add33cd-b182-4825-900a-5695f333125a'>Weather Station Time Series, Hyacinthe Bay, BC, Canada (Provisional)</a></td>
      <td>2026-07-31</td>
      <td>2026-07-31</td>
      <td></td>
    </tr>
    <tr>
      <th>264</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_482d2463-0c81-4d62-a22a-1c0942b3c1fa'>Observations from the 2019 Hakai Deep Water Bioblitz</a></td>
      <td>2026-07-27</td>
      <td>2026-07-27</td>
      <td></td>
    </tr>
    <tr>
      <th>265</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_542a20b8-242e-4199-a062-5b76ea9cbf2d'>Observations from the 2018 Hakai Terrestrial Bioblitz</a></td>
      <td>2026-07-27</td>
      <td>2026-07-29</td>
      <td></td>
    </tr>
    <tr>
      <th>266</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d69bf79e-b616-404e-bbfc-92932ca74087'>Observations from the 2018 Hakai Seagrass Bioblitz</a></td>
      <td>2026-07-27</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>263</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_999da1dd-efde-4a55-868b-ce2d6ca3b983'>Observations from the 2017 Hakai MarineGEO Bioblitz</a></td>
      <td>2026-07-24</td>
      <td>2026-07-24</td>
      <td></td>
    </tr>
    <tr>
      <th>262</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d986aade-6bf1-4dfa-97c2-686975f944d5'>Watersheds Stream Stations Timeseries, Calvert and Hecate Islands, BC, Canada (Research)</a></td>
      <td>2026-06-26</td>
      <td>2026-07-13</td>
      <td><a title='ff456916-01f7-4eb0-961f-3658f0b4f39b' href='../records/ff456916-01f7-4eb0-961f-3658f0b4f39b'>1</a></td>
    </tr>
    <tr>
      <th>261</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_79368bf3-8f02-4355-837e-3a6cef0d2886'>Watersheds Stream Stations Timeseries, Calvert and Hecate Islands, BC, Canada (Provisional)</a></td>
      <td>2026-06-25</td>
      <td>2026-07-13</td>
      <td><a title='67b81524-e385-439e-9bc1-03bd4652eba6' href='../records/67b81524-e385-439e-9bc1-03bd4652eba6'>1</a></td>
    </tr>
    <tr>
      <th>260</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5e4f925a-9cf2-4e33-ae22-75c5b326ce6c'>Time series of eelgrass (Zostera marina) meadow extent derived from drone surveys, Central Coast, British Columbia</a></td>
      <td>2026-06-16</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>259</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b45dbc9d-bf7a-4734-86cd-3397e7c9ac62'>Sea surface temperature data in False Creek, British Columbia</a></td>
      <td>2026-06-08</td>
      <td>2026-12-10</td>
      <td><a title='05dac0a6-a26c-4cb5-895d-132b5e2134cd' href='../records/05dac0a6-a26c-4cb5-895d-132b5e2134cd'>1</a></td>
    </tr>
    <tr>
      <th>257</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_2e5ddbaa-4f0c-4339-8595-1ddbd35c3df4'>Glacier and Icefield Aerial Surveys in British Columbia, Washington, and Alberta - 2025 - Airborne Coastal Observatory</a></td>
      <td>2026-06-02</td>
      <td>2026-12-10</td>
      <td><a title='e1247209-cc26-4788-82a2-dd8a5c971e22' href='../records/e1247209-cc26-4788-82a2-dd8a5c971e22'>2</a></td>
    </tr>
    <tr>
      <th>258</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_656ea307-fed0-48ca-b5d8-1bc017dc52d2'>Botanical Beach - Juan de Fuca Provincial Park - Drone Mapping</a></td>
      <td>2026-06-02</td>
      <td>2026-12-10</td>
      <td><a title='5ac3ac5f-702e-43d8-bcb7-79f30c4d9e08' href='../records/5ac3ac5f-702e-43d8-bcb7-79f30c4d9e08'>2</a></td>
    </tr>
    <tr>
      <th>255</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6c34ed6e-5a17-41f2-b83a-cd59d1ce07bd'>Knight Inlet Multibeam Bathymetry Survey</a></td>
      <td>2026-05-28</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>256</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8755f475-2133-4205-baff-5e2937824f45'>Poole Creek Aerial Surveys - Airborne Coastal Observatory</a></td>
      <td>2026-05-28</td>
      <td>2026-12-10</td>
      <td><a title='ce6f3f8c-6b57-4f18-be46-8c0b5a4baeb9' href='../records/ce6f3f8c-6b57-4f18-be46-8c0b5a4baeb9'>2</a></td>
    </tr>
    <tr>
      <th>253</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7e49967a-b5ab-443d-860b-e3c0eb0f709c'>Horne Lake Bathymetry Mapping</a></td>
      <td>2026-05-27</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>254</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e897c9d0-3fca-4c89-b37f-e571413ffd12'>Joffre Provincial Park Aerial Surveys - 2025 - Airborne Coastal Observatory</a></td>
      <td>2026-05-27</td>
      <td>2026-12-10</td>
      <td><a title='18f56a52-11af-446a-aea9-07feca8d197e' href='../records/18f56a52-11af-446a-aea9-07feca8d197e'>2</a></td>
    </tr>
    <tr>
      <th>252</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_08d3e779-2f44-4ce3-82cb-c7b763f72175'>DNA metabarcoding data from Autonomous Reef Monitoring Structures (ARMS) deployed around Calvert Island British Columbia</a></td>
      <td>2026-05-08</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>251</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a8671db6-81cc-4c92-b681-58595fe66182'>Water Property Measurements from the Bute Inlet Ocean Observing Station (BIOOS) Wirewalker, Bute Inlet, BC, Canada (Provisional)</a></td>
      <td>2026-04-27</td>
      <td>2026-08-14</td>
      <td></td>
    </tr>
    <tr>
      <th>250</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_33c8ce77-0674-4933-a305-01a25d253f70'>Sea star microbiome data from 16S amplicon sequencing associated with rocky intertidal sites on Calvert and Quadra Islands</a></td>
      <td>2026-04-24</td>
      <td>2026-12-03</td>
      <td></td>
    </tr>
    <tr>
      <th>249</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f7538807-4d49-4ed8-ad36-836c0e71428a'>3m Digital Elevation Model - Calvert Island - British Columbia - Canada</a></td>
      <td>2026-04-16</td>
      <td>2026-12-10</td>
      <td><a title='b7b923ed-b3fa-48b3-878d-40a3797046bc' href='../records/b7b923ed-b3fa-48b3-878d-40a3797046bc'>2</a></td>
    </tr>
    <tr>
      <th>247</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_91107fce-93a4-4bc9-bce4-e7d9e1cf02a0'>Sentinel 3A and 3B Chlorophyll and Suspended Matter Concentrations for Coastal British Columbia and Southeast Alaska, 8-Day Average (Research)</a></td>
      <td>2026-04-15</td>
      <td>2026-10-29</td>
      <td><a title='185462b6-5d10-43d8-91b2-b92010e80ff4' href='../records/185462b6-5d10-43d8-91b2-b92010e80ff4'>2</a></td>
    </tr>
    <tr>
      <th>248</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d1bef0b7-4d15-4bc1-bf34-faca6352891f'>Daily satellite (Sentinel 3A and 3B) chlorophyll and suspended matter concentrations for coastal British Columbia and southeast Alaska</a></td>
      <td>2026-04-15</td>
      <td>2026-10-29</td>
      <td><a title='caf810f0-228a-4827-856c-f9b07a2377af' href='../records/caf810f0-228a-4827-856c-f9b07a2377af'>2</a></td>
    </tr>
    <tr>
      <th>245</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ba41d935-f293-447f-be3d-7098e569b431'>Water Property Measurements from Conductivity-Temperature-Depth Profilers, BC, Canada (Research)</a></td>
      <td>2026-04-13</td>
      <td>2026-09-28</td>
      <td><a title='613ba2f9-b21d-445f-8eaa-f42950c9350b' href='../records/613ba2f9-b21d-445f-8eaa-f42950c9350b'>1</a></td>
    </tr>
    <tr>
      <th>246</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_fb5c9e1e-a911-46b7-8c1d-e34215a105ed'>Seawater Carbon Dioxide (CO2) Content from the Burke-o-Lator pCO2/TCO2 Analyzer located at Bamfield Marine Sciences Centre, Bamfield, BC, Canada (Provisional)</a></td>
      <td>2026-04-13</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>244</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_bafcd0eb-8249-471b-b93b-0797cfeea287'>Spatial extent of surface canopy kelp derived from fixed-wing surveys (2020), Central Coast, British Columbia, Canada</a></td>
      <td>2026-03-30</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>242</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1efbadd2-e735-48cc-9498-e3a5a88e48a6'>Seawater Carbon Dioxide (CO2) Content from the SuperCO2 System in the Pacific Ecosystem Autonomous Research Laboratory, Bamfield Marine Sciences Centre, BC, Canada (Provisional)</a></td>
      <td>2026-03-27</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>243</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b2b18171-35b6-4345-b81b-497a90c2e7c5'>Seagrass fish and macroinvertebrate swaths BC Central Coast</a></td>
      <td>2026-03-27</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>241</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d7b34963-67bc-404b-bdd1-b41cc750bdaa'>Fraser River Airborne Surveys - 2020 - Airborne Coastal Observatory</a></td>
      <td>2026-03-26</td>
      <td>2026-12-10</td>
      <td><a title='63f6c693-7c22-49cc-ad7d-9aa1774a5972' href='../records/63f6c693-7c22-49cc-ad7d-9aa1774a5972'>2</a></td>
    </tr>
    <tr>
      <th>240</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_84820f31-b6db-479c-a47e-f22f2899b4d2'>Biogeochemical Sampling of 28 Streams on Vancouver Island</a></td>
      <td>2026-03-20</td>
      <td>2026-06-22</td>
      <td><a title='0e92249d-74e1-4253-a8a5-876d08a8ff65' href='../records/0e92249d-74e1-4253-a8a5-876d08a8ff65'>1</a></td>
    </tr>
    <tr>
      <th>239</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_984e6b72-15d0-4742-bb2d-9ac13b14383a'>Stream Temperature Observations for Three Streams Near Gold River</a></td>
      <td>2026-03-09</td>
      <td>2026-04-16</td>
      <td></td>
    </tr>
    <tr>
      <th>237</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a924b31b-9882-4abe-8d8e-e875dbbbec82'>Surface Seawater and Marine Boundary Layer CO2 Time Series from the Bute Inlet Ocean Observing Station (BIOOS) Buoy, Bute Inlet, BC, Canada (Provisional)</a></td>
      <td>2026-02-27</td>
      <td>2026-07-08</td>
      <td></td>
    </tr>
    <tr>
      <th>238</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_bfefcdf9-c922-4e4f-a958-aa6da739d3cd'>Surface Seawater and Marine Boundary Layer CO2 Time Series from the Bute Inlet Ocean Observing Station (BIOOS) Buoy, Bute Inlet, BC, Canada (Research)</a></td>
      <td>2026-02-27</td>
      <td>2026-07-28</td>
      <td><a title='0894f661-f9cb-48cb-a0b4-8a001eb69420' href='../records/0894f661-f9cb-48cb-a0b4-8a001eb69420'>1</a></td>
    </tr>
    <tr>
      <th>236</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_cfa4ad65-ee12-47c0-9527-206a0f8d92ae'>Hakai Institute Drone Data Index</a></td>
      <td>2026-02-24</td>
      <td>2026-12-10</td>
      <td><a title='3d082072-1ee8-4005-8bba-f9ec795ad5ab' href='../records/3d082072-1ee8-4005-8bba-f9ec795ad5ab'>2</a></td>
    </tr>
    <tr>
      <th>235</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7cafde4f-bdd5-4b95-a41d-7939ddcf08c6'>Time series of quarterly kelp canopy extent from Landsat 5, 7, 8, and 9 since 1985</a></td>
      <td>2026-01-29</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>234</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_43bad5e5-0484-4c11-80a5-c844245f940e'>Farwell Canyon Airborne Surveys - 2024 - Airborne Coastal Observatory</a></td>
      <td>2026-01-23</td>
      <td>2026-12-10</td>
      <td><a title='37440dfd-53f8-462b-a544-b6c8d39c44cd' href='../records/37440dfd-53f8-462b-a544-b6c8d39c44cd'>2</a></td>
    </tr>
    <tr>
      <th>233</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c544ef5b-967d-46b2-bbcf-395116b50e7d'>Mystery Creek Aerial Photo and LiDAR Survey - 2025 - Airborne Coastal Observatory</a></td>
      <td>2025-12-16</td>
      <td>2026-12-10</td>
      <td><a title='9eda1bfc-0d13-4e1d-9542-b9a7cce16991' href='../records/9eda1bfc-0d13-4e1d-9542-b9a7cce16991'>2</a></td>
    </tr>
    <tr>
      <th>232</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_35900174-c64a-493e-9a7e-390ac7e997e4'>Bowhead Whale Drone Data Collection - Cumberland Sound - Nunavut</a></td>
      <td>2025-12-15</td>
      <td>2026-12-10</td>
      <td><a title='5fc21b4d-2dfa-4908-8aaf-90a82509324a' href='../records/5fc21b4d-2dfa-4908-8aaf-90a82509324a'>2</a></td>
    </tr>
    <tr>
      <th>230</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5b4cbe9f-8f2e-414c-80ff-741372891fe9'>Gitga'at Territory Coastal Monitoring and Mapping - Airborne Coastal Observatory</a></td>
      <td>2025-11-12</td>
      <td>2026-12-10</td>
      <td><a title='b9671efe-5980-452b-90f8-f30e4f1bc194' href='../records/b9671efe-5980-452b-90f8-f30e4f1bc194'>2</a></td>
    </tr>
    <tr>
      <th>231</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b5f0f854-efe1-4132-808d-074244d813e1'>Gitga'at Territory Coastal Mapping Project</a></td>
      <td>2025-11-12</td>
      <td>2026-12-10</td>
      <td><a title='0074861a-39f2-42c1-ae71-abef4f78fd78' href='../records/0074861a-39f2-42c1-ae71-abef4f78fd78'>2</a></td>
    </tr>
    <tr>
      <th>229</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_132cecdf-de8a-4b17-b610-0e2b3a343812'>Spatial extent of surface canopy kelp derived from fixed-wing surveys (2024), North Coast, British Columbia, Canada</a></td>
      <td>2025-10-31</td>
      <td>2026-12-08</td>
      <td></td>
    </tr>
    <tr>
      <th>228</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_9a018fe0-8bd1-41d1-af8d-079960b71473'>Data from: Prentice et al. 2025. Vibrio pectenicida strain FHCF-3 is a causative agent of sea star wasting disease</a></td>
      <td>2025-10-29</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>227</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7e9c97a3-4bf1-4852-81b6-d74cedf2c94c'>Environmental DNA survey of Calvert Island, British Columbia, 2021</a></td>
      <td>2025-10-28</td>
      <td>2026-09-28</td>
      <td></td>
    </tr>
    <tr>
      <th>226</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_012164c6-28dd-4078-b702-f0c2ce63d548'>Biodiversity and Oceanographic data from the False Creek Bioblitz, 2022</a></td>
      <td>2025-10-18</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>225</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_291b98a4-d868-462c-852a-d6cf79ecf6ce'>Time series of surface kelp canopy area derived from remotely piloted aerial systems (RPAS, or drone) surveys, Central Coast, British Columbia</a></td>
      <td>2025-10-14</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>222</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_34a20547-cb60-4ecf-901b-f4ca52eae451'>Spatial extent of surface canopy kelp derived from fixed-wing surveys (2024), Central Coast, British Columbia, Canada</a></td>
      <td>2025-10-06</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>223</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e8343aa0-dbea-4267-9f78-662bec08d4bc'>Spatial extent of surface canopy kelp derived from fixed-wing surveys (2020-2022), Central Coast, British Columbia, Canada</a></td>
      <td>2025-10-06</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>224</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f7a867ce-0f18-43f6-8148-775235d800b6'>Spatial extent of surface canopy kelp derived from fixed-wing surveys (2023), Central Coast, British Columbia, Canada</a></td>
      <td>2025-10-06</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>220</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_39a83551-ab8e-45be-a564-cece4b229371'>Zooplankton taxonomic abundance and biomass along the BC Coast</a></td>
      <td>2025-08-12</td>
      <td>2026-10-29</td>
      <td><a title='139df6dd-772b-424f-b830-30a5ba6abfc6' href='../records/139df6dd-772b-424f-b830-30a5ba6abfc6'>1</a></td>
    </tr>
    <tr>
      <th>221</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_dbb33efe-c207-4d9c-abef-2350595bf47a'>Size-fractionated zooplankton biomass and isotopes along the BC coast</a></td>
      <td>2025-08-12</td>
      <td>2026-12-03</td>
      <td></td>
    </tr>
    <tr>
      <th>219</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d959f8f3-6d20-42fe-94da-be49bcd3aeca'>Eelgrass (Z. marina) extent at Gulf Islands National Park Reserve eelgrass monitoring sites (2024)</a></td>
      <td>2025-08-08</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>217</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1d142201-cbbe-4c58-b2c2-1feeac112c51'>iTrack Oysters September 2023 Experiment - Environmental and Oyster Health Data</a></td>
      <td>2025-05-16</td>
      <td>2025-05-16</td>
      <td><a title='bd461764-55b0-4c63-935a-5e9d1d5a6fed' href='../records/bd461764-55b0-4c63-935a-5e9d1d5a6fed'>1</a></td>
    </tr>
    <tr>
      <th>218</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_31ac855d-bf15-42d8-b20d-754638202c66'>Sea Stars 2024 Experiment - Environmental Data</a></td>
      <td>2025-05-16</td>
      <td>2026-12-03</td>
      <td></td>
    </tr>
    <tr>
      <th>216</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_47d8bdd4-c815-4e8d-8d75-53a9db4ae46a'>Glaciers in Western North America Mass Loss Geospatial Data (2021-2024)</a></td>
      <td>2025-05-09</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>213</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_78818ed7-ec26-4004-afa1-137741ddda1e'>Calliarthron 2023 Experiment - Environmental Data</a></td>
      <td>2025-05-08</td>
      <td>2025-05-08</td>
      <td><a title='e4038a43-060b-474e-b6f2-ea68d0081053' href='../records/e4038a43-060b-474e-b6f2-ea68d0081053'>1</a></td>
    </tr>
    <tr>
      <th>214</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_87341cb3-f906-4fa5-973c-b6742aa0fbb5'>Glacier and Ice Aerial Surveys in British Columbia - 2023-2024 - Hakai Airborne Coastal Observatory</a></td>
      <td>2025-05-08</td>
      <td>2026-12-10</td>
      <td><a title='2916abf5-419e-4cd7-8e25-f45f07a21313' href='../records/2916abf5-419e-4cd7-8e25-f45f07a21313'>2</a></td>
    </tr>
    <tr>
      <th>215</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_96e3dd9c-7863-44d5-95cd-a3d0a8653d83'>Glacier and Ice Aerial Surveys in British Columbia - 2022 - Hakai Airborne Coastal Observatory</a></td>
      <td>2025-05-08</td>
      <td>2026-12-10</td>
      <td><a title='6c99bd67-3be1-4818-bf01-dfa56e910db3' href='../records/6c99bd67-3be1-4818-bf01-dfa56e910db3'>2</a></td>
    </tr>
    <tr>
      <th>212</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_53730b70-be6f-4e24-8b9d-4a5e2c491121'>Cloud-Based LiDAR Application - ELVIZ - Place Glacier, Mt. Robson, and Elliot Creek, BC</a></td>
      <td>2025-04-23</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>209</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_31e15496-e906-43f4-9120-2446ab6125b2'>Elliot Creek Aerial Photo and LiDAR Survey</a></td>
      <td>2025-04-02</td>
      <td>2026-12-10</td>
      <td><a title='046e5ef5-1480-4868-a65f-23171088bdb8' href='../records/046e5ef5-1480-4868-a65f-23171088bdb8'>2</a></td>
    </tr>
    <tr>
      <th>210</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_66fbb7f5-3644-471a-95ee-f8d3758e888b'>Mount Robson Aerial Photo and LiDAR Survey</a></td>
      <td>2025-04-02</td>
      <td>2026-12-10</td>
      <td><a title='0cef18ab-cea6-4522-baba-1bcd73a30646' href='../records/0cef18ab-cea6-4522-baba-1bcd73a30646'>2</a></td>
    </tr>
    <tr>
      <th>211</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_98807d0a-ba68-41e3-a2f5-e3248b459904'>Place Glacier Aerial Photo and LiDAR Survey</a></td>
      <td>2025-04-02</td>
      <td>2026-12-10</td>
      <td><a title='8ce79018-75da-42f8-b7cd-195a412ab532' href='../records/8ce79018-75da-42f8-b7cd-195a412ab532'>2</a></td>
    </tr>
    <tr>
      <th>208</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_52d4f546-dfdf-4bf1-b1ad-f6ec6f2663c0'>Bute Inlet Geo-Hazards & Ramsay West - 2024 - Airborne Coastal Observatory</a></td>
      <td>2025-04-01</td>
      <td>2026-12-10</td>
      <td><a title='cc016896-78d9-46e8-887d-6c1dd106c0e8' href='../records/cc016896-78d9-46e8-887d-6c1dd106c0e8'>2</a></td>
    </tr>
    <tr>
      <th>207</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_314a0846-0fe9-4c2e-81e2-d2b24ac98b6e'>Understory kelp biomass data from BC Central Coast</a></td>
      <td>2025-02-14</td>
      <td>2026-09-24</td>
      <td></td>
    </tr>
    <tr>
      <th>206</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_00f42725-0a88-4d4f-87a9-4e359d2abff4'>Knight Inlet Remotely Operated Vehicle Marine Habitat Survey</a></td>
      <td>2025-02-05</td>
      <td>2026-06-03</td>
      <td></td>
    </tr>
    <tr>
      <th>205</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_35beb32e-8dc9-42ab-9630-2ae23e414026'>Rocky Subtidal Fish and Invertebrate Community Surveys from the Central Coast of BC</a></td>
      <td>2025-01-28</td>
      <td>2026-12-10</td>
      <td><a title='4a949e26-fe94-4f63-a3c6-a62e19301102' href='../records/4a949e26-fe94-4f63-a3c6-a62e19301102'>1</a></td>
    </tr>
    <tr>
      <th>204</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d7ffd737-5725-4a56-9134-a9ad91c2734d'>Seton and Anderson Lake Multibeam Survey - 2024 - British Columbia</a></td>
      <td>2025-01-10</td>
      <td>2026-12-10</td>
      <td><a title='8dc6dfd7-cda8-4fbf-af6a-dcae7d92ed0e' href='../records/8dc6dfd7-cda8-4fbf-af6a-dcae7d92ed0e'>2</a></td>
    </tr>
    <tr>
      <th>203</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_9fafb4c8-e61f-4372-ac71-c1ddbe57d80c'>Data record does not exist anymore: Geomorphology - Calvert Island</a></td>
      <td>2025-01-03</td>
      <td>2026-06-09</td>
      <td></td>
    </tr>
    <tr>
      <th>202</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_af344fb9-4901-470c-a441-41f11ee2ccd7'>iTrack Oysters February 2023 Experiment - Environmental and Oyster Health Data</a></td>
      <td>2024-12-19</td>
      <td>2026-10-06</td>
      <td></td>
    </tr>
    <tr>
      <th>201</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7fd3ec6c-083a-4942-84b4-215e69492072'>Phytoplankton Pigment Time Series from High-Performance Liquid Chromatography for the Northern Salish Sea and Central Coast, BC, Canada (Research)</a></td>
      <td>2024-12-11</td>
      <td>2026-10-29</td>
      <td><a title='cb0f4710-d78a-4073-959c-95f874f88711' href='../records/cb0f4710-d78a-4073-959c-95f874f88711'>1</a></td>
    </tr>
    <tr>
      <th>200</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5185ac00-8148-4472-adfd-21741d8a10ce'>Sentinels of Change Sea Surface Temperature Time Series Data Along the British Columbia Coast</a></td>
      <td>2024-11-27</td>
      <td>2026-02-05</td>
      <td></td>
    </tr>
    <tr>
      <th>199</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f762a307-6dfb-41a8-a56c-ecacfb075a0a'>Denali Fault - 2024 - Airborne LiDAR Survey</a></td>
      <td>2024-11-26</td>
      <td>2026-12-10</td>
      <td><a title='265e0ec8-1d85-4e73-b85d-371845dbd08f' href='../records/265e0ec8-1d85-4e73-b85d-371845dbd08f'>2</a></td>
    </tr>
    <tr>
      <th>198</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d4942b86-d362-40a3-9399-c124c4c263bd'>Larval Dungeness crab abundance and size time series along the coast of British Columbia</a></td>
      <td>2024-11-25</td>
      <td>2026-09-17</td>
      <td></td>
    </tr>
    <tr>
      <th>197</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_48acba27-5e01-4b41-9a0e-f3fc8d809a13'>MusselSeg: Semantic Segmentation for Rocky Intertidal Mussel Habitat</a></td>
      <td>2024-11-22</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>196</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c513de71-ac9d-43fa-b693-8f865de4b137'>Fraser River Landslide Project - 2022-2024 - Drone Data</a></td>
      <td>2024-11-21</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>195</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f25b00ba-ad63-42b3-8021-3fb6aa99baff'>Fraser River Landslide Project - Sites of Concern 2024</a></td>
      <td>2024-11-18</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>194</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6e947d50-8392-42ce-bff9-24b126c7cab7'>Spatial extent of eelgrass (Zostera marina) beds from monitoring sites within the greater park ecosystem of Pacific Rim National Park Reserve (2017, 2018)</a></td>
      <td>2024-11-06</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>193</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6756b221-28a0-4848-9761-905cbd558cd7'>Protistan plankton time series and spatial data from the Salish Sea and central coast, British Columbia, Canada</a></td>
      <td>2024-10-10</td>
      <td>2026-10-29</td>
      <td></td>
    </tr>
    <tr>
      <th>188</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0507a738-cd65-4ba4-943e-42b9d022b637'>Fraser River Airborne Surveys - 2021 - Hakai Airborne Coastal Observatory</a></td>
      <td>2024-10-09</td>
      <td>2026-12-10</td>
      <td><a title='52d607c9-46cd-4be9-a752-1b5446272f32' href='../records/52d607c9-46cd-4be9-a752-1b5446272f32'>2</a></td>
    </tr>
    <tr>
      <th>189</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_189dd319-d5ef-4f2a-a060-df8d47628b86'>Elliot Creek Landslide LiDAR Mapping - 2023 - Airborne Coastal Observatory</a></td>
      <td>2024-10-09</td>
      <td>2026-05-22</td>
      <td></td>
    </tr>
    <tr>
      <th>190</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_33a367c1-2706-4301-af99-4455fbe189a0'>Cryosphere Snow Surveys Southwest British Columbia - Airborne Coastal Observatory</a></td>
      <td>2024-10-09</td>
      <td>2026-12-10</td>
      <td><a title='6a28454e-107a-4059-9b7d-e43bf8ee693b' href='../records/6a28454e-107a-4059-9b7d-e43bf8ee693b'>2</a></td>
    </tr>
    <tr>
      <th>191</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3efdccb0-08ef-4e90-ac91-72969f94a99a'>Bute Inlet Geohazard - Topography Surveys - 2023 - Hakai Airborne Coastal Observatory</a></td>
      <td>2024-10-09</td>
      <td>2026-12-10</td>
      <td><a title='f1aee211-bfab-46fd-b650-c5cacb782f40' href='../records/f1aee211-bfab-46fd-b650-c5cacb782f40'>2</a></td>
    </tr>
    <tr>
      <th>192</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_43422dc8-2573-4f60-bf87-df447d57ab7a'>USGS Glacier Mapping - 2023 - Hakai Airborne Coastal Observatory</a></td>
      <td>2024-10-09</td>
      <td>2026-12-10</td>
      <td><a title='78efda1b-9688-4bcf-b16e-7167c17c0bcb' href='../records/78efda1b-9688-4bcf-b16e-7167c17c0bcb'>3</a></td>
    </tr>
    <tr>
      <th>187</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_355467ad-104d-40a6-b06e-52a67bfe247e'>Water column CO2 system measurements from January 2016 to December 2023 from Hakai Institute oceanographic station QU39 in northern Strait of Georgia, British Columbia, Canada</a></td>
      <td>2024-10-08</td>
      <td>2024-10-09</td>
      <td></td>
    </tr>
    <tr>
      <th>186</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_52797e17-c0ed-46a4-9dcd-e34f801c6205'>Fucus Dynamics - Point Intercept Surveys - BC Central Coast</a></td>
      <td>2024-09-03</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>185</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_67e89414-a93f-496d-9766-9311f0d3954e'>Motile Invertebrate Surveys - BC Central Coast</a></td>
      <td>2024-08-30</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>184</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f67c0c58-3225-4dac-9264-1e76f07c9374'>Data for the paper "Phylogenomic position of eupelagonemids, abundant, and diverse deep-ocean heterotrophs"</a></td>
      <td>2024-08-02</td>
      <td>2024-08-02</td>
      <td></td>
    </tr>
    <tr>
      <th>183</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6652a7a9-d27f-4cbe-ac04-435c238e991d'>Water Level Time Series, Choke Pass, Central Coast, BC, Canada (Provisional)</a></td>
      <td>2024-07-18</td>
      <td>2026-07-07</td>
      <td></td>
    </tr>
    <tr>
      <th>182</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6143028b-028d-46c7-a67d-f3a513435e63'>Water Property Measurements from Conductivity-Temperature-Depth Profilers, BC, Canada (Provisional)</a></td>
      <td>2024-07-17</td>
      <td>2026-09-28</td>
      <td></td>
    </tr>
    <tr>
      <th>180</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1755dc37-8d33-4158-8041-c22536fd5771'>Bulk and Size-Fractionated Chlorophyll and Phaeopigment Concentrations Collected by Niskin Bottle, BC, Canada (Provisional)</a></td>
      <td>2024-07-12</td>
      <td>2026-10-29</td>
      <td></td>
    </tr>
    <tr>
      <th>181</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d55021c3-a142-4e14-8208-36c9826c1893'>Bulk and Size-Fractionated Chlorophyll and Phaeopigment Concentrations Collected by Niskin Bottle, BC, Canada (Research)</a></td>
      <td>2024-07-12</td>
      <td>2026-10-29</td>
      <td><a title='8882a149-fabd-4ecd-98d3-68a2a88aee38' href='../records/8882a149-fabd-4ecd-98d3-68a2a88aee38'>2</a></td>
    </tr>
    <tr>
      <th>179</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_59b33373-ae4a-4719-a3df-0e36a08187d8'>Seagrass Site-Level Production on BC Central Coast</a></td>
      <td>2024-03-22</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>178</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b8483c9e-81e6-4e1a-b09f-2d66f8fee9a2'>Spatial extent of surface canopy kelp (Nereocystis luetkeana) derived from fixed-wing surveys (2023), Denman Island to south Quadra Island, British Columbia, Canada</a></td>
      <td>2024-03-15</td>
      <td>2026-06-23</td>
      <td><a title='abb0b617-3a3e-43ec-b62e-e2918bfc10aa' href='../records/abb0b617-3a3e-43ec-b62e-e2918bfc10aa'>2</a></td>
    </tr>
    <tr>
      <th>176</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_2d693456-7e65-46be-95d7-6bb697320017'>Water Level and Weather Station Time Series, Pruth Bay, Kwakshua Channel, Central Coast, BC, Canada (Provisional)</a></td>
      <td>2024-03-14</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>177</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c24f23f0-8d16-4bfd-835a-5475f1ecd8e8'>Extent of Canopy-Forming Kelps, Derived from World View-2, Central Coast, British Columbia</a></td>
      <td>2024-03-14</td>
      <td>2026-12-10</td>
      <td><a title='b0e815da-1b17-404d-8bf6-0bdb4a22d170' href='../records/b0e815da-1b17-404d-8bf6-0bdb4a22d170'>2</a></td>
    </tr>
    <tr>
      <th>175</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6f6560e7-7497-4685-9df2-51c66080b7c9'>Genetic Stock Identification of Juvenile Sockeye Salmon Captured in the Discovery Islands and Johnstone Strait BC, Canada</a></td>
      <td>2024-01-18</td>
      <td>2024-06-27</td>
      <td><a title='582c6ff0-029e-44ba-8ba1-d3f2f39f2005' href='../records/582c6ff0-029e-44ba-8ba1-d3f2f39f2005'>1</a></td>
    </tr>
    <tr>
      <th>174</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3e90a567-cdd7-41f3-8157-0e7be76eefb8'>Nuchatlaht Survey - Hakai Airborne Coastal Observatory Imagery and Topography Data - Nootka Island British Columbia - 2023</a></td>
      <td>2024-01-08</td>
      <td>2026-12-10</td>
      <td><a title='432b05ce-8904-4094-94bf-b97fb6636e41' href='../records/432b05ce-8904-4094-94bf-b97fb6636e41'>2</a></td>
    </tr>
    <tr>
      <th>173</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6c449900-c726-4e9a-b241-707711e253a7'>Hakai Institute Juvenile Salmon Program Time Series</a></td>
      <td>2023-11-03</td>
      <td>2026-06-15</td>
      <td></td>
    </tr>
    <tr>
      <th>172</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c074bff6-408b-443a-bdaf-4713f0eadb95'>Mapping Canopy-Forming Kelps in the Northeast Pacific: A Guidebook for Decision-Makers and Practitioners</a></td>
      <td>2023-09-29</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>171</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b63374a9-2288-4512-9820-5d1b44d2b502'>Spatial extent of eelgrass (Zostera marina) meadows from monitoring sites within Gwaii Haanas (2016, 2017, 2018) mapped using remote piloted aerial systems</a></td>
      <td>2023-09-19</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>170</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_86343dd1-28d0-4d02-8eaf-402d51a7fef7'>Vertical Water Properties Profiles (CTD) from the Hakai Institute Juvenile Salmon Program (Provisional)</a></td>
      <td>2023-08-29</td>
      <td>2026-09-28</td>
      <td><a title='acd6c43f-6cbd-43c8-9bff-7d9ae6630295' href='../records/acd6c43f-6cbd-43c8-9bff-7d9ae6630295'>1</a></td>
    </tr>
    <tr>
      <th>169</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_16ae186b-9d99-42cf-b18d-09f9bb0501d7'>Dataset for article: 'Migration timing affects the foraging ecology of Fraser River sockeye salmon stocks in coastal waters of British Columbia, Canada'</a></td>
      <td>2023-08-08</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>168</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_60f653ae-a3fd-484d-807c-3d7e4a0712cb'>Biodiversity Surveys of the Gwaxdlala/Nalaxdlala Indigenous Protected and Conserved Area (IPCA) in Knight Inlet, British Columbia</a></td>
      <td>2023-04-24</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>166</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_24f1c230-6c37-470c-907d-25b9b022f5c2'>Differential infestation of juvenile Pacific salmon by parasitic sea lice in British Columbia, Canada</a></td>
      <td>2023-03-13</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>167</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_476204a7-0714-4755-953d-61fa3c5df497'>Hakai Institute Nutrients (Dosser et al., 2021)</a></td>
      <td>2023-03-13</td>
      <td>2026-06-05</td>
      <td></td>
    </tr>
    <tr>
      <th>164</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_12f951d4-4155-4c05-969d-a7158412f579'>Avian and paired Vegetation data from 100 Islands Project (BC Central Coast) Hakai Institute - 2015-2017</a></td>
      <td>2023-03-03</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>165</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_251aef08-4017-4493-b9d8-c4583913b511'>Remotely-Piloted Aerial Systems Imagery, Terrain Data, and Derivates - 100 Islands Project, Central Coast, BC, Canada</a></td>
      <td>2023-03-03</td>
      <td>2026-12-10</td>
      <td><a title='3a8b11a2-5deb-469e-824b-32ab0eb5c2ca' href='../records/3a8b11a2-5deb-469e-824b-32ab0eb5c2ca'>2</a></td>
    </tr>
    <tr>
      <th>163</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4a09d56b-b120-46c8-9263-ae3c42a02e9b'>High-resolution time series of surface seawater CO2 content from the OceansAlaska Shellfish Hatchery in Ketchikan, Alaska, USA</a></td>
      <td>2023-01-24</td>
      <td>2026-06-17</td>
      <td></td>
    </tr>
    <tr>
      <th>161</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_160803d3-8019-4a73-9191-5f75f0ec21be'>Mount Robson BC Parks Survey - 2022 - Hakai Airborne Coastal Observatory</a></td>
      <td>2023-01-23</td>
      <td>2026-12-10</td>
      <td><a title='550e7acb-0e3f-461f-bd47-8b6ced16bf43' href='../records/550e7acb-0e3f-461f-bd47-8b6ced16bf43'>2</a></td>
    </tr>
    <tr>
      <th>162</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e2baa28d-c063-4354-ae1f-2abdb8397d8f'>Gordon River Archaeology - 2022 - Hakai Airborne Coastal Observatory</a></td>
      <td>2023-01-23</td>
      <td>2026-12-10</td>
      <td><a title='a4e3915d-207e-493d-97ff-c1e6ad6f0ce7' href='../records/a4e3915d-207e-493d-97ff-c1e6ad6f0ce7'>2</a></td>
    </tr>
    <tr>
      <th>156</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0295e3a3-11b5-494d-ac60-ed4b95a15fad'>Fraser River - BCSRIF Landslide Mapping – 2022 – Hakai Airborne Coastal Observatory</a></td>
      <td>2023-01-18</td>
      <td>2026-12-10</td>
      <td><a title='10f825fb-14a9-4b35-b1d9-6f759b188f9a' href='../records/10f825fb-14a9-4b35-b1d9-6f759b188f9a'>2</a></td>
    </tr>
    <tr>
      <th>157</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_412ae9da-7e81-4a33-90c8-ed142f36307e'>Ecstall Slide - 2022 - Hakai Airborne Coastal Observatory</a></td>
      <td>2023-01-18</td>
      <td>2026-12-10</td>
      <td><a title='074ffcad-2e2f-496c-9378-dec5289d4336' href='../records/074ffcad-2e2f-496c-9378-dec5289d4336'>2</a></td>
    </tr>
    <tr>
      <th>158</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_532c06ad-0b55-4e86-9088-cec970a0a8e1'>Snow Mapping LiDAR Survey - 2022 - Hakai Airborne Coastal Observatory</a></td>
      <td>2023-01-18</td>
      <td>2026-07-10</td>
      <td></td>
    </tr>
    <tr>
      <th>159</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8c39138f-8f01-4948-a3de-864044686c55'>Elliot Creek Landslide – 2022 – Hakai Airborne Coastal Observatory</a></td>
      <td>2023-01-18</td>
      <td>2026-12-10</td>
      <td><a title='f1f4ee29-1d0d-49f9-9a5b-64768f24a6ff' href='../records/f1f4ee29-1d0d-49f9-9a5b-64768f24a6ff'>2</a></td>
    </tr>
    <tr>
      <th>160</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_bdb9229b-f594-40df-994e-e52e8a678165'>Broken Group Imagery and LiDAR - 2018 - Airborne Coastal Observatory</a></td>
      <td>2023-01-18</td>
      <td>2026-12-10</td>
      <td><a title='eb02906a-9645-4486-ba14-46d71c581352' href='../records/eb02906a-9645-4486-ba14-46d71c581352'>2</a></td>
    </tr>
    <tr>
      <th>154</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6dc431f0-3ca4-4c48-992c-df82d6f8521c'>Cryosphere - Glaciers and Icefields - 2020 - Airborne Coastal Observatory - British Columbia - Canada</a></td>
      <td>2023-01-17</td>
      <td>2026-12-10</td>
      <td><a title='b276330c-4ee9-476a-979a-cebe52d51db6' href='../records/b276330c-4ee9-476a-979a-cebe52d51db6'>2</a></td>
    </tr>
    <tr>
      <th>155</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e8d36f54-4955-463c-94e5-f0030c3230f3'>Ancestral sea gardens supported human settlements for at least 3800 years on the Northwest Coast of North America</a></td>
      <td>2023-01-17</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>153</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d049351d-b806-461f-85fb-451f100fd7d6'>Seawater Carbon Dioxide (CO2) Content from the Burke-o-Lator pCO2/TCO2 analyzer located at Sitka Harbor, Sitka, Alaska, USA (Research)</a></td>
      <td>2022-12-01</td>
      <td>2026-06-30</td>
      <td></td>
    </tr>
    <tr>
      <th>151</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0fbdb22e-d039-46a8-95e3-0bbf4f55d972'>Glacier and Ice Field Mapping - 2021 - Airborne Coastal Observatory</a></td>
      <td>2022-11-25</td>
      <td>2025-05-06</td>
      <td></td>
    </tr>
    <tr>
      <th>152</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e2c7a84f-a33b-4713-9b7f-a9ed57efc5c3'>Namu British Columbia - 2021 - Hakai Institute - Airborne Coastal Observatory</a></td>
      <td>2022-11-25</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>149</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8e99157a-8daf-4e68-92ae-9d22cfd46ce7'>Elliot Creek – Homathko Estuary Mapping - 2021 - Airborne Coastal Observatory</a></td>
      <td>2022-11-24</td>
      <td>2026-12-10</td>
      <td><a title='36e9e6ae-a407-456e-8fe2-a3a78b246bf7' href='../records/36e9e6ae-a407-456e-8fe2-a3a78b246bf7'>2</a></td>
    </tr>
    <tr>
      <th>150</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f952a904-f9f7-4876-b518-c98b1fd96f7e'>Snow Mapping Coastal British Columbia - 2021 - Airborne Coastal Observatory</a></td>
      <td>2022-11-24</td>
      <td>2026-06-29</td>
      <td></td>
    </tr>
    <tr>
      <th>145</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_93a9bb9a-b54e-4623-9e0e-93d8b7d0020b'>Surfgrass Community Structure - Length & Density - BC Central Coast</a></td>
      <td>2022-10-08</td>
      <td>2026-12-10</td>
      <td><a title='f51d96b5-1827-4aab-b1ce-575faff1fd03' href='../records/f51d96b5-1827-4aab-b1ce-575faff1fd03'>1</a></td>
    </tr>
    <tr>
      <th>146</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c89e35df-8a16-4efc-ae29-15f4e3da8a55'>Surfgrass Communities - Motile Invertebrate Surveys - BC Central Coast</a></td>
      <td>2022-10-08</td>
      <td>2026-12-10</td>
      <td><a title='6ce6e697-d539-41b1-9771-b5e859a6ff50' href='../records/6ce6e697-d539-41b1-9771-b5e859a6ff50'>1</a></td>
    </tr>
    <tr>
      <th>147</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_cec3dcef-8dba-4d91-aee6-b60ce416497c'>Mussel Dynamics - Point Intercepts - BC Central Coast</a></td>
      <td>2022-10-08</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>148</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d683512f-5e47-4b1d-baac-c653fb761806'>Mussel Dynamics - Length & Bed Depth - BC Central Coast</a></td>
      <td>2022-10-08</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>144</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c1b9801b-742b-41b6-a69b-5e7ae6f09bce'>Cryosphere LiDAR Mapping - 2020 - Airborne Coastal Observatory -British Columbia - Canada</a></td>
      <td>2022-09-01</td>
      <td>2026-12-10</td>
      <td><a title='d3c4dde5-38b2-480d-a4e7-228bde9eb537' href='../records/d3c4dde5-38b2-480d-a4e7-228bde9eb537'>2</a></td>
    </tr>
    <tr>
      <th>143</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_71447a55-3eca-41b1-87ff-b8ef69314c4d'>100 Islands Research Program Terrestrial Vegetation Data - BC Central Coast - 2015, 2016, 2017</a></td>
      <td>2022-08-31</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>142</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_44dbd3c8-93bf-4e2f-9532-cbaebcf4a2be'>Adjusted Koeye River stage and temperature from 2013 to 2021</a></td>
      <td>2022-07-08</td>
      <td>2026-05-14</td>
      <td></td>
    </tr>
    <tr>
      <th>141</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5eda02a9-36b6-4875-91c9-989e9e06c5ad'>Island Food Web Study - Central Coast Islands (100 Islands Project) - April to July 2015, 2016, & 2017</a></td>
      <td>2022-05-05</td>
      <td>2026-09-09</td>
      <td></td>
    </tr>
    <tr>
      <th>140</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_41770c7d-27ea-4593-ba55-040bdc5b99f0'>Oceanographic Mooring Time Series, Rivers Inlet, BC, Canada (Research)</a></td>
      <td>2022-04-11</td>
      <td>2026-06-26</td>
      <td><a title='4a9b4584-a5ef-4baf-9d4a-bacf8e6a5d1d' href='../records/4a9b4584-a5ef-4baf-9d4a-bacf8e6a5d1d'>1</a></td>
    </tr>
    <tr>
      <th>138</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8c981d76-5fea-44af-904f-58b159838b0a'>Stream Event Sampling - Calvert Island</a></td>
      <td>2022-03-30</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>139</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_de9b2a6d-9ba0-4384-9adf-22abc0eb061f'>Stream Event Sampling - Calvert Island - 2015-2018</a></td>
      <td>2022-03-30</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>117</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0e446321-34f3-4d5a-8c7d-79c89eb76373'>Stream temperature time-series – Calvert Island – 2013 - 2019</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>116</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0e4f324c-6498-4c89-9e19-f2f9f474a1df'>LiDAR-derived Drainage Network for Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>118</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_184b2f81-d87f-4615-a026-15b87930d15c'>Aquatic carbon flux data package for Oliver et al. 2017</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>119</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_23bc8c35-2e4e-4382-9296-a52d5ea49889'>Discharge Time Series (2013-2017) – Calvert Island</a></td>
      <td>2022-03-29</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>121</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_25674e9b-1d49-4270-b917-cfe6cdc30f95'>Watersheds of the northern Pacific coastal temperate rainforest margin</a></td>
      <td>2022-03-29</td>
      <td>2026-06-03</td>
      <td></td>
    </tr>
    <tr>
      <th>120</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_26443ab2-964f-4031-a53b-f132434573e8'>Ecosystem Comparison Plots - Calvert Island</a></td>
      <td>2022-03-29</td>
      <td>2026-12-10</td>
      <td><a title='d8754c99-a540-4085-8c66-d9447da5f6e9' href='../records/d8754c99-a540-4085-8c66-d9447da5f6e9'>2</a></td>
    </tr>
    <tr>
      <th>122</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_395aa495-de81-4947-b1c5-2c98172a6def'>High-resolution hydrometeorological data from seven small coastal watersheds, British Columbia, Canada, 2013-2019</a></td>
      <td>2022-03-29</td>
      <td>2026-06-30</td>
      <td></td>
    </tr>
    <tr>
      <th>123</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4c80a391-e74a-48cf-87ae-67632e485725'>Lidar Derived Canopy Height Model - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-29</td>
      <td>2026-12-10</td>
      <td><a title='a7a3cb32-66ff-4dcb-b05a-2c71511bd115' href='../records/a7a3cb32-66ff-4dcb-b05a-2c71511bd115'>2</a></td>
    </tr>
    <tr>
      <th>124</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5b0b2db4-21d7-48b8-9616-255ba2267868'>Biogeochemical Sampling of Streams in the Kwakshua Watersheds of Calvert and Hecate Islands, BC: 2013-2019</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>125</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6844547c-708e-437b-aef7-157b4d9d9bcb'>Nutrient and dissolved organic carbon in fresh and marine waters of Kwakshua Channel, British Columbia, Canada</a></td>
      <td>2022-03-29</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>126</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_74f47ab6-a1ca-4aef-9115-cf2baaf87bef'>Dissolved and particulate organic carbon chemistry for freshwater and marine stations from 2014 through 2016 on Calvert and Hecate Islands, British Columbia, Canada</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>127</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_765d00bb-beec-486c-bd00-e27f972b7324'>Microbial activity and carbon fluxes in rainforest soil – Tsunami Hill, Calvert Island – June 2015 - April 2016</a></td>
      <td>2022-03-29</td>
      <td>2026-06-04</td>
      <td></td>
    </tr>
    <tr>
      <th>128</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7de2d85e-202e-4e4a-953e-539f9d18e8c7'>Uncertainty analysis of stage-discharge rating curves for seven rivers at Calvert Island (2013-2015)</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>129</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_9201118a-b0c4-470f-a76f-396bacc5e93e'>Particulate organic matter composition for freshwater and marine stations from 2015 through 2018 on the Central Coast, British Columbia, Canada</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>130</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_97684a5c-9b70-4d8c-854b-9de895d3d71e'>Baseline Limnology of Lakes in the Kwakshua Watersheds of Calvert and Hecate Islands, BC. 2016-2019</a></td>
      <td>2022-03-29</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>131</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_9e61819e-8385-41d2-a5c5-0e2f37c522ef'>LiDAR-based Ecosystem Classification for Calvert Island</a></td>
      <td>2022-03-29</td>
      <td>2026-07-28</td>
      <td></td>
    </tr>
    <tr>
      <th>132</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a242acd4-e3c7-46e0-8f43-f428fb824018'>Stage-Discharge Time Series - Calvert Island - Archived</a></td>
      <td>2022-03-29</td>
      <td>2026-06-15</td>
      <td></td>
    </tr>
    <tr>
      <th>133</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b52d5602-f81d-4565-9574-e448e99bc997'>Bathymetry for Six Lakes on Calvert and Hecate Islands - 2016 - British Columbia - Canada</a></td>
      <td>2022-03-29</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>134</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b694a5c5-6a7e-4206-96aa-5b7754323345'>Air temperature and relative humidity time-series – Central Coast and Quadra Island – 2013 - 2019</a></td>
      <td>2022-03-29</td>
      <td>2026-06-05</td>
      <td></td>
    </tr>
    <tr>
      <th>135</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_cb13f042-bf47-4874-86e6-4728aa9380d4'>Groundwater sampling in the Kwakshua Watersheds of Calvert and Hecate Islands, BC (2016-2019)</a></td>
      <td>2022-03-29</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>136</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d05df775-4295-4b9f-b3b3-29fe891d9ed9'>LIDAR Derived Forest Metrics - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-29</td>
      <td>2026-07-07</td>
      <td></td>
    </tr>
    <tr>
      <th>137</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d94882f8-c069-454d-a0ea-96c2b17d789d'>LiDAR Derived Watersheds with Metrics - Calvert Island</a></td>
      <td>2022-03-29</td>
      <td>2026-07-03</td>
      <td></td>
    </tr>
    <tr>
      <th>112</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5033d8e4-7b58-45b5-86e6-e98e14d1d6b9'>Observed stream flow from seven small coastal watersheds in British Columbia, Canada, Sept 2013 - Sept 2019</a></td>
      <td>2022-03-25</td>
      <td>2026-06-03</td>
      <td><a title='8c6f32be-1f60-4fcb-bf8b-a63cbac302f7' href='../records/8c6f32be-1f60-4fcb-bf8b-a63cbac302f7'>1</a></td>
    </tr>
    <tr>
      <th>114</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ed3c5cb4-e6b0-4c8a-808e-3583a9a6cfde'>Observed stream flow from seven small coastal watersheds in British Columbia, Canada, Sept 2013 – April 2019</a></td>
      <td>2022-03-25</td>
      <td>2026-06-15</td>
      <td><a title='67871f51-9f69-44f6-9206-747e4d2a1553' href='../records/67871f51-9f69-44f6-9206-747e4d2a1553'>1</a></td>
    </tr>
    <tr>
      <th>113</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ef59cc12-5031-4c65-b379-7ca03ad76d34'>Precipitation time-series – Central Coast and Quadra Island – 2013 - 2019 Version 1.0</a></td>
      <td>2022-03-25</td>
      <td>2024-07-24</td>
      <td></td>
    </tr>
    <tr>
      <th>115</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ff68a559-3de8-4ad0-9367-79697d7cc897'>Dissolved organic carbon fluxes of seven watersheds in a bog forest ecosystem at Calvert Island, British Columbia, Canada</a></td>
      <td>2022-03-25</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>106</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_06ddfa63-2611-46a5-8d63-c1b576e85bcb'>Imagery and Elevation Models for Monitoring Invertebrates at Intertidal Sites - 2017 - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-15</td>
      <td>2026-12-10</td>
      <td><a title='fa913b04-1c29-4449-a78a-466f6b4fb110' href='../records/fa913b04-1c29-4449-a78a-466f6b4fb110'>2</a></td>
    </tr>
    <tr>
      <th>107</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_40d86401-0e95-4ff3-b1c7-25e4e9138157'>Bamfield Region UAV Imagery and Surface Model Data</a></td>
      <td>2022-03-15</td>
      <td>2026-12-10</td>
      <td><a title='abd11340-660f-48b0-8bf0-9ccb142f513d' href='../records/abd11340-660f-48b0-8bf0-9ccb142f513d'>2</a></td>
    </tr>
    <tr>
      <th>108</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_582909b1-c87d-4c5a-8594-5f44726f43a4'>Hakai RPAS (Drone) Operations and Methods</a></td>
      <td>2022-03-15</td>
      <td>2026-12-10</td>
      <td><a title='75a7ec78-6f48-41f3-92c4-9b734206d6af' href='../records/75a7ec78-6f48-41f3-92c4-9b734206d6af'>2</a></td>
    </tr>
    <tr>
      <th>109</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8010e86f-5dd9-421d-8e22-668664191205'>UAV Imagery - Coastal British Columbia - 2015</a></td>
      <td>2022-03-15</td>
      <td>2026-12-10</td>
      <td><a title='151f5813-8d7c-4042-8b7a-a878c814145e' href='../records/151f5813-8d7c-4042-8b7a-a878c814145e'>2</a></td>
    </tr>
    <tr>
      <th>110</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_9efdd14d-9fb9-4f0e-9414-d890b4e18055'>Hunter Island UAV Survey - June 2016 - British Columbia - Canada</a></td>
      <td>2022-03-15</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>111</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c688f31b-f82c-48f1-a707-5025c37a9b5c'>UAV Imagery - 2016 - Coastal British Columbia - Canada</a></td>
      <td>2022-03-15</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>95</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0c8692f0-a103-4681-9247-9bb69c6e222e'>Kelp Canopy Extent - 2015 - NW Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>96</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_14bf37c7-5eb6-4194-a992-c039fd7fb38b'>Hunter Island Hauyat Village Site Elevation Point Data - British Columbia - Canada</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='69268e35-08ac-4e6d-b489-4bb72ac117b1' href='../records/69268e35-08ac-4e6d-b489-4bb72ac117b1'>2</a></td>
    </tr>
    <tr>
      <th>97</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4034f474-4d52-4a9e-9650-f3c6bd5011e0'>Kelp Canopy Extent 2006 - NW Calvert Island</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>99</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4fac74c8-f58c-46b0-87dc-ab70ce756880'>Discovery Islands LiDAR Dataset&nbsp;&nbsp;- 2014 - British Columbia - Canada</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='57770468-42a9-4654-bf7d-7672939ed002' href='../records/57770468-42a9-4654-bf7d-7672939ed002'>4</a></td>
    </tr>
    <tr>
      <th>98</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_51171738-7556-48f1-8757-658d99fa25dd'>Eelgrass Extent 2014 - Central Coast</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='017ab2c4-70ea-484a-ae6c-7d441d2ba19d' href='../records/017ab2c4-70ea-484a-ae6c-7d441d2ba19d'>2</a></td>
    </tr>
    <tr>
      <th>100</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7de69ca8-b3f3-4761-b441-dfc9e63b1fbc'>Rocky Intertidal RPAS Mapping Project - BC Central Coast - Canada</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='70f29525-f17b-4bc7-ae7f-d1e7205ba16c' href='../records/70f29525-f17b-4bc7-ae7f-d1e7205ba16c'>2</a></td>
    </tr>
    <tr>
      <th>101</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7e0f0bbc-507a-4ca0-bafc-1cc3e56db028'>Hakai physical plan and utility lines – Calvert Island Field Station - 2006</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='b3e5b67d-2425-4a4f-80b0-d1076df5492a' href='../records/b3e5b67d-2425-4a4f-80b0-d1076df5492a'>2</a></td>
    </tr>
    <tr>
      <th>102</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_abb8e676-dfcf-4eb5-bc39-4e7887fad163'>Geomorphology - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='9001166d-e7eb-410f-92d6-17df0593cb2e' href='../records/9001166d-e7eb-410f-92d6-17df0593cb2e'>2</a></td>
    </tr>
    <tr>
      <th>103</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_bef293d6-8721-4214-b8f5-03b5ffb28e1c'>Jellyfish Monitoring UAV Imagery - Pruth Bay - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='f9ff815c-c57a-4750-8f80-25f5e145c8c0' href='../records/f9ff815c-c57a-4750-8f80-25f5e145c8c0'>2</a></td>
    </tr>
    <tr>
      <th>104</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e66d7bf7-6ba1-44ed-8ee5-2561fca92164'>Kelp Canopy Extent - 2014 - NW Calvert Island</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>105</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ea4e84d5-c89c-4611-9594-449e468bd76c'>Trails - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-03-11</td>
      <td>2026-12-10</td>
      <td><a title='e1baeb3c-b764-434c-b0eb-7cb43fe5ef7a' href='../records/e1baeb3c-b764-434c-b0eb-7cb43fe5ef7a'>2</a></td>
    </tr>
    <tr>
      <th>94</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_82a543b1-686c-45c9-a03d-4f93e0ab8e8a'>Big Bar Slide - 2020 - Airborne Coastal Observatory Data</a></td>
      <td>2022-03-08</td>
      <td>2026-06-10</td>
      <td></td>
    </tr>
    <tr>
      <th>86</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1b517e6f-4f0a-4577-b7c2-c37f95d5b413'>Field Station Structures - Calvert Island</a></td>
      <td>2022-03-03</td>
      <td>2026-12-10</td>
      <td><a title='7ed2118f-ecaa-41e4-aa81-911ffa47bf34' href='../records/7ed2118f-ecaa-41e4-aa81-911ffa47bf34'>2</a></td>
    </tr>
    <tr>
      <th>87</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4be1cc5e-8846-4fba-bd94-16ca933faab8'>Hyperspectral Imagery - Calvert Island - 2012</a></td>
      <td>2022-03-03</td>
      <td>2026-05-25</td>
      <td></td>
    </tr>
    <tr>
      <th>88</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7381aff7-a4fe-4309-81f1-8eebe183b4d8'>Summer sea wrack spatial data; Central Coast, British Columbia, Canada (2015 - 2017)</a></td>
      <td>2022-03-03</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>89</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_82a3f5ec-95c5-4aeb-a0c0-bf168c985676'>Time-lapse Camera Imagery of Calvert Island Beaches (2012-Present)</a></td>
      <td>2022-03-03</td>
      <td>2026-12-10</td>
      <td><a title='362130df-bc83-48b7-80f9-ad11ad6a91c9' href='../records/362130df-bc83-48b7-80f9-ad11ad6a91c9'>2</a></td>
    </tr>
    <tr>
      <th>90</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c5bf06e7-29f9-404a-a454-36a5d67b2e69'>Hakai Topographic Basemap</a></td>
      <td>2022-03-03</td>
      <td>2026-12-10</td>
      <td><a title='0ca539a4-217f-43ff-947e-5679dd8d64dd' href='../records/0ca539a4-217f-43ff-947e-5679dd8d64dd'>2</a></td>
    </tr>
    <tr>
      <th>91</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d61f51c3-7614-465f-bf27-c78986ca07c3'>McMullin Group Kelp Extent - Based on UAS Imagery - 2017</a></td>
      <td>2022-03-03</td>
      <td>2026-12-10</td>
      <td><a title='22951dd4-a9f7-4f2a-b11d-d50e184dc223' href='../records/22951dd4-a9f7-4f2a-b11d-d50e184dc223'>2</a></td>
    </tr>
    <tr>
      <th>92</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e2d3d616-9ee2-451f-8584-14801b4c6fd0'>Bathymetric Survey - Northwest Calvert Island</a></td>
      <td>2022-03-03</td>
      <td>2026-12-10</td>
      <td><a title='e1c64faf-88ac-4d28-8144-fad156971b4e' href='../records/e1c64faf-88ac-4d28-8144-fad156971b4e'>2</a></td>
    </tr>
    <tr>
      <th>93</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_fe20660b-ef3d-4f6b-90f8-5936d9c96cb5'>20m Digital Elevation Model - Calvert Island</a></td>
      <td>2022-03-03</td>
      <td>2026-12-10</td>
      <td><a title='fd4f6cd0-c6aa-4061-8caa-0ccade085615' href='../records/fd4f6cd0-c6aa-4061-8caa-0ccade085615'>2</a></td>
    </tr>
    <tr>
      <th>81</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_27ba6c11-2421-4e85-bc11-1c1083514ed9'>Owikeno Lake Bathymetric Survey</a></td>
      <td>2022-03-02</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>82</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_2a92ca16-f5c6-4362-acea-6bb5117b8d65'>Google Earth Engine Kelp Tool - Central Coast Output</a></td>
      <td>2022-03-02</td>
      <td>2026-12-10</td>
      <td><a title='571ef4fa-eda3-4e67-baae-2e9b5e598f56' href='../records/571ef4fa-eda3-4e67-baae-2e9b5e598f56'>2</a></td>
    </tr>
    <tr>
      <th>83</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5c13b300-e172-4010-a6d8-7586b68a3a96'>Kelp extent for the McNaughton Group Islands (2017), Manley Island (2017), and Serpent Group Islands (2016), British Columbia, Canada</a></td>
      <td>2022-03-02</td>
      <td>2026-12-10</td>
      <td><a title='c8f6fd7c-7c63-440b-b69a-bd0df3abfd26' href='../records/c8f6fd7c-7c63-440b-b69a-bd0df3abfd26'>2</a></td>
    </tr>
    <tr>
      <th>85</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6ae1b131-d903-44ca-92a9-64cf6487ddc2'>Geology - Calvert Island</a></td>
      <td>2022-03-02</td>
      <td>2026-12-10</td>
      <td><a title='6b93216b-4bbe-4204-a2c3-551a667d00fd' href='../records/6b93216b-4bbe-4204-a2c3-551a667d00fd'>2</a></td>
    </tr>
    <tr>
      <th>84</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_94cdfcba-bbd4-4053-8976-75de69460c14'>Sea wrack wet to dry biomass calibrations for macroalgae of the Central Coast of British Columbia - 2018</a></td>
      <td>2022-03-02</td>
      <td>2026-12-10</td>
      <td><a title='52048599-9a0c-4d33-861f-26eaedc86bd5' href='../records/52048599-9a0c-4d33-861f-26eaedc86bd5'>2</a></td>
    </tr>
    <tr>
      <th>72</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0ebfdd89-61d6-453c-870a-83167617b26a'>Glacier and Icefield Mapping - British Columbia - 2019 - Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-06-09</td>
      <td></td>
    </tr>
    <tr>
      <th>71</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0f524f76-a88b-4e0a-9c3c-ee83114c3679'>Gitanyow Archaeology, Cranberry Junction - 2020 - Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-06-15</td>
      <td></td>
    </tr>
    <tr>
      <th>73</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_62de21ed-90fb-422a-9c55-29c513a00f95'>Kilbella River Estuary LiDAR Survey - 2019 - Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-06-30</td>
      <td></td>
    </tr>
    <tr>
      <th>74</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_95bee6a0-ae38-4427-b5b2-5cc5835df70d'>North Vancouver Island Survey - 2019 - Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>75</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a60a0468-3f56-4f22-abd4-5268fcfb9744'>Owikeno Basin LiDAR Survey - 2019 - Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-06-29</td>
      <td></td>
    </tr>
    <tr>
      <th>76</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_bb59cb9e-887a-40a3-b41a-f4a5b2263ce6'>Fountain Valley LiDAR Data - 2019 & 2020 - Hakai Airborne Coastal Observatory - British Columbia - Canada</a></td>
      <td>2022-03-01</td>
      <td>2026-06-16</td>
      <td></td>
    </tr>
    <tr>
      <th>77</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c3958106-fc49-44bd-8227-bfc3e8bcb58c'>Moore Island Archaeology Survey - 2019 - Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-06-10</td>
      <td></td>
    </tr>
    <tr>
      <th>78</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c3eff62f-bcee-4faa-a7e1-7b9380d94e74'>Ancient Forest Wetlands, BC - Upper Fraser River - 2019 - Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-12-10</td>
      <td><a title='a8d40002-d393-40da-882c-73c0ad8ca7e6' href='../records/a8d40002-d393-40da-882c-73c0ad8ca7e6'>2</a></td>
    </tr>
    <tr>
      <th>79</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d2e83e40-9e95-4a47-a899-b37c744be3ab'>Fin Island & K'yel - 2020 - Airborne Coastal Observatory Data</a></td>
      <td>2022-03-01</td>
      <td>2026-06-09</td>
      <td></td>
    </tr>
    <tr>
      <th>80</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e0c768fc-5c37-455f-b2a3-604f766f4148'>Nanwakolas Watershed Surveys - Knight Inlet - 2019 - Hakai Airborne Coastal Observatory</a></td>
      <td>2022-03-01</td>
      <td>2026-06-08</td>
      <td></td>
    </tr>
    <tr>
      <th>68</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_77a256cd-baf7-434e-9f62-53ba809e48cb'>High-resolution record of 8-m seawater CO2 content entering Fanny Bay Oysters in Baynes Sound, British Columbia, Canada from March 2017 to November 2017</a></td>
      <td>2022-02-04</td>
      <td>2026-06-03</td>
      <td></td>
    </tr>
    <tr>
      <th>69</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_804b5b42-5550-4620-b789-7c2fe9572c03'>Zooplankton - Taxonomy – Northern Strait of Georgia, Discovery Islands, Johnstone Strait, and Queen Charlotte Strait – April to July 2015 and 2016</a></td>
      <td>2022-02-04</td>
      <td>2026-10-29</td>
      <td></td>
    </tr>
    <tr>
      <th>70</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a0263680-f0d5-46d5-85ea-483fa58c74b6'>High-resolution record of sea surface nitrate at Sentry Shoal in the Northern Strait of Georgia, British Columbia, Canada from 2015 to 2017</a></td>
      <td>2022-02-04</td>
      <td>2026-06-12</td>
      <td></td>
    </tr>
    <tr>
      <th>65</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_63765cc6-5730-4a28-9d96-3de38066312f'>High-resolution record of surface seawater CO2 content from April 2016 to November 2017 collected in Hyacinthe Bay, British Columbia, Canada</a></td>
      <td>2022-02-03</td>
      <td>2026-05-14</td>
      <td></td>
    </tr>
    <tr>
      <th>66</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7c47472a-b16c-446c-89d5-eefa23e07922'>High-resolution record of surface seawater CO2 content from November 2017 to June 2018 collected in Hyacinthe Bay, British Columbia, Canada</a></td>
      <td>2022-02-03</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>67</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a72c43e2-5b4d-4d56-89d4-464b4c513710'>Surface water CO2 parameters collected by shellfish growers and partners in the northern Salish Sea from 2016 to 2018</a></td>
      <td>2022-02-03</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>63</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a0ca5d26-b457-4726-97d4-ed0c8dd6cd99'>Seascape connectivity data from a sub-tidal Zostera marina meadow, Choked Passage, Calvert Island, 2015</a></td>
      <td>2022-02-02</td>
      <td>2026-09-09</td>
      <td></td>
    </tr>
    <tr>
      <th>64</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_fd5ada9a-5719-4ca1-89d2-17adb48d1493'>Eelgrass (Z. marina) extent at Gulf Islands National Park Reserve eelgrass monitoring sites (2017, 2018)</a></td>
      <td>2022-02-02</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>60</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_41b0137d-6ac0-407d-a550-dd375475b2b0'>Seafloor Observatory in Hyacinthe Bay, Quadra Island, British Columbia, Canada (Provisional)</a></td>
      <td>2022-02-01</td>
      <td>2026-06-22</td>
      <td></td>
    </tr>
    <tr>
      <th>61</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_87a845e3-e71a-43cc-a75f-ec6a3b812a0e'>Acoustic Doppler Current Profiler Time Series from Fixed Platform on the British Columbia Central Coast (Provisional)</a></td>
      <td>2022-02-01</td>
      <td>2026-09-08</td>
      <td></td>
    </tr>
    <tr>
      <th>62</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e09522d7-24f7-4c0e-afac-6cafd22a54f6'>High-resolution record of CO2 content from October 2013 to December 2018 measured in seawater entering the Alutiiq Pride Shellfish Hatchery in Seward, Alaska, USA</a></td>
      <td>2022-02-01</td>
      <td>2026-06-12</td>
      <td></td>
    </tr>
    <tr>
      <th>45</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_17396d02-88ff-4240-837b-5d3a45e70ea0'>Water column CO2 system measurements collected during the 2016 National Oceanic and Atmospheric Administration West Coast Ocean Acidification survey (NOAA WCOA2016) from California to British Columbia</a></td>
      <td>2022-01-24</td>
      <td>2026-06-12</td>
      <td></td>
    </tr>
    <tr>
      <th>44</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1c9b7bcd-d3cc-4856-9428-df7abb2149f0'>Mobile Invertebrate Rocky Intertidal Surveys - BC Central Coast - 2016-2018</a></td>
      <td>2022-01-24</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>46</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_2738ef2b-0c74-422d-a140-082e5f7b3793'>Surfgrass Communities - Motile Invertebrate Surveys - BC Central Coast - 2018-2019</a></td>
      <td>2022-01-24</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>47</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3d7d93d0-73be-4c1b-af09-307e60a3576d'>Water column carbonate system measurements from the Pacific Salmon Foundation Citizen Science Program stations from July 2016 to October 2017 in the northern Salish Sea, British Columbia, Canada</a></td>
      <td>2022-01-24</td>
      <td>2026-06-15</td>
      <td></td>
    </tr>
    <tr>
      <th>48</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4624baf9-ec39-4538-83fe-1563511b722c'>High-resolution record of surface seawater CO2 content from June 2017 to April 2019 collected in Sitka Harbor, Alaska, USA</a></td>
      <td>2022-01-24</td>
      <td>2026-06-12</td>
      <td></td>
    </tr>
    <tr>
      <th>49</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_48c8f830-f281-4ca1-9a81-ea690e70cb7a'>Water column CO2 system measurements from Hakai Oceanographic station QU39 from January 2016 to December 2017 in northern Salish Sea, British Columbia, Canada</a></td>
      <td>2022-01-24</td>
      <td>2026-06-29</td>
      <td></td>
    </tr>
    <tr>
      <th>51</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6c0697e9-7776-4d36-8219-b21ce72fbcc9'>Surface water CO2 parameters collected by Alaskan citizens around the northern Gulf of Alaska from April 2015 to August 2017. Version 1.0.</a></td>
      <td>2022-01-24</td>
      <td>2026-02-20</td>
      <td></td>
    </tr>
    <tr>
      <th>50</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6d779012-e236-4a03-b11a-a5915f0f4342'>Underway surface seawater and marine boundary layer observations made from the Alaska Marine Highway System M/V Columbia from October 2017 to October 2018</a></td>
      <td>2022-01-24</td>
      <td>2026-05-14</td>
      <td></td>
    </tr>
    <tr>
      <th>52</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_6ebe47c3-6d59-4cb2-a7ba-111698445d8d'>Bald eagles as vectors of marine nutrients – Central Coast Islands (100 Islands study area) – May – July 2017</a></td>
      <td>2022-01-24</td>
      <td>2026-05-25</td>
      <td></td>
    </tr>
    <tr>
      <th>53</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_94ded8f9-4ee7-407d-80eb-bf217ce7d260'>High-resolution record of surface seawater CO2 content from August 2016 to August 2017 collected at the OceansAlaska shellfish hatchery in Ketchikan, Alaska, USA</a></td>
      <td>2022-01-24</td>
      <td>2026-06-03</td>
      <td></td>
    </tr>
    <tr>
      <th>54</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b4cac70e-a6fa-4d77-8fdb-1d3612006bc4'>Pacific Northwest Eelgrass Sediment Carbon Data</a></td>
      <td>2022-01-24</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>55</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_c113d7a8-6a46-46fc-b49c-a4e69afedfbc'>Hakai Institute’s Burke-o-Lator TCO2/pCO2 Analyzer Discrete Sample Analysis Protocols</a></td>
      <td>2022-01-24</td>
      <td>2026-07-17</td>
      <td></td>
    </tr>
    <tr>
      <th>56</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d200376b-7dd8-4778-b3f5-379243bf93b8'>High-resolution record of surface water pH at Sentry Shoal in the Northern Strait of Georgia</a></td>
      <td>2022-01-24</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>57</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_dc50a22a-44c0-478c-aa19-a46343bc764a'>Barnacle Dynamics: Point Intercept Surveys - BC Central Coast - 2019</a></td>
      <td>2022-01-24</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>58</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f00b9c87-190e-4b89-a864-7c012b989e49'>High-resolution record of surface seawater CO2 content from December 2014 to April 2016 collected in Hyacinthe Bay, British Columbia, Canada</a></td>
      <td>2022-01-24</td>
      <td>2026-06-10</td>
      <td></td>
    </tr>
    <tr>
      <th>59</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_fcb4dfb6-606b-4b4b-bdcb-90f3f480fc33'>Data on invasion of Calvert Island by Orthione griffenis</a></td>
      <td>2022-01-24</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>43</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_154e88e6-2300-4ca0-b3f8-ee822d32a9a4'>Seastar & Macroinvertebrate Dynamics - BC Central Coast - 2016-2017</a></td>
      <td>2022-01-22</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>35</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1946cc53-6e11-4428-a2c9-43b34e1dcaa1'>Orthophoto High Compression 0.25m resolution Mosaic - 2012 - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-01-21</td>
      <td>2026-12-10</td>
      <td><a title='773ef9a6-64dd-4734-ba16-566470b0edad' href='../records/773ef9a6-64dd-4734-ba16-566470b0edad'>2</a></td>
    </tr>
    <tr>
      <th>36</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_26a09a27-7f16-4944-b88d-8c3bf2d36f03'>Wind Fetch - BC Central Coast - Canada</a></td>
      <td>2022-01-21</td>
      <td>2026-12-10</td>
      <td><a title='8275a332-8870-4300-8ca8-48b854e7dccf' href='../records/8275a332-8870-4300-8ca8-48b854e7dccf'>2</a></td>
    </tr>
    <tr>
      <th>37</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_33c870b8-3b4c-429d-bc10-99dd4c7f4c7d'>Nearshore elevation and imagery models - Quadra Island Hakai Institute Facility Shoreline - British Columbia - Canada</a></td>
      <td>2022-01-21</td>
      <td>2026-12-10</td>
      <td><a title='b1d18883-a622-4f3c-9892-57564271e009' href='../records/b1d18883-a622-4f3c-9892-57564271e009'>2</a></td>
    </tr>
    <tr>
      <th>38</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_5feb907e-e63e-4172-94ae-831fbe92aee5'>25m Digital Elevation Model - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-01-21</td>
      <td>2026-06-22</td>
      <td><a title='8a7cd5ea-e167-419e-a5c3-919acafe8455' href='../records/8a7cd5ea-e167-419e-a5c3-919acafe8455'>2</a></td>
    </tr>
    <tr>
      <th>39</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7d3f525a-6ba2-494b-893a-147e2a812306'>Macrocystis kelp canopy productivity data from BC Central Coast</a></td>
      <td>2022-01-21</td>
      <td>2026-09-09</td>
      <td></td>
    </tr>
    <tr>
      <th>40</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_be16603d-e383-4af4-9e93-7a36a086688e'>Imagery and elevation models monitoring algae research sites - 2017 - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-01-21</td>
      <td>2026-12-10</td>
      <td><a title='a9527050-a108-46f7-ac9f-7150b4abede5' href='../records/a9527050-a108-46f7-ac9f-7150b4abede5'>2</a></td>
    </tr>
    <tr>
      <th>41</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d342e016-1e9a-448a-bc1a-af53fe8d5dfd'>Herring Survey Data - 2016 - BC Central Coast</a></td>
      <td>2022-01-21</td>
      <td>2026-12-10</td>
      <td><a title='2dd906f9-e0fe-4b8c-afe6-c5f2bf7400ae' href='../records/2dd906f9-e0fe-4b8c-afe6-c5f2bf7400ae'>2</a></td>
    </tr>
    <tr>
      <th>42</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f462be7f-ab53-409e-8f8c-9b9fecc5e16e'>Hakai Marine Sampling Survey - 2014 - BC Central Coast - Canada</a></td>
      <td>2022-01-21</td>
      <td>2026-12-10</td>
      <td><a title='c2b05382-684f-4349-a64b-b20521223574' href='../records/c2b05382-684f-4349-a64b-b20521223574'>2</a></td>
    </tr>
    <tr>
      <th>34</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_769311e9-1b1f-41f4-9023-38acf37a6690'>30m Digital Elevation Model - Calvert Island - British Columbia - Canada</a></td>
      <td>2022-01-20</td>
      <td>2026-12-10</td>
      <td><a title='d1d07d48-c909-41b4-8c0f-13238720749c' href='../records/d1d07d48-c909-41b4-8c0f-13238720749c'>2</a></td>
    </tr>
    <tr>
      <th>30</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_0a8ff4c9-158a-4a46-9bb0-9d480ff40466'>Hakai Place Names Service - Coastal British Columbia - Canada</a></td>
      <td>2022-01-19</td>
      <td>2026-12-10</td>
      <td><a title='b6621a3c-1700-4015-a359-56b6c7155835' href='../records/b6621a3c-1700-4015-a359-56b6c7155835'>4</a></td>
    </tr>
    <tr>
      <th>31</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3dc0d46c-7afe-4379-901d-37a787c1c204'>Snow Depth Measurements from Remotely Piloted Aerial Systems - Mt. Cain - 2018 - British Columbia - Canada</a></td>
      <td>2022-01-19</td>
      <td>2026-12-10</td>
      <td><a title='f15f9c5e-08a6-4e9f-8ff5-a6126447e138' href='../records/f15f9c5e-08a6-4e9f-8ff5-a6126447e138'>2</a></td>
    </tr>
    <tr>
      <th>32</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_e8c8ed7d-51fa-45e0-b4eb-d21ddc55526a'>Clam Garden Geospatial Data - Quadra Island - 2016</a></td>
      <td>2022-01-19</td>
      <td>2026-12-10</td>
      <td><a title='693c7ca7-a244-4375-9460-ff7c27187af2' href='../records/693c7ca7-a244-4375-9460-ff7c27187af2'>2</a></td>
    </tr>
    <tr>
      <th>33</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_f68be641-0017-4311-b4de-5d0aed9e2b57'>100 Islands Project - Island Spatial Data -2017 - Coastal British Columbia - Canada</a></td>
      <td>2022-01-19</td>
      <td>2026-12-10</td>
      <td><a title='d576481a-4f51-40eb-85e9-fb95933f94cd' href='../records/d576481a-4f51-40eb-85e9-fb95933f94cd'>2</a></td>
    </tr>
    <tr>
      <th>27</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1347af6c-aedf-4ec6-bd37-ed508df6c40a'>Stage-Discharge Time Series - Calvert Island - Archived</a></td>
      <td>2022-01-17</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>28</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_62336906-31e6-4c32-968c-2312e703e08f'>Underwater Video Transects - Calvert Island - 2016</a></td>
      <td>2022-01-17</td>
      <td>2026-12-10</td>
      <td><a title='d64fd03b-46d4-4662-a123-c11bc42199b6' href='../records/d64fd03b-46d4-4662-a123-c11bc42199b6'>2</a></td>
    </tr>
    <tr>
      <th>29</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_94b4992f-19e2-46d4-875e-f0c952ea62f7'>Kelp Field Data for Remote Sensing - BC Central Coast</a></td>
      <td>2022-01-17</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>23</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_288ea4b2-3706-4256-8146-02bd0265585b'>Nearshore Macrophyte Stable Isotopes - BC Central Coast</a></td>
      <td>2022-01-13</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>24</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3bc02dd8-7654-44f0-8c7c-02739937bdf4'>Seastar & Macroinvertebrate Dynamics - BC Central Coast</a></td>
      <td>2022-01-13</td>
      <td>2026-12-10</td>
      <td><a title='98bc62c7-d6a4-42bd-9110-c8021380d8a5' href='../records/98bc62c7-d6a4-42bd-9110-c8021380d8a5'>1</a></td>
    </tr>
    <tr>
      <th>25</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_d87de5ca-a18a-406d-a4c1-74e6f8f28e5b'>Surfgrass Community Structure - Monitoring - BC Central Coast - 2016-2017</a></td>
      <td>2022-01-13</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>26</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ea6c0e20-9b99-48f7-adfb-6c1b70f6bd2a'>Barnacle Dynamics: Point Intercept Surveys - BC Central Coast - 2016-2018</a></td>
      <td>2022-01-13</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>22</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_66ad87d2-bb96-4515-a907-6367ca6c0a2b'>Pruth Bay Thermistor String Oceanographic Mooring on Calvert Island (Provisional)</a></td>
      <td>2021-12-03</td>
      <td>2026-09-03</td>
      <td></td>
    </tr>
    <tr>
      <th>21</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ee2791c3-3d99-41e5-8cdf-fa5d1d19944d'>Fatty acids of particulate matter collected from 2015 to 2018 near Quadra Island, British Columbia, Canada</a></td>
      <td>2021-12-02</td>
      <td>2026-10-29</td>
      <td></td>
    </tr>
    <tr>
      <th>20</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_64f74489-b9a3-4e6f-9f25-be141b8e285c'>Juvenile Sockeye Diets Hakai 2015-2016</a></td>
      <td>2021-11-26</td>
      <td>2026-05-12</td>
      <td></td>
    </tr>
    <tr>
      <th>18</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1769a04e-b77b-409b-8e48-bc2098bbad3e'>Juvenile Salmon Migration Dynamics in the Discovery Islands and Johnstone Strait; 2015–2017</a></td>
      <td>2021-11-19</td>
      <td>2026-06-15</td>
      <td><a title='f6ad9487-d689-41a3-b610-352224d7759b' href='../records/f6ad9487-d689-41a3-b610-352224d7759b'>1</a></td>
    </tr>
    <tr>
      <th>19</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_eb1feb98-b11a-4663-b7ab-2216df8187bd'>Juvenile Salmon Migration Observations from the Hakai Institute Juvenile Salmon Program in the Discovery Islands in British Columbia, Canada in 2020</a></td>
      <td>2021-11-19</td>
      <td>2026-05-11</td>
      <td><a title='1919ea31-8ac0-4bbb-aa2e-e9121996e41e' href='../records/1919ea31-8ac0-4bbb-aa2e-e9121996e41e'>1</a></td>
    </tr>
    <tr>
      <th>17</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_7ddae37a-e706-45d2-8060-8306300a98c8'>Oceanographic Mooring Time Series, Hyacinthe Bay, BC, Canada (Provisional)</a></td>
      <td>2021-10-20</td>
      <td>2026-12-03</td>
      <td></td>
    </tr>
    <tr>
      <th>16</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8853a375-f067-4760-b5d1-98c1fcf40c6d'>Juvenile salmon migration observations in the Discovery Islands and Johnstone Strait in British Columbia, Canada in 2018</a></td>
      <td>2021-10-05</td>
      <td>2026-05-11</td>
      <td></td>
    </tr>
    <tr>
      <th>15</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_89b3c6d8-983b-48f4-a0b5-04eea65602f6'>Juvenile pink and chum salmon diet study – Discovery Islands and Johnstone Strait – May to July 2015 and 2016</a></td>
      <td>2021-09-28</td>
      <td>2026-06-15</td>
      <td></td>
    </tr>
    <tr>
      <th>6</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_1815be54-9081-4031-80fa-d3d071340a7d'>Killer Whale Foraging Drone Observations - Coastal British Columbia - 2019 & 2020</a></td>
      <td>2021-09-23</td>
      <td>2026-12-10</td>
      <td><a title='4f9103f8-cd13-4bb1-a86b-a3ceb201db97' href='../records/4f9103f8-cd13-4bb1-a86b-a3ceb201db97'>2</a></td>
    </tr>
    <tr>
      <th>7</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_30bb20f4-1d7a-4167-a00f-613d0ff3e2fc'>Hakai Institute Sensor Network</a></td>
      <td>2021-09-23</td>
      <td>2026-12-10</td>
      <td><a title='8ad491b8-58a3-48ad-a705-18e36fad34b0' href='../records/8ad491b8-58a3-48ad-a705-18e36fad34b0'>2</a></td>
    </tr>
    <tr>
      <th>8</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_3732444b-7a97-4d9c-9f2e-2fc6f9618bae'>Nearshore substrates of the McMullin Group Islands - British Columbia - 2017</a></td>
      <td>2021-09-23</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>9</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_4bf1e341-637c-4884-b373-033e033b3cba'>Northwest Calvert Substrate Mapping</a></td>
      <td>2021-09-23</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>10</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_55daf524-146e-4b06-8c6c-3255c7e3c77a'>Vegetated Islands Polygons - 100 Islands Research</a></td>
      <td>2021-09-23</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>11</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_82c07005-9313-436c-9239-7be3f5907be2'>Keen’s Mouse Food Web Study – 100 Islands Project – Central Coast, BC (2015-2017)</a></td>
      <td>2021-09-23</td>
      <td>2026-06-26</td>
      <td></td>
    </tr>
    <tr>
      <th>12</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_ab901b46-43f6-4044-b0c3-b5fd825622f4'>World View 2 Imagery - Coverage of three regions of the BC Central Coast - Summer 2014, 2015, & 2016</a></td>
      <td>2021-09-23</td>
      <td>2026-12-10</td>
      <td><a title='0d9ca9c8-95b0-48db-87b9-7db8af77363e' href='../records/0d9ca9c8-95b0-48db-87b9-7db8af77363e'>2</a></td>
    </tr>
    <tr>
      <th>13</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_af65bf72-27af-4747-8911-ab05591762ac'>Kelp forest communities along an otter gradient</a></td>
      <td>2021-09-23</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>14</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_cf7a6149-b34a-404c-88e1-c556bf361408'>Northwest Calvert sea wrack temporal data, Central Coast, British Columbia (2016-2017)</a></td>
      <td>2021-09-23</td>
      <td>2026-12-10</td>
      <td></td>
    </tr>
    <tr>
      <th>5</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8c3c86a9-1201-479d-b2b7-a1615183ffea'>Marine CO2 system variability along the Inside Passage of the Pacific Northwest coast of North America determined from an Alaskan ferry</a></td>
      <td>2021-09-20</td>
      <td>2026-09-03</td>
      <td></td>
    </tr>
    <tr>
      <th>4</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_dd325fc4-033c-4696-b38d-0ac883ad67eb'>Underway Surface Seawater and Marine CO2 Boundary Layer Observations from the M/V Columbia (Research)</a></td>
      <td>2021-06-11</td>
      <td>2026-09-03</td>
      <td></td>
    </tr>
    <tr>
      <th>0</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_763f3e59-49fe-420a-91da-a046b4690bea'>Surface Seawater and Marine Boundary Layer CO2 Time Series from the Kwakshua Channel (KC) Buoy, Central Coast, BC, Canada (Provisional)</a></td>
      <td>2021-03-31</td>
      <td>2026-09-08</td>
      <td></td>
    </tr>
    <tr>
      <th>1</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_8b069feb-57fc-4d57-bf5c-761fd7cf0b45'>Surface Seawater and Marine Boundary Layer CO2 Observations from the Kwakshua Channel (KC) Buoy on the Central Coast of British Columbia (Research)</a></td>
      <td>2021-03-31</td>
      <td>2026-09-08</td>
      <td></td>
    </tr>
    <tr>
      <th>2</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_b62c3aaa-c3b8-41cb-b035-4da16209f26a'>Seawater Carbon Dioxide (CO2) Content from the Burke-o-Lator pCO2/TCO2 analyzer located at the Hakai Institute’s Quadra Island Field Station, Hyacinthe Bay, BC, Canada (Provisional)</a></td>
      <td>2021-03-31</td>
      <td>2026-06-23</td>
      <td></td>
    </tr>
    <tr>
      <th>3</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_fe76ef4c-254a-44fe-87bc-052cd3aa9663'>Seawater Carbon Dioxide (CO2) Content from the Burke-o-Lator pCO2/TCO2 analyzer located at the Hakai Institute’s Quadra Island Field Station, Hyacinthe Bay, BC, Canada (Research)</a></td>
      <td>2021-03-31</td>
      <td>2026-09-08</td>
      <td></td>
    </tr>
    <tr>
      <th>320</th>
      <td><a href='https://catalogue.hakai.org/dataset/ca-cioos_a161a9c2-6d65-4a0a-aca0-97fe36e6aac9'>Late Pleistocene and early Holocene pollen data from northern Vancouver Island, Canada</a></td>
      <td></td>
      <td>2026-10-09</td>
      <td></td>
    </tr>
  </tbody>
</table>

## Issues

<table border="1" class="dataframe table table-striped table-hover table-sm" id="issues_table">
  <thead>
    <tr style="text-align: right;">
      <th>metadata_revision</th>
      <th>title</th>
      <th>message</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>2026-12-10</td>
      <td>Data record does not exist anymore: Bathymetric Substrate Survey of the Hoeya Sill - 2023</td>
      <td>Failed to retrieve DOI from dataCite [404] The resource you are looking for doesn't exist.: 10.21966/h9x2-t918</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Seastar & Macroinvertebrate Dynamics - BC Central Coast</td>
      <td>GitHub release date mismatch: latest release 2025-03-28 is not in the same year as the data reference date (revision 2024-01-26) https://github.com/HakaiInstitute/nearshore-RI_seastarSwaths/releases</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Surfgrass Communities - Motile Invertebrate Surveys - BC Central Coast</td>
      <td>GitHub release date mismatch: latest release 2025-03-28 is not in the same year as the data reference date (revision 2024-01-26) https://github.com/HakaiInstitute/nearshore-RI_surfgrassInverts/releases</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Surfgrass Community Structure - Length & Density - BC Central Coast</td>
      <td>GitHub release date mismatch: latest release 2025-03-28 is not in the same year as the data reference date (revision 2024-01-26) https://github.com/HakaiInstitute/nearshore-RI_surfgrassLength/releases</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Data from Manuscript: Parasites of the hermit crab Pagurus hirsutiusculus; distribution, prevalence, and thermal ecology</td>
      <td>GitHub release date mismatch: latest release 2026-09-03 is not in the same year as the data reference date (publication 2025-11-19) https://github.com/HakaiInstitute/hermitcrabparasites_abbott/releases/latest</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Place Names Service - Coastal British Columbia - Canada</td>
      <td>Metadata mismatch: author 'GeoBC Branch' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Place Names Service - Coastal British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Fraser River - BCSRIF Landslide Mapping – 2022 – Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Imagery and Elevation Models for Monitoring Invertebrates at Intertidal Sites - 2017 - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Fraser River Airborne Surveys - 2021 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Mount Robson BC Parks Survey - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hunter Island Hauyat Village Site Elevation Point Data - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Orthophoto High Compression 0.25m resolution Mosaic - 2012 - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Killer Whale Foraging Drone Observations - Coastal British Columbia - 2019 & 2020</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Field Station Structures - Calvert Island</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Remotely-Piloted Aerial Systems Imagery, Terrain Data, and Derivates - 100 Islands Project, Central Coast, BC, Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Ecosystem Comparison Plots - Calvert Island</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Wind Fetch - BC Central Coast - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Google Earth Engine Kelp Tool - Central Coast Output</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Institute Sensor Network</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Glacier and Icefield Aerial Surveys in British Columbia, Washington, and Alberta - 2025 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Elliot Creek Aerial Photo and LiDAR Survey</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Nearshore elevation and imagery models - Quadra Island Hakai Institute Facility Shoreline - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Cryosphere Snow Surveys Southwest British Columbia - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Nuchatlaht Survey - Hakai Airborne Coastal Observatory Imagery and Topography Data - Nootka Island British Columbia - 2023</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Snow Depth Measurements from Remotely Piloted Aerial Systems - Mt. Cain - 2018 - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bute Inlet Geohazard - Topography Surveys - 2023 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Ecstall Slide - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bamfield Region UAV Imagery and Surface Model Data</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>USGS Glacier Mapping - 2023 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Farwell Canyon Airborne Surveys - 2024 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Lidar Derived Canopy Height Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Eelgrass Extent 2014 - Central Coast</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bute Inlet Geo-Hazards & Ramsay West - 2024 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Discovery Islands LiDAR Dataset&nbsp;&nbsp;- 2014 - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai RPAS (Drone) Operations and Methods</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Kelp extent for the McNaughton Group Islands (2017), Manley Island (2017), and Serpent Group Islands (2016), British Columbia, Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Gitga'at Territory Coastal Monitoring and Mapping - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Underwater Video Transects - Calvert Island - 2016</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Botanical Beach - Juan de Fuca Provincial Park - Drone Mapping</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Mount Robson Aerial Photo and LiDAR Survey</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Cryosphere - Glaciers and Icefields - 2020 - Airborne Coastal Observatory - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>30m Digital Elevation Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Rocky Intertidal RPAS Mapping Project - BC Central Coast - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai physical plan and utility lines – Calvert Island Field Station - 2006</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>UAV Imagery - Coastal British Columbia - 2015</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Time-lapse Camera Imagery of Calvert Island Beaches (2012-Present)</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Poole Creek Aerial Surveys - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Glacier and Ice Aerial Surveys in British Columbia - 2023-2024 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Elliot Creek Landslide – 2022 – Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Elliot Creek – Homathko Estuary Mapping - 2021 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Sea wrack wet to dry biomass calibrations for macroalgae of the Central Coast of British Columbia - 2018</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Glacier and Ice Aerial Surveys in British Columbia - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Place Glacier Aerial Photo and LiDAR Survey</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Geology - Calvert Island</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>World View 2 Imagery - Coverage of three regions of the BC Central Coast - Summer 2014, 2015, & 2016</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Geomorphology - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Gitga'at Territory Coastal Mapping Project</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Broken Group Imagery and LiDAR - 2018 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Imagery and elevation models monitoring algae research sites - 2017 - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Jellyfish Monitoring UAV Imagery - Pruth Bay - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Cryosphere LiDAR Mapping - 2020 - Airborne Coastal Observatory -British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Extent of Canopy-Forming Kelps, Derived from World View-2, Central Coast, British Columbia</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Ancient Forest Wetlands, BC - Upper Fraser River - 2019 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Mystery Creek Aerial Photo and LiDAR Survey - 2025 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Topographic Basemap</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Nanwakolas LiDAR Surveys - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Institute Drone Data Index</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Herring Survey Data - 2016 - BC Central Coast</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>McMullin Group Kelp Extent - Based on UAS Imagery - 2017</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Fraser River Airborne Surveys - 2020 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Seton and Anderson Lake Multibeam Survey - 2024 - British Columbia</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Gordon River Archaeology - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bathymetric Survey - Northwest Calvert Island</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Joffre Provincial Park Aerial Surveys - 2025 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Clam Garden Geospatial Data - Quadra Island - 2016</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Trails - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Marine Sampling Survey - 2014 - BC Central Coast - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>100 Islands Project - Island Spatial Data -2017 - Coastal British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>3m Digital Elevation Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Denali Fault - 2024 - Airborne LiDAR Survey</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>20m Digital Elevation Model - Calvert Island</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Discovery Islands LiDAR Dataset&nbsp;&nbsp;- 2014 - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'LiDAR Research Group' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bowhead Whale Drone Data Collection - Cumberland Sound - Nunavut</td>
      <td>Metadata mismatch: author 'Whale Ecology & Conservation Lab' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bowhead Whale Drone Data Collection - Cumberland Sound - Nunavut</td>
      <td>Metadata mismatch: creator 'Dalhousie College' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Place Names Service - Coastal British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Government of British Columbia' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Place Names Service - Coastal British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Fraser River - BCSRIF Landslide Mapping – 2022 – Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Imagery and Elevation Models for Monitoring Invertebrates at Intertidal Sites - 2017 - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Fraser River Airborne Surveys - 2021 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Mount Robson BC Parks Survey - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hunter Island Hauyat Village Site Elevation Point Data - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Orthophoto High Compression 0.25m resolution Mosaic - 2012 - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Killer Whale Foraging Drone Observations - Coastal British Columbia - 2019 & 2020</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Field Station Structures - Calvert Island</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Remotely-Piloted Aerial Systems Imagery, Terrain Data, and Derivates - 100 Islands Project, Central Coast, BC, Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Ecosystem Comparison Plots - Calvert Island</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Wind Fetch - BC Central Coast - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Google Earth Engine Kelp Tool - Central Coast Output</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Institute Sensor Network</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Glacier and Icefield Aerial Surveys in British Columbia, Washington, and Alberta - 2025 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Elliot Creek Aerial Photo and LiDAR Survey</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Nearshore elevation and imagery models - Quadra Island Hakai Institute Facility Shoreline - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Cryosphere Snow Surveys Southwest British Columbia - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Nuchatlaht Survey - Hakai Airborne Coastal Observatory Imagery and Topography Data - Nootka Island British Columbia - 2023</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Snow Depth Measurements from Remotely Piloted Aerial Systems - Mt. Cain - 2018 - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bute Inlet Geohazard - Topography Surveys - 2023 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Ecstall Slide - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bamfield Region UAV Imagery and Surface Model Data</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>USGS Glacier Mapping - 2023 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Farwell Canyon Airborne Surveys - 2024 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Lidar Derived Canopy Height Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Eelgrass Extent 2014 - Central Coast</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bute Inlet Geo-Hazards & Ramsay West - 2024 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Discovery Islands LiDAR Dataset&nbsp;&nbsp;- 2014 - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai RPAS (Drone) Operations and Methods</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Kelp extent for the McNaughton Group Islands (2017), Manley Island (2017), and Serpent Group Islands (2016), British Columbia, Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Gitga'at Territory Coastal Monitoring and Mapping - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Underwater Video Transects - Calvert Island - 2016</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Botanical Beach - Juan de Fuca Provincial Park - Drone Mapping</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Mount Robson Aerial Photo and LiDAR Survey</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Cryosphere - Glaciers and Icefields - 2020 - Airborne Coastal Observatory - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>30m Digital Elevation Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Rocky Intertidal RPAS Mapping Project - BC Central Coast - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai physical plan and utility lines – Calvert Island Field Station - 2006</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>UAV Imagery - Coastal British Columbia - 2015</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Time-lapse Camera Imagery of Calvert Island Beaches (2012-Present)</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Poole Creek Aerial Surveys - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Glacier and Ice Aerial Surveys in British Columbia - 2023-2024 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Elliot Creek Landslide – 2022 – Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Elliot Creek – Homathko Estuary Mapping - 2021 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Sea wrack wet to dry biomass calibrations for macroalgae of the Central Coast of British Columbia - 2018</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Glacier and Ice Aerial Surveys in British Columbia - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Place Glacier Aerial Photo and LiDAR Survey</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Geology - Calvert Island</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>World View 2 Imagery - Coverage of three regions of the BC Central Coast - Summer 2014, 2015, & 2016</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Geomorphology - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Gitga'at Territory Coastal Mapping Project</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Broken Group Imagery and LiDAR - 2018 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Imagery and elevation models monitoring algae research sites - 2017 - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Jellyfish Monitoring UAV Imagery - Pruth Bay - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Cryosphere LiDAR Mapping - 2020 - Airborne Coastal Observatory -British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Extent of Canopy-Forming Kelps, Derived from World View-2, Central Coast, British Columbia</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Ancient Forest Wetlands, BC - Upper Fraser River - 2019 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Mystery Creek Aerial Photo and LiDAR Survey - 2025 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Topographic Basemap</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Nanwakolas LiDAR Surveys - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Institute Drone Data Index</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Herring Survey Data - 2016 - BC Central Coast</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>McMullin Group Kelp Extent - Based on UAS Imagery - 2017</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Fraser River Airborne Surveys - 2020 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Seton and Anderson Lake Multibeam Survey - 2024 - British Columbia</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Gordon River Archaeology - 2022 - Hakai Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Bathymetric Survey - Northwest Calvert Island</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Joffre Provincial Park Aerial Surveys - 2025 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Clam Garden Geospatial Data - Quadra Island - 2016</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Trails - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Hakai Marine Sampling Survey - 2014 - BC Central Coast - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>100 Islands Project - Island Spatial Data -2017 - Coastal British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>3m Digital Elevation Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Denali Fault - 2024 - Airborne LiDAR Survey</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>20m Digital Elevation Model - Calvert Island</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Discovery Islands LiDAR Dataset&nbsp;&nbsp;- 2014 - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'University of Northern British Columbia' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Sea surface temperature data in False Creek, British Columbia</td>
      <td>Resource GitHub repository is not under the HakaiInstitute organization: http://github.com/HakaiInstitute/bioblitz-2022-false-creek-sensor-data/releases/latest</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>Rocky Subtidal Fish and Invertebrate Community Surveys from the Central Coast of BC</td>
      <td>Resource GitHub repository is not under the HakaiInstitute organization: http://github.com/HakaiInstitute/rocky-subtidal-fish-invertebrate/releases/latest</td>
    </tr>
    <tr>
      <td>2026-12-10</td>
      <td>USGS Glacier Mapping - 2023 - Hakai Airborne Coastal Observatory</td>
      <td>Resource is also listed as a Related Work: https://drive.google.com/file/d/1darjhrdMVVZESNy0D_8aRbos95RkUfjR/view?usp=drive_link</td>
    </tr>
    <tr>
      <td>2026-12-09</td>
      <td>North Vancouver Island Aerial Survey - 2024 - Airborne Coastal Observatory</td>
      <td>Broken link (404): https://doi.org/10.21966/ntdg-e790</td>
    </tr>
    <tr>
      <td>2026-12-09</td>
      <td>North Vancouver Island Aerial Survey - 2024 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-12-09</td>
      <td>North Vancouver Island Aerial Survey - 2024 - Airborne Coastal Observatory</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-11-26</td>
      <td>Data for Paper: Effect of environmental DNA sampling resolution in detecting nearshore fish biodiversity compared to capture surveys</td>
      <td>GitHub release date mismatch: latest release 2023-11-21 is not in the same year as the data reference date (publication 2024-10-14) https://github.com/hakaiinstitute/calvert_12S_methods_2018-2020</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Sentinel 3A and 3B Chlorophyll and Suspended Matter Concentrations for Coastal British Columbia and Southeast Alaska, 8-Day Average (Research)</td>
      <td>Broken link (202): https://doi.org/10.1109/IGARSS.2012.6351194</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Daily satellite (Sentinel 3A and 3B) chlorophyll and suspended matter concentrations for coastal British Columbia and southeast Alaska</td>
      <td>Broken link (202): https://doi.org/10.1109/IGARSS.2012.6351194</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Sentinel 3A and 3B Chlorophyll and Suspended Matter Concentrations for Coastal British Columbia and Southeast Alaska, 8-Day Average (Research)</td>
      <td>Broken link (202): https://doi.org/10.1109/PACRIM47961.2019.8985053</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Daily satellite (Sentinel 3A and 3B) chlorophyll and suspended matter concentrations for coastal British Columbia and southeast Alaska</td>
      <td>Broken link (202): https://doi.org/10.1109/PACRIM47961.2019.8985053</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Parasitism of an intertidal foundation species: Allometric scaling and environmental constraints on trematode distribution in barnacles across biological scales</td>
      <td>Broken link (404): https://doi.org/10.21966/ekwk-r335</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Phytoplankton Pigment Time Series from High-Performance Liquid Chromatography for the Northern Salish Sea and Central Coast, BC, Canada (Research)</td>
      <td>ERDDAP data date mismatch: last data point year 2025 is later than the metadata Data Reference Date year(s) [2024] https://catalogue.hakai.org/erddap/tabledap/HakaiHPLCResearch.html</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Bulk and Size-Fractionated Chlorophyll and Phaeopigment Concentrations Collected by Niskin Bottle, BC, Canada (Research)</td>
      <td>ERDDAP data date mismatch: last data point year 2026 is later than the metadata Data Reference Date year(s) [2024] https://catalogue.hakai.org/erddap/tabledap/HakaiChlorophyllSampleResearch.html</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Bulk and Size-Fractionated Chlorophyll and Phaeopigment Concentrations Collected by Niskin Bottle, BC, Canada (Research)</td>
      <td>Invalid Resource URL: http://docs.turnerdesigns.com/t2/doc/manuals/998-7210.pdf returned status_code=timeout</td>
    </tr>
    <tr>
      <td>2026-10-29</td>
      <td>Zooplankton taxonomic abundance and biomass along the BC Coast</td>
      <td>Invalid Resource URL: https://github.com/HakaiInstitute/hakai-zooplankton-microscopy-dataset returned status_code=404</td>
    </tr>
    <tr>
      <td>2026-10-26</td>
      <td>Genetic evidence for the presence of Maritrema gratiosum in the Northeast Pacific</td>
      <td>Broken link (404): https://doi.org/10.21966/ekwk-r335</td>
    </tr>
    <tr>
      <td>2026-10-16</td>
      <td>Data for Paper: Detection differences between eDNA and mid-water trawls are driven by fish biomass and habitat preferences</td>
      <td>GitHub release date mismatch: latest release 2023-10-05 is not in the same year as the data reference date (publication 2024-07-14) https://github.com/hakaiInstitute/trawl_eDNA_methods</td>
    </tr>
    <tr>
      <td>2026-10-06</td>
      <td>Global Eutrophication Monitoring Dataset of Trinidad and Tobago</td>
      <td>Invalid Resource URL: https://github.com/HakaiInstitute/GEM-Kit10-repository/tree/main returned status_code=404</td>
    </tr>
    <tr>
      <td>2026-10-06</td>
      <td>Global Eutrophication Monitoring Dataset of Trinidad and Tobago</td>
      <td>No funder</td>
    </tr>
    <tr>
      <td>2026-09-28</td>
      <td>Putting fjord biodiversity on the map for British Columbia conservation planning</td>
      <td>Broken link (202): https://fjedna.shinyapps.io/census-app1/</td>
    </tr>
    <tr>
      <td>2026-09-28</td>
      <td>Water Property Measurements from Conductivity-Temperature-Depth Profilers, BC, Canada (Research)</td>
      <td>ERDDAP data date mismatch: last data point year 2025 is later than the metadata Data Reference Date year(s) [2024] https://catalogue.hakai.org/erddap/tabledap/HakaiWaterPropertiesInstrumentProfileResearch.html</td>
    </tr>
    <tr>
      <td>2026-09-28</td>
      <td>Vertical Water Properties Profiles (CTD) from the Hakai Institute Juvenile Salmon Program (Provisional)</td>
      <td>Invalid Resource URL: https://catalogue.hakai.org/erddap/tabledap/HakaiWaterPropertiesInstrumentProfileProvisional.nc?work_area%2Ccruise%2Chakai_id%2Cvessel%2Coperators%2Ccomments%2Cdevice_model%2Cdevice_sn%2Cdevice_firmware%2Ccast_processing_stage%2Cstation%2Clatitude%2Clongitude%2Cprecise_latitude%2Cprecise_longitude%2Ctime%2Cbottom_date_time%2Cend_date_time%2Cmeasurement_date_time%2Cbottom_depth%2Ctarget_depth%2Cdrop_speed%2Cdirection_flag%2Cdescent_rate%2Cdepth%2Cdepth_UQL%2Cdepth_flag_description%2Cpressure%2Cpressure_UQL%2Cpressure_flag_description%2Cconductivity%2Cconductivity_UQL%2Cconductivity_flag_description%2Ctemperature%2Ctemperature_UQL%2Ctemperature_flag_description%2Csalinity%2Csalinity_UQL%2Csalinity_flag_description%2Cdissolved_oxygen_ml_l%2Cdissolved_oxygen_ml_l_UQL%2Cdissolved_oxygen_ml_l_flag_description%2Crinko_do_ml_l%2Crinko_do_ml_l_UQL%2Crinko_do_ml_l_flag_description%2Cflc%2Cflc_UQL%2Cflc_flag_description%2Cturbidity%2Cturbidity_UQL%2Cturbidity_flag_description%2Cpar%2Cpar_UQL%2Cpar_flag_description%2Cc_star_at%2Cc_star_at_UQL%2Cc_star_at_flag_description%2Cph%2Cph_UQL%2Ccph_flag_description%2Cbackscatter_beta%2Cbackscatter_beta_UQL%2Cbackscatter_beta_flag_description%2Ccdom_ppb%2Ccdom_ppb_UQL%2Ccdom_flag_description&work_area=~%22QUADRA%7CJOHNSTONE%20STRAIT%22&cruise=~%22JS%7CJS%20C%7CJS1%7CJS12%7CJSA1%7CJSA2%7CJSB%7CJSC%7CJSSOCKEYE%7COTHER%2CJSSOCKEYE%7CDI_C%2CDISOCKEYE%7CDI_W%2CDISOCKEYE%7CDISOCKEYE%22 returned status_code=502</td>
    </tr>
    <tr>
      <td>2026-08-25</td>
      <td>Comparing invertebrate and seaweed diversity in kelp forests and urchin barrens in Owen Bay, British Columbia, using Autonomous Reef Monitoring Structures (ARMS)</td>
      <td>Broken link (404): https://doi.org/10.21966/ekwk-r335</td>
    </tr>
    <tr>
      <td>2026-07-28</td>
      <td>Surface Seawater and Marine Boundary Layer CO2 Time Series from the Bute Inlet Ocean Observing Station (BIOOS) Buoy, Bute Inlet, BC, Canada (Research)</td>
      <td>ERDDAP data date mismatch: dataset has data through 2025-11-21 but the record has no Data Reference Date (Publication or Revision) https://catalogue.hakai.org/erddap/tabledap/HakaiBIOOSBuoyResearch.html</td>
    </tr>
    <tr>
      <td>2026-07-13</td>
      <td>Watersheds Stream Stations Timeseries, Calvert and Hecate Islands, BC, Canada (Provisional)</td>
      <td>GitHub release date mismatch: latest release 2022-09-02 is not in the same year as the data reference date (publication 2026-06-26) https://github.com/HakaiInstitute/RatingCurve</td>
    </tr>
    <tr>
      <td>2026-07-13</td>
      <td>Watersheds Stream Stations Timeseries, Calvert and Hecate Islands, BC, Canada (Research)</td>
      <td>GitHub release date mismatch: latest release 2022-09-02 is not in the same year as the data reference date (publication 2026-06-26) https://github.com/HakaiInstitute/RatingCurve</td>
    </tr>
    <tr>
      <td>2026-06-26</td>
      <td>Oceanographic Mooring Time Series, Rivers Inlet, BC, Canada (Research)</td>
      <td>ERDDAP data date mismatch: last data point year 2023 is later than the metadata Data Reference Date year(s) [2022] https://catalogue.hakai.org/erddap/tabledap/HakaiRiversInletMooringResearch.html</td>
    </tr>
    <tr>
      <td>2026-06-23</td>
      <td>Spatial extent of surface canopy kelp (Nereocystis luetkeana) derived from fixed-wing surveys (2023), Denman Island to south Quadra Island, British Columbia, Canada</td>
      <td>Metadata mismatch: related identifier 'https://drive.google.com/file/d/1MU9-7bIEaKUnevgz_mRYdTDm7j653khG/view?usp=drive_link' (IsDescribedBy) in DataCite not found in CKAN</td>
    </tr>
    <tr>
      <td>2026-06-23</td>
      <td>Spatial extent of surface canopy kelp (Nereocystis luetkeana) derived from fixed-wing surveys (2023), Denman Island to south Quadra Island, British Columbia, Canada</td>
      <td>Metadata mismatch: related work '10.48321/d18s8d' in CKAN not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-06-22</td>
      <td>Biogeochemical Sampling of 28 Streams on Vancouver Island</td>
      <td>Invalid Resource URL: https://github.com/HakaiInstitute/Biogeochemical-Sampling-of-28-Streams-on-Vancouver-Island returned status_code=404</td>
    </tr>
    <tr>
      <td>2026-06-22</td>
      <td>25m Digital Elevation Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: author 'Hakai Geospatial' in CKAN record not found in DataCite</td>
    </tr>
    <tr>
      <td>2026-06-22</td>
      <td>25m Digital Elevation Model - Calvert Island - British Columbia - Canada</td>
      <td>Metadata mismatch: creator 'Hakai Institute' in DataCite not found in CKAN record</td>
    </tr>
    <tr>
      <td>2026-06-15</td>
      <td>Juvenile Salmon Migration Dynamics in the Discovery Islands and Johnstone Strait; 2015–2017</td>
      <td>GitHub release date mismatch: latest release 2019-02-21 is not in the same year as the data reference date (publication 2018-02-27) https://github.com/HakaiInstitute/juvenile-salmon/releases/tag/npafc_doc</td>
    </tr>
    <tr>
      <td>2026-06-15</td>
      <td>Observed stream flow from seven small coastal watersheds in British Columbia, Canada, Sept 2013 – April 2019</td>
      <td>GitHub release date mismatch: latest release 2022-09-02 is not in the same year as the data reference date (revision 2020-01-18) https://github.com/HakaiInstitute/RatingCurve</td>
    </tr>
    <tr>
      <td>2026-06-03</td>
      <td>Observed stream flow from seven small coastal watersheds in British Columbia, Canada, Sept 2013 - Sept 2019</td>
      <td>GitHub release date mismatch: latest release 2022-09-02 is not in the same year as the data reference date (publication 2019-12-25) https://github.com/HakaiInstitute/RatingCurve</td>
    </tr>
    <tr>
      <td>2026-05-11</td>
      <td>Juvenile Salmon Migration Observations from the Hakai Institute Juvenile Salmon Program in the Discovery Islands in British Columbia, Canada in 2020</td>
      <td>GitHub release date mismatch: latest release 2023-08-28 is not in the same year as the data reference date (publication 2021-02-01) https://github.com/HakaiInstitute/jsp-data/releases/tag/v1.2.0</td>
    </tr>
    <tr>
      <td>2025-05-16</td>
      <td>iTrack Oysters September 2023 Experiment - Environmental and Oyster Health Data</td>
      <td>Invalid Resource URL: https://github.com/HakaiInstitute/hakai-wetlab-itracksept2023 returned status_code=404</td>
    </tr>
    <tr>
      <td>2025-05-08</td>
      <td>Calliarthron 2023 Experiment - Environmental Data</td>
      <td>Invalid Resource URL: https://github.com/HakaiInstitute/hakai-wetlab-calliarthron2023 returned status_code=404</td>
    </tr>
    <tr>
      <td>2024-06-27</td>
      <td>Genetic Stock Identification of Juvenile Sockeye Salmon Captured in the Discovery Islands and Johnstone Strait BC, Canada</td>
      <td>GitHub release date mismatch: latest release 2024-01-18 is not in the same year as the data reference date (revision 2023-01-18) https://github.com/HakaiInstitute/jsp-gsi/archive/refs/tags/v2.zip</td>
    </tr>
  </tbody>
</table>

<script>
  document.addEventListener("DOMContentLoaded", function() {
      $(document).ready(function () {
        $("#records_table").DataTable({
          scrollX: true,
          columnDefs: [{
              width: '300px',
              targets: 1,
            },{
              className: 'max-width-100', // Assign a custom class
              targets: [2, 3] // Example columns to have max-width
            }
          ]
        });
      });
      $(document).ready(function () {
        $("#issues_table").DataTable();
      });
  });
</script>