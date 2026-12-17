HARGEN BIOTECH 2.0   |   December 2026 review build

Open index.html directly. No installation is required. The introduction runs once per browser tab when session storage is available. Press Escape, click or scroll to skip.

Edit the bilingual text and shared markup in build.py, then run python3 build.py. The responsive styles and interactions are in style.css and site.js. Static deployment needs the HTML files, stylesheet, script and assets folder only. No CMS or payment service is connected.

New Chinese characters may require refreshing the font subset. From this folder run
cat *.html > /tmp/hargen-characters.txt
uv run --with fonttools --with brotli pyftsubset ../20261217_Incoming/*/Doc*/HY* --text-file=/tmp/hargen-characters.txt --flavor=woff2 --output-file=assets/qihei.woff2

Review before public release
- Confirm the purchase destination. 预约评估 and 马上购买 open the contact page, as the design notes show.
- Review revised English, legal text, product naming, clinical claims, regulatory timeline, contact details and font licensing.
- Research descriptions and unanswered FAQ items use the October redesign. The desktop artboards guide the mobile adaptation, with the phone images of 17 December (opening, home products, page headers) and the half-screen menu.
- Social platform names are shown without account links or QR codes. The map image from the layout opens Amap.
