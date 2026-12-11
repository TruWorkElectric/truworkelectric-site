# TruWork Electric website

A fast, simple website for TruWork Electric (residential and commercial electrical work in the Temecula Valley, CA). It's plain HTML, CSS and JavaScript, with no build step and no monthly fees. It runs free on GitHub Pages.

This folder is the TruWork Electric website at **https://truworkelectric.com/**. Your phone, email, license number, hours, cities and web address are set in `site.config.js`.

You own this website. The GitHub account and the repository are yours. Old Vine Studio is only a collaborator, and you can remove us at any time.

---

## What's in the folder

| File or folder | What it is |
|---|---|
| `index.html` | Home page |
| `residential.html`, `commercial.html` | Service pages (the "Services" menu) |
| `about.html`, `gallery.html`, `contact.html` | About, photo gallery, estimate request form |
| `blog/index.html`, `blog/posts/*.html` | Blog list and posts (`_template.html` is the starter for new posts) |
| `404.html` | "Page not found" page |
| `card/` | Your share card (a phone business card): `yoursite.com/card/`. See "Your share card" below. |
| **`site.config.js`** | **Your phone, email, license number, cities, hours, web address, social pages and reviews. Edit this one file.** |
| `assets/css/styles.css` | Look and feel. Brand colors and logo are the first lines. |
| `assets/js/site.js` | Menus, gallery, the estimate form, the desktop "Get an estimate" tab, social links and reviews |
| `assets/fonts/` | Archivo and Inter fonts (stored here, so no outside font service) |
| `brand/` | Logo files (navy logo only): `logo.svg` / `logo-dark.svg` (white and yellow, transparent background, used on the navy header and footer), `logo-navy.svg` (with the navy background), `icon.svg` (the bolt-cut W, for app icons) |
| `images/gallery/uploads/` | **Drop new gallery photos here** (see `PHOTOS_HOW_TO.md`) |
| `images/gallery/gallery.json` | List of gallery photos and their captions |
| `.github/workflows/gallery.yml` | The automatic photo resizer (a free GitHub Action) |
| `sitemap.xml`, `robots.txt` | For Google: the list of pages and the search-engine rules. The share card and the Gallery page (while it's hidden) are kept out of search on purpose. |
| `.nojekyll`, `CNAME`, `CNAME.example` | GitHub Pages settings files (`CNAME` holds `truworkelectric.com`) |
| `PHOTOS_HOW_TO.md`, `LICENSE-ASSETS.md` | Photo how-to and licenses |

---

## 1. Where the site lives (GitHub)

The site is hosted free on GitHub Pages from a public repository in your own GitHub account. A public repository and its Pages site can be seen by anyone. California counts a website as advertising, so the CSLB license number stays on every page (it's filled in from `LICENSE_NUMBER` in `site.config.js`). You can check your license any time at https://www.cslb.ca.gov/OnlineServices/CheckLicenseII/CheckLicense.aspx. If you ever need to set it up again, these are the steps:

1. **Create a free GitHub account** at https://github.com/signup, using your own email. You'll be the owner.
2. **Create a new repository**: click **+** (top right) > **New repository**.
   - Name: `truwork-electric-site`
   - Choose **Public** (free GitHub Pages needs a public repository on a free account). Public means anyone can see the repository and every file in it.
   - Don't add a README (this folder already has one). Click **Create repository**.
3. **Add the files**, either way:
   - **You upload them:** on the new repo page, click **uploading an existing file** (or **Add file > Upload files**). Unzip `truwork-electric-site.zip` on your computer, open the folder, select **everything inside it** and drag it onto the page. Click **Commit changes**.
     - Hidden files: `.nojekyll` and the `.github` folder start with a dot and may be hidden on your computer. On a Mac, press **Cmd + Shift + .** in Finder to show them. On Windows, File Explorer > **View** > **Show** > **Hidden items**. They need to be uploaded too (the photo uploader lives in `.github`).
   - **Or Old Vine Studio pushes it for you:** go to **Settings > Collaborators > Add people** and add the Old Vine Studio GitHub username we send you. We push the files, and you stay the owner.
4. **Turn on GitHub Pages**: **Settings > Pages**. Under "Build and deployment", set **Source: Deploy from a branch**, **Branch: `main`**, folder **`/ (root)`**, then **Save**. After a minute or two GitHub publishes the site at `https://YOUR-USERNAME.github.io/truwork-electric-site/`. Once the custom domain below is set, the site opens at your own address.
5. **Custom domain** (yours is `truworkelectric.com`; the `CNAME` file in this folder holds it):
   1. **Settings > Pages > Custom domain**: type `truworkelectric.com` and click **Save**.
   2. At your domain registrar, add DNS records:
      - `CNAME` record: host `www`, pointing to `YOUR-USERNAME.github.io`
      - For the bare domain (`truworkelectric.com`), four `A` records pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`
   3. DNS can take a few hours. Then tick **Enforce HTTPS** in Settings > Pages.
   4. `DOMAIN` in `site.config.js` is `truworkelectric.com`. If the web address ever changes, update it there and ask Old Vine Studio to rebuild the pages.
6. **You keep ownership.** You are the account owner. Old Vine Studio is a collaborator you can remove any time under **Settings > Collaborators**. No passwords are ever shared.

GitHub Actions (needed for the photo uploader) is on by default for new repositories. If photos don't appear, check **Settings > Actions > General**: "Allow all actions" should be selected, and under "Workflow permissions" choose **Read and write permissions**, then click **Save**.

---

## 2. Change your phone, email, license, cities or hours

Everything lives in **`site.config.js`**:

1. On GitHub, open `site.config.js` and click the **pencil** (Edit).
2. Change the text between the quotes. For example: `EMAIL: "info@truworkelectric.com",`. The license number goes in `LICENSE_NUMBER`, digits only.
3. Click **Commit changes**. The site updates in about a minute.

| Setting | What it does |
|---|---|
| `BUSINESS_NAME` | Business name shown on the site and the card. If it ever changes, ask Old Vine Studio to rebuild the pages so the titles and search data match. |
| `PHONE_NUMBER`, `TEXT_NUMBER` | Every Call and Text button |
| `EMAIL` | The email shown on the site (now `info@truworkelectric.com`). If it's `""`, the estimate form sends by **text message** instead of email. |
| `LICENSE_NUMBER` | CSLB license number, digits only (`1165731`). Shown next to "C-10 Electrical Contractor" on every page and the card. |
| `LICENSE_CLASS` | License class ("C-10"), shown as "C-10 Electrical Contractor" next to the license number |
| `SERVICE_FEE` | Service fee ("$50"), shown on the contact page and in the FAQ. `""` hides the contact-page line. |
| `SERVICE_CITIES` | Main cities: service area list, footer and form |
| `ALSO_SERVING` | Counties shown as "Also serving ..." (now Orange County and San Diego County). `[]` hides the line. |
| `HOURS` | Shown in the top bar, footer and contact page |
| `DOMAIN` | Your web address, without `https://` |
| `FACEBOOK_URL`, `INSTAGRAM_URL`, `LINKEDIN_URL` | Your business pages (full address with `https://`). Each footer icon shows only when its address is filled in. |
| `TIKTOK_URL`, `YELP_URL`, `NEXTDOOR_URL`, `GOOGLE_REVIEW_URL` | More business pages, and your Google "Leave a review" link. These show only on your share card, and only when filled in. |
| `CARD_NAME`, `CARD_TITLE` | Your name and an optional title (like "Owner") on your share card. |
| `SHOW_GALLERY` | `false` hides the Gallery page links and the home page photo preview until real photos are uploaded. Old Vine Studio turns it on and rebuilds. |
| `SHOW_STUDIO_CREDIT` | `true` shows the small "Website by Old Vine Studio" line at the very bottom of each page. `false` removes it. |
| `REVIEWS` | Real Google reviews (see "Customer reviews" below). Empty means the reviews section doesn't show. |
| `DRAFT` | Leave it `false`. |

The pages also contain the same details written into the HTML (for search engines and anyone with JavaScript turned off). After a change here, ask Old Vine Studio to rebuild the pages so both match.

**Changing the business name:** set `BUSINESS_NAME`, and also find and replace "TruWork Electric" in every `.html` file (page titles), plus swap the logo files in `brand/`.

**Find and replace across all files (free):** on your repo page, press the **.** (period) key. That opens github.dev, a free editor in your browser. Press **Ctrl + Shift + H** (Cmd + Shift + H on a Mac), type what to find and what to replace it with, click **Replace All**, then commit from the Source Control panel on the left.

**Brand colors and logo:** the first lines of `assets/css/styles.css` hold `--brand-primary`, `--brand-accent`, `--logo` and `--logo-dark`. Change one line to swap a color or a logo file.

---

### Your share card

Your site includes a phone business card at **`yoursite.com/card/`** (the `card/` folder). Customers can save your contact to their phone in a couple of taps, call, text, email, open your website, request a quote, or find your business pages. You can share it with the **Share card** button, or tap **QR code** and let someone scan your screen (the screen stays on while it's open, on most phones). The QR code opens `truworkelectric.com/card/`. On an iPhone, open it in Safari, tap Share, then **Add to Home Screen** to keep it one tap away. After the first visit it also opens without a signal.

- **It uses the same `site.config.js`.** Change your phone, email, hours, cities, web address, license number, name, title or business pages there, commit, and the card updates. Any value left `""` simply hides its button.
- **Save my contact** gives your details as a contact file (`card/TruWork-Electric.vcf`). The card always saves your current details. The contact page's "Save my contact" link uses the file itself, so after big changes ask Old Vine Studio to rebuild it.
- **The QR code** always opens your card's own web address (`https://truworkelectric.com/card/`). A print-ready copy is in `card/qr.png` for flyers and the truck.
- The card is kept out of Google on purpose (it's for people you hand it to) and isn't linked from the menu. Share it by link or QR code.
- The small line at the bottom ("Want a share card like this...? Old Vine Studio builds them.") is part of the card Old Vine Studio set up for you.

---

## 3. Add gallery photos from your iPhone or computer

The Gallery page and the home page photo preview stay hidden until your first real job photos are in (`SHOW_GALLERY` in `site.config.js`; Old Vine Studio turns it on and rebuilds the pages). Upload photos into **`images/gallery/uploads/`**. About 2 minutes later they're added: resized, rotated the right way, and with location data removed. Exact taps for iPhone and computer, plus how to edit a caption or remove a photo, are in **`PHOTOS_HOW_TO.md`**.

---

## 4. Add a blog post

1. In `blog/posts/`, open `_template.html`, copy its contents, then use **Add file > Create new file** and name it something like `blog/posts/ceiling-fan-install-tips.html`. Paste.
2. Edit the new file:
   - In `<head>`: the `<title>` (keep it under 60 characters), the `description` (under 155), `og:title`, `og:description`, and the post address in `canonical`, `og:url` and the JSON-LD `mainEntityOfPage`.
   - The JSON-LD block: `headline`, `description`, `datePublished`, `dateModified`.
   - **Delete the line** `<meta name="robots" content="noindex">` in your new post (the template has it so the template itself stays out of Google).
   - The headline, the intro and the article text. Link an official source for any fact (CPSC, ESFI, NFPA, CSLB, SCE, the California Building Standards Commission). No guarantees, no made-up numbers.
3. In `blog/index.html`, copy one `<li>...</li>` post block, paste it at the top of the list, and change the link, date, title and summary.
4. In `sitemap.xml`, copy one `<url>` line and change it to the new address.
5. Commit. Old Vine Studio can do all of this for you from a short text with your idea.

---

## 5. Editing page text

Open the page (for example `residential.html`) on GitHub, click the **pencil**, change the words between the tags, and **Commit changes**. Keep the tags themselves (`<p>`, `<h2>` and so on) as they are. The header and footer appear on every page, so a change there has to be repeated in each file (find and replace in github.dev makes that quick).

## 6. Preview on a computer

Unzip `truwork-electric-site.zip`, open the `truwork-electric-site` folder and double-click `index.html` to open it in a browser. Everything works this way except the gallery, which only loads photos from a web address (on GitHub Pages it works). To preview with photos: in this folder run `python3 -m http.server`, then open `http://localhost:8000`.

## Notes

- **License number:** California requires the CSLB license number on all advertising for contracting work, websites included (B&P Code 7030.5). Keep `LICENSE_NUMBER` in `site.config.js` current, and put the number on cards, flyers, vehicles and social profiles too.
- The site never says "licensed", "insured" or "bonded". It shows the license class as "C-10 Electrical Contractor" next to the license number. Add "General liability insured" only if that's true. Never use "bonded".
- **Customer reviews:** none are shown, and the site has no sample or made-up reviews. Once you have a Google Business Profile and real Google reviews, paste them into `REVIEWS` in `site.config.js`, word for word, with the customer's **first name only**, for example `{ name: "Maria", text: "Their exact words", rating: 5, date: "March 2027" }`. The "What customers say" section on the home page appears by itself when the list has at least one review. Never write, edit, buy or trade for a review.
- **Social media:** Create separate business pages for the company.
- **Online booking:** the estimate form has a "Request a time" choice (preferred day and time window). It's a request, not a booking: the message says the time isn't confirmed, and the form says "We'll contact you to confirm a time". A real booking calendar can be added later with a free option, such as a Google Calendar booking page (a basic version comes with a free Google account) or the free plan of a scheduling tool like Calendly or Cal.com. Check the current free-plan limits first; Old Vine Studio can add the link or embed. Nothing paid without your OK.
- **Service area map:** the home page drawing is a simple picture made for this site (no Google Maps, no API key, no cost). It shows the area, not your address, since you work from home.
- The 404 page uses relative links, so they work from the main folder. If someone lands on a mistyped address several folders deep, the home link still appears in the header.
