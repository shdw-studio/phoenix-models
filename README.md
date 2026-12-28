# Phoenix Models

Low-poly buildings, landscapes and infrastructure for the Phoenix Valley and nearby Arizona communities. Start with a landmark, a neighborhood or a campus. Each GLB opens independently.

[**Browse the 3D library**](https://www.shdw.studio/projects/phoenix-models/) · [**Download all 13,089 original models**](https://github.com/shdw-studio/phoenix-models/releases/download/v1.0.0/Phoenix-Models-Assets.zip) · [**Contribute a model**](CONTRIBUTING.md) · [**Report an issue**](https://github.com/shdw-studio/phoenix-models/issues/new/choose)

[![Chase Field](https://raw.githubusercontent.com/shdw-studio/phoenix-models/assets/data/preview/valley/9/valley-lp-001.jpg)](https://www.shdw.studio/projects/phoenix-models/#valley-lp-001)

## Get a model

Search by city, name or model ID in the gallery. Rotate the model, copy its credit and save the GLB. For example, try [Chase Field](https://raw.githubusercontent.com/shdw-studio/phoenix-models/assets/data/models/valley/9/valley-lp-001.glb). Its roof motion is included in the file.

For batch use, download the named ZIP in [Releases](https://github.com/shdw-studio/phoenix-models/releases). The standard source archive contains repository files only. The [assets branch](https://github.com/shdw-studio/phoenix-models/tree/assets/data) holds individual files separately so contributors can work on main without the full library.

| Volume 1 collection | GLBs |
| --- | ---: |
| Landmarks, districts, intersections, infrastructure and original campus scenes | 380 |
| Revised ASU Tempe | 159 |
| ASU Downtown, Polytechnic, West Valley and SkySong | 538 |
| Schools and healthcare | 2,034 |
| Airfields and retail | 1,297 |
| Parks and places of worship | 8,402 |
| Golf | 200 |
| Additional golf sites and split layouts | 43 |
| Lower Salt River | 36 |

Counts include alternative models, parts, animated props and assembled scenes. Some sites are represented more than once. Load a campus or its individual buildings, and prefer the revised Tempe buildings where available. Regional golf terrain is illustrative. Several models represent former sites. These assets are for visualisation, with no guarantee of survey accuracy or access.

## Build with the data

[Original CSV](https://raw.githubusercontent.com/shdw-studio/phoenix-models/assets/data/index.csv) · [Original JSON](https://raw.githubusercontent.com/shdw-studio/phoenix-models/assets/data/catalog.json) · [Reviewed additions](https://raw.githubusercontent.com/shdw-studio/phoenix-models/assets/data/community.json) · [Source notices](https://github.com/shdw-studio/phoenix-models/tree/assets/data/sources)

Each JSON record has a unique id, a key, credit, license, byte size and triangle count. Append the key to the model or preview directory. The optional at field holds WGS84 latitude then longitude. Use metres, Y up, and for map-aligned models X east and Z south. Verify rotation and elevation locally.

~~~js
const root = 'https://raw.githubusercontent.com/shdw-studio/phoenix-models/assets/data/'
const records = (await Promise.all(['catalog','community'].map(async file => {
  const response = await fetch(root + file + '.json')
  if (!response.ok) throw Error('Catalogue unavailable')
  return response.json()
}))).flat()
const item = records.find(model => model.id === 'valley-lp-001')
const url = root + 'models/' + item.key + '.glb'
~~~

For production maps, host a pinned snapshot and stream only nearby models. Avoid fetching the full set at startup.

## Attribution

Read the [license guide](LICENSE.md) before reuse. Credit Dan Munnerley / shdw.studio or the author listed in the record, the work and the source. Link the applicable terms and note changes. Original artwork is available under CC BY 4.0 where indicated. Geographic databases and specified derived geometry retain ODbL 1.0, including attribution and applicable share-alike and access requirements. Keep the original notices.

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and [Overture Maps Foundation](https://docs.overturemaps.org/attribution/), including Microsoft and Esri where applicable. USGS 3DEP and USDA NAIP where used. Additional sources are recorded with the data.

## Add your part of the Valley

[Propose a place](https://github.com/shdw-studio/phoenix-models/issues/new/choose) or [submit a GLB](CONTRIBUTING.md). A good submission reads clearly at neighborhood scale. A roofline, courtyard, overhang or tower often does more than hundreds of windows.

Maintained by [shdw.studio](https://www.shdw.studio/). See [maintenance notes](docs/MAINTAINERS.md) for review and publication.
