# Map Entry Fields

Detail for a Taiwan history, culture and art map space. Open this file before finalizing a topic that needs a map entry.

- Give every finalized topic at least one `map_entry` with title, category (history, culture, literature or art), summary, start and end year, year precision (exact, approx, range or disputed), period ids, place name, coordinates or a whole Taiwan and Penghu flag, radius or range description, region ids, sources, verification status and visibility.

- Split multi place or multi period topics into multiple entries instead of forcing one pin.

- Include verifying the time range, place and region assignment, with sources, in the five consultant question set.

- Assign a region only when it is valid for that period and year range. Dadu Kingdom, for example, belongs only in the Dutch and Spanish and Ming-Zheng periods.

- Never invent precise coordinates or years. Use a place centroid plus radius, and mark uncertainty explicitly.

- Insert entries into the map space idempotently by queue item id plus map entry id, read back to verify, and record `map_status` in the pipeline queue.

- Treat a topic as not done until its map entries are inserted and verified, or explicitly parked as needing the user's decision for an ambiguous time or place.
