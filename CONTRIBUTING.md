# Model a place in the Phoenix Valley

Choose a place you know. Look up the site in the [gallery](https://www.shdw.studio/projects/phoenix-models/) and [open issues](https://github.com/shdw-studio/phoenix-models/issues) before starting. For corrections, cite the existing model ID. To suggest a place without modeling it, [open an issue](https://github.com/shdw-studio/phoenix-models/issues/new/choose).

## Match the collection

1. Use your own observations, original geometry and references that permit your use. Record the source of the footprint, height and orientation. Describe estimates. Do not submit extracted Google Earth meshes, scraped imagery, proprietary GIS data or assets without redistribution rights. Open an issue for ODbL and other mixed-license inputs before modeling. The standard contribution path accepts your own CC BY 4.0 work.
2. Block the footprint, setbacks, height, roof and distinctive silhouette. Check from above and both diagonals at 150 px wide, then inspect close up. Keep ridges straight, roof planes clean, and features aligned to their real orientation. Preserve distinctive shade, arcades and courtyards. Avoid tiny trim, modeled lettering, baked shadows, branded signs and photographic textures.
3. Use warm matte surfaces and restrained color. Starting sRGB swatches include limestone #E7DAC4, roof #D6CABC, terracotta #B77A60, shaded glass #64767A, foliage #85985A and water #55939A. Adjust to the site. Use flat faces or smooth only truly curved surfaces. Reuse meshes and colors.
4. Export one self-contained GLB 2.0 with triangle primitives, unit normals, positions and optional vertex colors. Apply object transforms, use metres, +X east, +Y up and +Z south. Center the ground contact on the placement anchor, with Y=0 at grade. Leave out lighting, cameras, sky, base plinth, traffic, people and neighboring buildings unless essential to a site. Check for inverted faces, floating parts, z-fighting, duplicate faces and hidden interior geometry.
5. Keep the standard submission static and opaque. Remove unused geometry, textures, extras with private paths, UVs, extensions and compression. Discuss animation, marked terrain, special shaders and exceptions in an issue first. Separate complex sites into reusable pieces.

## Performance limits for new work

| Tier | Typical use | Triangles | GLB | Primitives drawn | Materials |
| --- | --- | ---: | ---: | ---: | ---: |
| prop | Street furniture, desert plant | 1,000 | 128 KiB | 4 | 4 |
| building | One building | 5,000 | 512 KiB | 8 | 6 |
| landmark | Distinctive civic or cultural structure | 25,000 | 2 MiB | 16 | 12 |
| site | Park, junction, multi-building site | 80,000 | 5 MiB | 32 | 16 |

These caps apply to new submissions. Aim lower. The initial collection has a median of 688 triangles per GLB and 12,113 files at or below 5,000. The checker counts repeated mesh instances. Some original campus scenes and specialist models exceed today's limits. Existing assets do not automatically qualify as templates for exceptions.

## Submit three files

Fork the repo and clone only main with `git clone --single-branch --branch main https://github.com/YOUR-USERNAME/phoenix-models.git`. Create a branch and add a lowercase folder such as `contributions/mesa-example-hall/`. Include exactly these files.

- **model.glb** with one scene and the geometry described above.
- **preview.jpg** at 900 × 600, maximum 200 KiB, without EXIF. Use a warm neutral background, daylight and a clear three-quarter aerial view. Fill about 80% of the width and include the full silhouette.
- **model.json** following [the example](docs/model.example.json). Match id to the folder name. Provide your preferred public credit. Use WGS84 latitude, longitude and a legitimate HTTPS source or public process notes. For multiple references, start with the primary URL and describe the others. Do not include private addresses or contact information.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install Pillow
python tools/check.py contributions/mesa-example-hall
~~~

Check the GLB in the [Khronos glTF Validator](https://github.khronos.org/glTF-Validator/) and a second viewer. Include the results, closest existing ID, sources, estimated dimensions and two viewing angles in your pull request. Use one site per PR. You can also upload the folder to a fork using the GitHub web interface.

A maintainer reviews scale, location, recognizability, source permissions, color, efficiency and overlap. Passing automation alone does not imply approval. After merge, the catalogue job publishes the model and preview to the assets branch. A later versioned release can include the contribution. By submitting you confirm that you can grant the stated license and agree to public credit under your chosen name.
