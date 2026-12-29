# Juicebox HAR cleaner

`streamlit_app.py` shows `index.html` (the cleaner) as a web page. The cleaning runs in your own browser: the HAR is never sent to Streamlit's server. This matters because a raw HAR holds your Juicebox login. Tested on 29 December 2026 (Streamlit 1.69): a test HAR with a login token, a cookie and an email came out with all three removed, and the download worked inside the Streamlit page.

## Put it online (once, about 5 minutes)

The code is already in this repository, so there is nothing to upload.

1. Open **share.streamlit.io** and sign in with GitHub, using the account that owns `purveshnaikb/juicebox-har-cleaner`.
2. When Streamlit asks, allow it to see **private repositories**. This repository is private.
3. Click **Create app**, then choose to deploy from a GitHub repository.
4. Fill in:
   - **Repository**: `purveshnaikb/juicebox-har-cleaner`
   - **Branch**: `main`
   - **Main file path**: `streamlit_app.py`
   - **App URL** (optional): a short name, such as `hs-har-cleaner`
5. Click **Deploy**. The first build takes a minute or two.
6. Bookmark the address (`https://<name>.streamlit.app`) on your laptop and phone.
7. **Check who can open it.** Apps from a private repository should be private: only you and people you invite. Open the app's **Share** menu and confirm it is not public. Invite Srashti or a teammate there by email if they need it.

## Use it

1. Run the search in Juicebox and scroll the results to the end with the Network tab open.
2. Save the HAR.
3. Open the Streamlit link and drop the HAR in.
4. Type a label (for example `HS-432 S4`) and click **Download clean file**.
5. Attach the clean file in the Claude chat, then delete the raw HAR.

## Good to know

- Any change to `index.html` on `main` updates the app by itself. The master copy also lives in the sourcing workspace as `playbook/har-converter.html`; when one changes, copy it to the other.
- Free Streamlit apps go to sleep after some days without use. The page then shows a button to wake it up, which takes about 30 seconds.
- Fallback with no internet: download `index.html` from GitHub and double-click it. It works the same, offline.

## What it removes

Every header and cookie, login tokens (JWT and Bearer), secret-looking keys, long hex strings, billing ids, signed links, and the values of emails and phone numbers (it keeps only whether one exists). It refuses to produce a file if a token survives. "Keep only search data" keeps only the Juicebox calls needed to review a search.
