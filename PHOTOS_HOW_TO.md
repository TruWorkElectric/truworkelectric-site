# Adding photos to your website gallery

(The Gallery page appears on the site once the first real photos are in: Old Vine Studio switches it on.)

Photos you upload to the folder **`images/gallery/uploads`** in your GitHub repository go on the website automatically. A free GitHub Action:

- resizes each photo to a fast-loading WebP image (1600 px and 600 px on the longest side),
- turns it the right way up,
- **removes GPS location and all other hidden photo data** from the website copies,
- adds it to the Gallery page (newest first) and the home page preview (first 4),
- deletes the original upload from the website files.

iPhone HEIC photos, JPG and PNG all work. Uploading takes about 2 minutes from start to finish.

---

## Before you upload: two things

1. **Turn off location on the photo.** Job photos are often taken at a customer's home, and the original photo file can contain the GPS address. The website copies always have location removed, but the original you upload is kept in your repository's history, which is public. So remove the location first:
   - **iPhone (one photo):** open the photo in Photos > tap the **(i)** button (or swipe up) > tap **Adjust** next to the location > **No Location**.
   - **iPhone (stop adding it to job photos):** Settings > Privacy & Security > Location Services > Camera > **Never**.
   - **Computer (Windows):** right-click the photo > Properties > Details > **Remove Properties and Personal Information** > "Create a copy with all possible properties removed".
   - **Computer (Mac):** in Photos, select the photo > File > Export > Export 1 Photo, untick **Location Information**, then upload the exported copy.
2. **Check what's in the frame.** Leave out house numbers, faces and anything private. Only use photos of your own work that you have permission to show.

Tip: **name the file what the photo shows**, for example `panel-upgrade-murrieta.jpg`. That name becomes the caption ("Panel upgrade murrieta"). Phone names like `IMG_4821` get no caption, and you can add one later.

---

## From an iPhone (Safari)

1. Open **Safari** and go to **github.com**. Sign in if asked.
2. Tap your profile picture > **Your repositories** > **truwork-electric-site**.
3. Tap the folder **images**, then **gallery**, then **uploads**.
4. Tap **Add file** > **Upload files**.
   - If you don't see **Add file**, tap the **aA** (or the page menu) in Safari's address bar > **Request Desktop Website**, then try again.
5. Tap **choose your files** > **Photo Library**, select your photos and tap **Add**. (Safari may convert HEIC photos to JPG. Either works.)
6. Wait for the upload bars to finish, scroll down and tap **Commit changes**.
7. In about 2 minutes, open your website's Gallery page and pull down to refresh.

The GitHub iPhone app is handy for checking things, but it doesn't offer file uploads at the moment, so use Safari for photos.

## From a computer

1. Go to **github.com** > your **truwork-electric-site** repository.
2. Click **images** > **gallery** > **uploads**.
3. Click **Add file** > **Upload files**.
4. Drag your photos onto the page (or click **choose your files**).
5. Click **Commit changes**.
6. In about 2 minutes, refresh your website's Gallery page.

## Check that it worked

On your repository page, click the **Actions** tab. The run named "Add gallery photos" shows a green check when it's done, or a red X if something went wrong. A file it can't read (not a photo, or damaged) stays in `uploads` and the run log says "Skipped". Delete that file or upload a different copy.

---

## Edit a caption

1. Open `images/gallery/gallery.json` and click the **pencil** (Edit).
2. Find the photo and change the text after `"caption":` and `"alt":`. `alt` is what screen readers and Google read, so describe the photo, e.g. `"200-amp panel upgrade in Murrieta"`.
3. Keep the quotes and commas. Click **Commit changes**.

## Remove a photo

1. Open `images/gallery/gallery.json` > **pencil**.
2. Delete that photo's whole block, from its `{` to its `},`. If it was the last photo in the list, also delete the comma after the block before it.
3. **Commit changes.** The photo disappears from the site.
4. Optional cleanup: in `images/gallery/photos/`, delete its two files (`name-1600.webp` and `name-600.webp`). Open each file > the **...** menu > **Delete file** > **Commit changes**.

## Change the order

In `gallery.json`, the first photo in the list shows first. Cut a whole `{ ... },` block and paste it higher or lower.

---

## Good to know

- GitHub Actions is on by default for new repositories, and it's free for public repositories. If photos never appear, see the note at the end of section 1 in `README.md` (Settings > Actions > General > Workflow permissions > **Read and write permissions**).
- Upload as many photos at once as you like. They're processed together.
- If you upload a photo with the same name as an existing one, the new one gets `-2` added. Nothing is overwritten.
- Old Vine Studio can also add photos for you if you text them over.
