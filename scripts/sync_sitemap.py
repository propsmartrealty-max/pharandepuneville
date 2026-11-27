#!/usr/bin/env python3
"""
Synchronize public/sitemap.xml and public/image-sitemap.xml
with 100% of all static pages in dist/, including localized Google Image Sitemap tags,
hreflang annotations, and optimal priority weights.
"""

import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SITEMAP_PATH = BASE_DIR / "public" / "sitemap.xml"
IMAGE_SITEMAP_PATH = BASE_DIR / "public" / "image-sitemap.xml"
DIST_DIR = BASE_DIR / "dist"

# Comprehensive image inventory with contextual metadata for Google Images SEO
SITE_IMAGES = [
    {
        "loc": "https://pharande-puneville.in/images/puneville/hero/banner1.jpg",
        "title": "Pharande Puneville 28-Acre Aedas Masterplanned Township Aerial View",
        "caption": "Panoramic drone view of Pharande Puneville luxury residential township in Punawale, PCMC Pune designed by Aedas.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/hero/banner2.jpg",
        "title": "Pharande Puneville Evening Skyline and Architectural Facade",
        "caption": "Illuminated high-rise residential towers designed by world #1 architects Aedas at Punawale Pune.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/gallery/gallery-skywalk-promenade.jpg",
        "title": "Pharande Puneville 22-Foot Elevated Skywalk Promenade",
        "caption": "Signature 22-ft high vehicular-free pedestrian skywalk connecting all residential clusters at Puneville.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/amenities/olympic-pool.png",
        "title": "Pharande Puneville Olympic-Sized Swimming Pool & Deck",
        "caption": "One of 4 international Olympic-sized swimming pools and luxury pool deck at Pharande Puneville Punawale.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/masterplan/masterplan-layout.jpg",
        "title": "Pharande Puneville Master Plan & 28-Acre Cluster Layout",
        "caption": "Complete master plan layout by Aedas showing 19 towers, central amenities, and 60% landscaped greens.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/floorplans/floorplan-2bhk-classic.jpg",
        "title": "Pharande Puneville 2 BHK Floor Plan & Layout 752 Sq.Ft.",
        "caption": "Detailed 2 BHK Royale floor plan showing living room, private balcony, master bedroom, and kitchen utility.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/floorplans/floorplan-2bhk-wing-q.jpg",
        "title": "Pharande Puneville 2 BHK Grande Floor Plan 848 Sq.Ft.",
        "caption": "Architectural floor plan for 2 BHK Grande in Wing Q Cluster D at Pharande Puneville Punawale.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/floorplans/floorplan-2.5bhk-luxury.jpg",
        "title": "Pharande Puneville 2.5 BHK Floor Plan with Private Study 948 Sq.Ft.",
        "caption": "2.5 BHK Luxury layout featuring dedicated work-from-home study pod and cross-ventilated sundeck.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/floorplans/floorplan-3bhk-master.jpg",
        "title": "Pharande Puneville 3 BHK Floor Plan 1172 Sq.Ft.",
        "caption": "Spacious 3 BHK luxury layout with double master suites, expansive dining area, and panoramic balconies.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/gallery/gallery-club-lounge.jpg",
        "title": "Pharande Puneville Grand Clubhouse & Indoor Leisure Lounge",
        "caption": "Multi-tier state-of-the-art clubhouse with indoor badminton, banquet facilities, and private screening lounge.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/gallery/gallery-podium-landscape.jpg",
        "title": "Pharande Puneville Podium Green Landscape & Reflexology Park",
        "caption": "Zero-traffic vehicular-free podium landscaped gardens and meditation zones at Puneville Punawale.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    },
    {
        "loc": "https://pharande-puneville.in/images/puneville/masterplan/location-map.jpg",
        "title": "Pharande Puneville Location Map & Hinjawadi Connectivity Route",
        "caption": "Strategic arterial map showing 2 mins to Mumbai-Pune Expressway and 8 mins to Hinjawadi IT Park Phase 1.",
        "geo": "Punawale, PCMC, Pune, Maharashtra, India"
    }
]

def get_all_routes():
    routes = []
    if not DIST_DIR.exists():
        return routes
    for p in DIST_DIR.rglob("index.html"):
        rel = p.parent.relative_to(DIST_DIR)
        path_str = "" if str(rel) == "." else str(rel)
        if path_str in ["404", "site-tour"]:
            continue
        routes.append(path_str)
    return sorted(list(set(routes)))

def get_priority(route):
    if route == "":
        return "1.0", "daily"
    if any(k in route for k in ["puneville-punawale", "2-bhk", "3-bhk", "price", "cluster-d", "hinjewadi"]):
        return "0.95", "daily"
    if any(k in route for k in ["2.5-bhk", "4-bhk", "floor-plan", "maharera", "skywalk", "aedas", "metro", "comparison"]):
        return "0.90", "weekly"
    if any(k in route for k in ["vs-", "nri", "amenities", "location", "brochure", "possession"]):
        return "0.90", "weekly"
    return "0.85", "weekly"

def get_images_for_route(route):
    # Route-specific image associations for Google Images
    if "2-bhk" in route:
        return [SITE_IMAGES[5], SITE_IMAGES[6], SITE_IMAGES[0]]
    if "2.5-bhk" in route:
        return [SITE_IMAGES[7], SITE_IMAGES[2], SITE_IMAGES[0]]
    if "3-bhk" in route:
        return [SITE_IMAGES[8], SITE_IMAGES[0], SITE_IMAGES[1]]
    if "floor-plan" in route:
        return [SITE_IMAGES[5], SITE_IMAGES[6], SITE_IMAGES[7], SITE_IMAGES[8]]
    if "skywalk" in route or "aedas" in route:
        return [SITE_IMAGES[2], SITE_IMAGES[0], SITE_IMAGES[1]]
    if "masterplan" in route or "cluster" in route:
        return [SITE_IMAGES[4], SITE_IMAGES[0], SITE_IMAGES[10]]
    if "amenities" in route or "clubhouse" in route:
        return [SITE_IMAGES[3], SITE_IMAGES[9], SITE_IMAGES[10]]
    if "location" in route or "hinjewadi" in route or "metro" in route or "expressway" in route:
        return [SITE_IMAGES[11], SITE_IMAGES[0]]
    return [SITE_IMAGES[0], SITE_IMAGES[1], SITE_IMAGES[2]]

def build_sitemap(routes):
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    xml_entries = []

    # 1. Root /
    root_images = "\n".join([
        f"""    <image:image>
      <image:loc>{img['loc']}</image:loc>
      <image:title>{img['title']}</image:title>
      <image:caption>{img['caption']}</image:caption>
      <image:geo_location>{img['geo']}</image:geo_location>
    </image:image>""" for img in SITE_IMAGES[:6]
    ])

    xml_entries.append(f"""  <!-- Primary Canonical Landing Page -->
  <url>
    <loc>https://pharande-puneville.in/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
    <xhtml:link rel="alternate" hreflang="en-IN" href="https://pharande-puneville.in/" />
    <xhtml:link rel="alternate" hreflang="en-AE" href="https://pharande-puneville.in/" />
    <xhtml:link rel="alternate" hreflang="en-US" href="https://pharande-puneville.in/" />
    <xhtml:link rel="alternate" hreflang="en-GB" href="https://pharande-puneville.in/" />
    <xhtml:link rel="alternate" hreflang="en-SG" href="https://pharande-puneville.in/" />
    <xhtml:link rel="alternate" hreflang="x-default" href="https://pharande-puneville.in/" />
{root_images}
  </url>""")

    for r in routes:
        if r == "":
            continue
        url = f"https://pharande-puneville.in/{r}"
        priority, freq = get_priority(r)
        route_imgs = get_images_for_route(r)
        
        img_xml_tags = "\n".join([
            f"""    <image:image>
      <image:loc>{img['loc']}</image:loc>
      <image:title>{img['title']}</image:title>
      <image:caption>{img['caption']}</image:caption>
      <image:geo_location>{img['geo']}</image:geo_location>
    </image:image>""" for img in route_imgs
        ])

        entry = f"""  <url>
    <loc>{url}</loc>
    <lastmod>{today}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{priority}</priority>
    <xhtml:link rel="alternate" hreflang="en-IN" href="{url}" />
    <xhtml:link rel="alternate" hreflang="en-AE" href="{url}" />
    <xhtml:link rel="alternate" hreflang="en-US" href="{url}" />
    <xhtml:link rel="alternate" hreflang="en-GB" href="{url}" />
    <xhtml:link rel="alternate" hreflang="en-SG" href="{url}" />
    <xhtml:link rel="alternate" hreflang="x-default" href="{url}" />
{img_xml_tags}
  </url>"""
        xml_entries.append(entry)

    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">

{"\n\n".join(xml_entries)}

</urlset>
"""
    return sitemap_xml

def build_standalone_image_sitemap():
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    entries = []
    for img in SITE_IMAGES:
        entries.append(f"""  <url>
    <loc>https://pharande-puneville.in/</loc>
    <lastmod>{today}</lastmod>
    <image:image>
      <image:loc>{img['loc']}</image:loc>
      <image:title>{img['title']}</image:title>
      <image:caption>{img['caption']}</image:caption>
      <image:geo_location>{img['geo']}</image:geo_location>
    </image:image>
  </url>""")

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">

{"\n".join(entries)}

</urlset>
"""

def main():
    routes = get_all_routes()
    print(f"Found {len(routes)} canonical routes in dist/")
    sitemap = build_sitemap(routes)
    SITEMAP_PATH.write_text(sitemap, encoding="utf-8")
    print(f"Successfully synchronized {len(routes)} URLs with Image tags to {SITEMAP_PATH}")

    image_sitemap = build_standalone_image_sitemap()
    IMAGE_SITEMAP_PATH.write_text(image_sitemap, encoding="utf-8")
    print(f"Successfully generated standalone image sitemap to {IMAGE_SITEMAP_PATH}")

if __name__ == "__main__":
    main()
